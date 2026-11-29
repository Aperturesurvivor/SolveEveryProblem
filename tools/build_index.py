#!/usr/bin/env python3
"""Build problems/index.csv from the front matter of every problems/**/problem.md.

Usage: python3 -I tools/build_index.py <repo root>

The index is sorted by id and has one row per problem. Agents can sort and filter it
by field, kind, status, difficulty and agent_progress.
"""
import csv, pathlib, re, sys

COLS = ["id", "field", "subfield", "kind", "status", "difficulty", "agent_progress",
        "title", "checker", "source", "citation", "license", "path"]


def front_matter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        k, sep, v = line.partition(":")
        if not sep or line.startswith(" ") or line.startswith("-"):
            continue
        v = v.strip()
        v = re.sub(r"\s+#.*$", "", v) if not v.startswith('"') else v
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        out[k.strip()] = v
    return out


def main(root):
    root = pathlib.Path(root)
    rows = []
    for p in sorted((root / "problems").rglob("problem.md")):
        fm = front_matter(p.read_text(encoding="utf-8"))
        if not fm or "id" not in fm:
            sys.exit(f"{p}: no front matter with an id")
        fm["path"] = p.relative_to(root).as_posix()
        rows.append({c: fm.get(c, "") for c in COLS})
    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)):
        sys.exit("duplicate ids in problems/")
    rows.sort(key=lambda r: r["id"])
    with (root / "problems" / "index.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"indexed {len(rows)} problems", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1])
