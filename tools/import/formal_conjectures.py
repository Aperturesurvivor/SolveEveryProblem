#!/usr/bin/env python3
"""Import open problems from google-deepmind/formal-conjectures.

Usage: python3 -I tools/import/formal_conjectures.py <formal-conjectures checkout> <repo root>

Reads every Lean file under FormalConjectures/, keeps declarations tagged
`@[category research open, ...]`, and writes one problems/fc/<collection>/<id>/problem.md
per declaration, with status `unvetted`. The checkout must be at the commit pinned in
PINNED_COMMIT; the script refuses anything else, so a re-run is reproducible.

Licence: formal-conjectures is Apache-2.0. Statements and docstrings are copied unchanged
with attribution; see THIRD_PARTY.md.
"""
import pathlib, re, subprocess, sys

PINNED_COMMIT = "9097e2f90e66d2f6244209cb1c07f7120d17ec53"
TOOLCHAIN = "leanprover/lean4:v4.33.1"
SOURCE_URL = "https://github.com/google-deepmind/formal-conjectures/blob/{commit}/{path}"

AMS = {  # MSC 2020 top-level areas, for the subfield column
    "3": "logic", "5": "combinatorics", "6": "order and lattices", "8": "general algebra",
    "11": "number theory", "12": "field theory", "13": "commutative algebra",
    "14": "algebraic geometry", "15": "linear algebra", "16": "rings", "17": "nonassociative rings",
    "18": "category theory", "19": "K-theory", "20": "group theory", "22": "topological groups",
    "26": "real functions", "28": "measure theory", "30": "complex analysis",
    "31": "potential theory", "32": "several complex variables", "33": "special functions",
    "34": "ODEs", "35": "PDEs", "37": "dynamical systems", "39": "difference equations",
    "40": "sequences and series", "41": "approximation", "42": "harmonic analysis",
    "43": "abstract harmonic analysis", "44": "integral transforms", "45": "integral equations",
    "46": "functional analysis", "47": "operator theory", "49": "calculus of variations",
    "51": "geometry", "52": "convex and discrete geometry", "53": "differential geometry",
    "54": "general topology", "55": "algebraic topology", "57": "manifolds",
    "58": "global analysis", "60": "probability", "62": "statistics", "65": "numerical analysis",
    "68": "computer science", "81": "quantum theory", "90": "operations research",
    "91": "game theory and economics", "94": "information and communication",
}

ATTR = re.compile(r"@\[category research open\b(?P<attrs>[^\]]*)\]", re.S)
DECL = re.compile(r"\s*(?:private\s+|protected\s+)?(?P<kw>theorem|lemma)\s+(?P<name>\S+)(?P<stmt>.*?)\s*:=\s*(?:by\s+)?sorry", re.S)
DOC = re.compile(r"/--(?P<doc>.*?)-/", re.S)
MODDOC = re.compile(r"/-!(?P<doc>.*?)-/", re.S)


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:90].strip("-")


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def parse_file(text):
    mod = MODDOC.search(text)
    moddoc = mod.group("doc").strip() if mod else ""
    title = ""
    for line in moddoc.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            break
    out = []
    for m in ATTR.finditer(text):
        d = DECL.match(text, m.end())
        if not d or re.search(r"\n\s*(@\[|theorem\s|lemma\s|def\s)", d.group("stmt")):
            out.append(("UNPARSED", m.start()))
            continue
        before = text[:m.start()]
        docs = list(DOC.finditer(before))
        doc = ""
        if docs and not re.search(r"\b(theorem|lemma|def)\b", before[docs[-1].end():]):
            doc = docs[-1].group("doc").strip()
        attrs = [a.strip() for a in m.group("attrs").split(",") if a.strip()]
        ams = [a.split()[1:] for a in attrs if a.startswith("AMS")]
        ams = [c for codes in ams for c in codes]
        stmt = d.group("stmt").strip()
        out.append({
            "name": d.group("name"), "kw": d.group("kw"), "stmt": stmt, "doc": doc,
            "title": title, "moddoc": moddoc, "ams": ams,
            "answer": "answer(" in stmt, "line": text.count("\n", 0, d.start()) + 1,
        })
    return out


def main(fc, root):
    fc, root = pathlib.Path(fc), pathlib.Path(root)
    commit = subprocess.run(["git", "-C", str(fc), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if commit != PINNED_COMMIT:
        sys.exit(f"checkout is at {commit}, expected {PINNED_COMMIT}")
    rows, unparsed, seen = [], [], set()
    for path in sorted((fc / "FormalConjectures").rglob("*.lean")):
        rel = path.relative_to(fc).as_posix()
        collection = rel.split("/")[1] if rel.count("/") >= 2 else "Other"
        for e in parse_file(path.read_text(encoding="utf-8")):
            if isinstance(e, tuple):
                unparsed.append(f"{rel}:{e[1]}")
                continue
            stem = slug(path.stem)
            name = slug(e["name"])
            pid = "fc-" + slug(collection) + "-" + (name if stem in name else stem + "-" + name)
            if pid in seen:
                pid += f"-l{e['line']}"
            if pid in seen:
                sys.exit(f"duplicate id {pid}")
            seen.add(pid)
            subfield = "; ".join(AMS.get(c, "AMS " + c) for c in e["ams"]) or "unclassified"
            title = e["title"] or e["name"]
            if e["name"].count(".") or not e["title"]:
                title = f"{title}: {e['name']}"
            url = SOURCE_URL.format(commit=commit, path=rel) + f"#L{e['line']}"
            d = root / "problems" / "fc" / slug(collection) / pid
            d.mkdir(parents=True, exist_ok=True)
            task = ("Determine the answer: replace `answer(sorry)` with a closed-form answer and prove the statement."
                    if e["answer"] else "Prove the statement, or prove its negation.")
            body = f"""---
id: {pid}
title: {yaml_str(title)}
field: math
subfield: {yaml_str(subfield)}
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin ({TOOLCHAIN})"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: {url}
source_commit: {commit}
declaration: {e['name']}
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# {title}

Imported from [formal-conjectures]({url}), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

{e['doc'] or '(The source gives no description for this declaration.)'}

## Formal statement (from the source)

The authoritative statement is the declaration `{e['name']}` in the source file above, which may use definitions and notation from that file.

```lean
{e['kw']} {e['name']} {e['stmt']}
```

## Success test

{task} The proof must compile against the source file at commit `{commit}` with toolchain `{TOOLCHAIN}`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
"""
            (d / "problem.md").write_text(body, encoding="utf-8")
            rows.append({"id": pid, "path": (d / "problem.md").relative_to(root).as_posix(), "field": "math",
                         "subfield": subfield, "title": title, "kind": "proof", "checker": "Lean 4",
                         "status": "unvetted", "difficulty": "", "agent_progress": "",
                         "source": "formal-conjectures", "license": "Apache-2.0"})
    print(f"imported {len(rows)} declarations; unparsed {len(unparsed)}", file=sys.stderr)
    for u in unparsed:
        print("UNPARSED", u, file=sys.stderr)
    return rows


if __name__ == "__main__":
    import json
    rows = main(sys.argv[1], sys.argv[2])
    out = pathlib.Path(sys.argv[2]) / "tools" / "import" / "out-formal-conjectures.json"
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
