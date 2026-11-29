#!/usr/bin/env python3
"""Turn the hand-compiled lists in sources/curated/*.tsv into problem files.

Usage: python3 -I tools/import/curated_tsv.py <repo root>

Each row becomes problems/<field>/<id>/problem.md with status `unvetted`. The lists were
written for this repo by agents from public sources (each row cites its source) and are
under this repo's licence. Column meanings are in sources/curated/SPEC.md.
"""
import csv, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import vetting  # noqa: E402

COLS = ["id", "field", "subfield", "title", "statement", "source_citation", "source_url",
        "open_evidence", "checker_kind", "formal_checker", "success_test", "why_no_lab",
        "difficulty", "agent_progress", "notes"]
KINDS = {"proof", "construction", "measurement", "prediction", "curation", "proposal"}
FIELDS = {"math", "cs", "bio-med", "game-theory", "physics-chem", "other"}


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main(root):
    root = pathlib.Path(root)
    global VETTING
    VETTING = vetting.load(root)
    rows, seen = [], set()
    for tsv in sorted((root / "sources" / "curated").glob("*.tsv")):
        with tsv.open(encoding="utf-8", newline="") as fh:
            r = csv.DictReader(fh, delimiter="\t")
            if r.fieldnames != COLS:
                sys.exit(f"{tsv.name}: header does not match SPEC.md")
            for e in r:
                pid = e["id"].strip()
                if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,90}", pid) or pid in seen:
                    sys.exit(f"{tsv.name}: bad or duplicate id {pid!r}")
                if e["checker_kind"] not in KINDS or e["field"] not in FIELDS:
                    sys.exit(f"{tsv.name}: {pid}: bad kind or field")
                seen.add(pid)
                urls = [u.strip() for u in e["source_url"].split(";") if u.strip()]
                if not urls or not all(u.startswith(("https://", "http://")) for u in urls):
                    sys.exit(f"{tsv.name}: {pid}: bad source_url")
                proposal = e["checker_kind"] == "proposal"
                lab_head = "What needs a lab, and what does not" if proposal else "Why no lab is needed"
                lab_check = ("- [ ] The proposal has every section in `docs/beyond-lean.md` and the four-item rubric from three reviewers on different models; it stays `proposed`, never a result."
                             if proposal else
                             "- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.")
                d = root / "problems" / e["field"] / pid
                d.mkdir(parents=True, exist_ok=True)
                body = f"""---
id: {pid}
title: {q(e['title'])}
field: {e['field']}
subfield: {q(e['subfield'])}
kind: {e['checker_kind']}
checker: {q(e['formal_checker'])}
status: unvetted
review: pending
difficulty: {e['difficulty']}
agent_progress: {e['agent_progress']}
source: curated
citation: {q(e['source_citation'])}
source_url: {urls[0]}
source_urls: {q(" ; ".join(urls))}
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# {e['title']}

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

{e['statement']}

## Why it is open

{e['open_evidence']}

Source: {e['source_citation']} ({' ; '.join(urls)})

## Checker

Kind: `{e['checker_kind']}`. {e['formal_checker']}

## Success test

{e['success_test']}

## {lab_head}

{e['why_no_lab']}

## Notes

{e['notes'] or '(none)'}

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
{lab_check}
"""
                body = vetting.apply(body, pid, VETTING)
                (d / "problem.md").write_text(body, encoding="utf-8")
                rows.append({"id": pid, "path": (d / "problem.md").relative_to(root).as_posix(),
                             "field": e["field"], "subfield": e["subfield"], "title": e["title"],
                             "kind": e["checker_kind"], "checker": e["formal_checker"],
                             "status": "unvetted", "difficulty": e["difficulty"],
                             "agent_progress": e["agent_progress"], "source": "curated"})
    print(f"imported {len(rows)} curated rows", file=sys.stderr)
    return rows


if __name__ == "__main__":
    rows = main(sys.argv[1])
    (pathlib.Path(sys.argv[1]) / "tools" / "import" / "out-curated.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=0), encoding="utf-8")
