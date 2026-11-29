#!/usr/bin/env python3
"""Import open problems from google-deepmind/formal-conjectures.

Usage: python3 -I tools/import/formal_conjectures.py <formal-conjectures checkout> <repo root>

Reads every Lean file under FormalConjectures/, keeps declarations tagged
`@[category research open, ...]`, and writes one problems/fc/<collection>/<id>/problem.md
per declaration, with status `unvetted`. The checkout must be at the commit pinned in
PINNED_COMMIT; the script refuses anything else, and reads every file from that commit's
tree (not the working tree), so local edits cannot leak in and a re-run is reproducible.
Output is built in a temporary folder and swapped in at the end.

Licence: formal-conjectures is Apache-2.0. Statements and docstrings are copied unchanged
with attribution; see THIRD_PARTY.md.
"""
import pathlib, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vetting  # noqa: E402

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


def _oeis(path):
    num = re.sub(r"\D", "", path.stem)
    link = f"https://oeis.org/A{int(num):06d}" if num else "https://oeis.org/"
    return (f"Not copied: the description in the source quotes OEIS, whose text is CC BY-SA 4.0 (share-alike). "
            f"Read it in the source file linked above, or at [OEIS]({link}).",
            "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (OEIS, CC BY-SA 4.0)")


def _wikipedia(path):
    return ("Not copied: the description in the source may quote Wikipedia, whose text is CC BY-SA 4.0 (share-alike). "
            "Read it in the source file linked above, which also names the Wikipedia article.",
            "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (may quote Wikipedia, CC BY-SA 4.0)")


# Collections whose descriptions quote share-alike sources: copy the Lean statement, link the text.
def _mathoverflow(path):
    return ("Not copied: the description in the source may quote MathOverflow, whose text is CC BY-SA. "
            "Read it in the source file linked above, which links the MathOverflow question.",
            "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (may quote MathOverflow, CC BY-SA)")


COPY_LIMITED = {"oeis": _oeis, "wikipedia": _wikipedia, "mathoverflow": _mathoverflow}


def slug(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s[:90].strip("-")


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


NS = re.compile(r"^[ \t]*(?:(?P<ns>namespace)[ \t]+(?P<nsname>[^\s]+)|(?P<sec>(?:noncomputable[ \t]+)?section)\b[ \t]*(?P<secname>[^\s]*)|(?P<end>end)\b[ \t]*(?P<endname>[^\s]*))[ \t]*$", re.M)
ANSWER_DEF = re.compile(r"^[ \t]*(?:noncomputable[ \t]+|private[ \t]+|protected[ \t]+)*(?:def|abbrev|opaque)[ \t]+(?P<name>[^\s:(]*answer[^\s:(]*)[^\n]*?:=\s*(?:by\s+)?sorry[ \t]*$", re.M)
VALUE_TEST = (
    "Determine the value. Replace the `sorry` in the answer definition{defs} with an explicit term, and prove the "
    "statement with that definition. The term must be self-contained: it adds no new definitions and refers to no "
    "definition or theorem from the source file. It is a numeral, `some`/`none` of one, a rational or other explicit "
    "literal, or, where the answer's type is a function, set or predicate, an explicit formula built from these with "
    "ordinary arithmetic, logic and standard named functions. It must not use `sSup`, `sInf`, `iSup`, `iInf`, "
    "`Finset.sup`, `Finset.inf`, `Finset.max'`, `Finset.min'`, `Nat.find`, `Nat.findGreatest`, `Nat.count`, "
    "`Set.ncard`, `Set.encard`, `Classical.choose`, `Classical.some`, `Classical.epsilon`, `Exists.choose`, a search "
    "run by `decide`, or an `if` or `dite` whose condition is the statement or part of it. A term that is not a "
    "numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement "
    "could be closed by defining the answer as the quantity itself."
)


def blank_comments(text):
    """Text with comments and string literals replaced by spaces, newlines and length kept."""
    out, i, n, depth = [], 0, len(text), 0
    while i < n:
        if text.startswith("/-", i):
            depth += 1; out.append("  "); i += 2; continue
        if depth and text.startswith("-/", i):
            depth -= 1; out.append("  "); i += 2; continue
        if depth:
            out.append("\n" if text[i] == "\n" else " "); i += 1; continue
        if text.startswith("--", i):
            j = text.find("\n", i); j = n if j < 0 else j
            out.append(" " * (j - i)); i = j; continue
        if text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"' and text[j] != "\n":
                j += 2 if text[j] == "\\" else 1
            j = min(j + 1, n)
            out.append(" " * (j - i)); i = j; continue
        out.append(text[i]); i += 1
    return "".join(out)


def namespace_at(text, pos, code=None):
    """Fully qualified namespace in force at pos (Lean `namespace`/`section`/`end`), ignoring comments."""
    code = blank_comments(text) if code is None else code
    stack = []
    for m in NS.finditer(code, 0, pos):
        if m.group("ns"):
            stack.append(m.group("nsname"))
        elif m.group("sec"):
            stack.append(None)
        elif stack:
            stack.pop()
    return ".".join(x for x in stack if x)


def qualify(ns, name):
    if name.startswith("_root_."):
        return name[len("_root_."):]
    return f"{ns}.{name}" if ns else name


def parse_file(text):
    code = blank_comments(text)
    answer_defs = {}
    for a in ANSWER_DEF.finditer(code):
        full = qualify(namespace_at(text, a.start(), code), a.group("name"))
        answer_defs[a.group("name")] = full
    mod = MODDOC.search(text)
    moddoc = mod.group("doc").strip() if mod else ""
    title = ""
    for line in moddoc.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            break
    out = []
    for m in ATTR.finditer(code):  # attributes inside comments do not count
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
        ns = namespace_at(text, d.start("kw"), code)
        # answer defs the statement refers to, by short or qualified name
        used = sorted({full for short, full in answer_defs.items()
                       if re.search(r"(?<![\w.'])" + re.escape(short) + r"(?![\w'])", stmt)
                       or re.search(r"(?<![\w.'])" + re.escape(full) + r"(?![\w'])", stmt)})
        value = "question value" in m.group("attrs") or "answer(" in stmt or bool(used)
        out.append({
            "name": d.group("name"), "full": qualify(ns, d.group("name")), "kw": d.group("kw"),
            "stmt": stmt, "doc": doc, "title": title, "moddoc": moddoc, "ams": ams,
            "value": value, "answer_defs": used,
            "line": text.count("\n", 0, d.start("kw")) + 1,
        })
    return out


def main(fc, root):
    fc, root = pathlib.Path(fc), pathlib.Path(root)
    global VETTING
    VETTING = vetting.load(root)
    commit = subprocess.run(["git", "-C", str(fc), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if commit != PINNED_COMMIT:
        sys.exit(f"checkout is at {commit}, expected {PINNED_COMMIT}")
    # Read every file from the pinned commit's tree, not the working tree, so local edits,
    # ignored or assume-unchanged files cannot leak in.
    ls = subprocess.run(["git", "-C", str(fc), "ls-tree", "-r", "--name-only", PINNED_COMMIT, "FormalConjectures"],
                        capture_output=True, text=True, check=True).stdout.split("\n")
    files = sorted(f for f in ls if f.endswith(".lean"))
    out_dir = root / "problems" / "fc"
    build = pathlib.Path(tempfile.mkdtemp(prefix="fc-build-", dir=root / "problems"))
    rows, unparsed, seen = [], [], set()
    for rel in files:
        path = pathlib.PurePosixPath(rel)
        src = subprocess.run(["git", "-C", str(fc), "show", f"{PINNED_COMMIT}:{rel}"],
                             capture_output=True, check=True).stdout.decode("utf-8")
        collection = rel.split("/")[1] if rel.count("/") >= 2 else "Other"
        for e in parse_file(src):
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
            if slug(collection) == "oeis":  # the module heading is the OEIS sequence name (CC BY-SA)
                num = re.sub(r"\D", "", path.stem)
                title = f"OEIS A{int(num):06d}: {e['full']}" if num else e["full"]
            else:
                title = f"{e['title']}: {e['full']}" if e["title"] else e["full"]
            url = SOURCE_URL.format(commit=commit, path=rel) + f"#L{e['line']}"
            d = build / slug(collection) / pid
            d.mkdir(parents=True, exist_ok=True)
            if e["value"]:
                defs = "".join(f" `{x}`" for x in e["answer_defs"])
                task = VALUE_TEST.format(defs=defs if defs else "")
            else:
                task = "Prove the statement, or prove its negation."
            coll = slug(collection)
            if coll in COPY_LIMITED:
                note, licence = COPY_LIMITED[coll](path)
                description = note
            else:
                licence = "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
                description = e["doc"] or "(The source gives no description for this declaration.)"
            body = f"""---
id: {pid}
title: {yaml_str(title)}
field: math
subfield: {yaml_str(subfield)}
kind: proof
task: {"determine-value" if e["value"] else "prove-or-disprove"}
checker: "Lean 4 + Mathlib at the formal-conjectures pin ({TOOLCHAIN})"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: {yaml_str(rel)}
source_url: {url}
source_commit: {commit}
declaration: {e['full']}
license: {yaml_str(licence)}
---

# {title}

Imported from [formal-conjectures]({url}), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

{description}

## Formal statement (from the source)

The authoritative statement is the declaration `{e['full']}` in the source file above, which may use definitions and notation from that file.

```lean
{e['kw']} {e['name']} {e['stmt']}
```

## Success test

{task} The proof must compile against the source file at commit `{commit}` with toolchain `{TOOLCHAIN}`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
"""
            body = vetting.apply(body, pid, VETTING)
            (d / "problem.md").write_text(body, encoding="utf-8")
            rows.append({"id": pid, "path": f"problems/fc/{slug(collection)}/{pid}/problem.md", "field": "math",
                         "subfield": subfield, "title": title, "kind": "proof", "checker": "Lean 4",
                         "status": "unvetted", "source": "formal-conjectures"})
    # Swap the finished tree in, so a failed run leaves the old one untouched and nothing stale lingers.
    if out_dir.exists():
        old = out_dir.with_name("fc-old-" + build.name)
        out_dir.rename(old)
        build.rename(out_dir)
        shutil.rmtree(old)
    else:
        build.rename(out_dir)
    print(f"imported {len(rows)} declarations; unparsed {len(unparsed)}", file=sys.stderr)
    for u in unparsed:
        print("UNPARSED", u, file=sys.stderr)
    return rows


if __name__ == "__main__":
    import json
    rows = main(sys.argv[1], sys.argv[2])
    out = pathlib.Path(sys.argv[2]) / "tools" / "import" / "out-formal-conjectures.json"
    out.write_text(json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
