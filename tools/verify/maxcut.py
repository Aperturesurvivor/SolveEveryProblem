#!/usr/bin/env python3
"""Compute the weight of a cut in a G-set graph, and optionally check a claimed value.

Usage: python3 -I tools/verify/maxcut.py <graph file> <cut.txt> [claimed value]

Graph file: the G-set format, first line "n m", then m lines "i j w" with vertices 1..n,
plain integer weights, no loops and no repeated vertex pair. Cut file: n characters 0/1
(spaces and newlines ignored), the side of each vertex in order. Reports the total weight of
edges whose ends are on different sides. With a claimed value, the cut is valid only if its
weight equals that value. This checks a cut value only; an optimality claim needs a separate
certificate.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, run, load_text, parse_int, sha256  # noqa: E402

NAME = "maxcut"
MAX_N = 10_000_000


def main():
    if len(sys.argv) not in (3, 4):
        malformed(NAME, "usage: maxcut.py <graph file> <cut.txt> [claimed value]")
    gpath, cpath = sys.argv[1], sys.argv[2]
    claimed = parse_int(sys.argv[3], "claimed value") if len(sys.argv) == 4 else None
    lines = [l.split() for l in load_text(gpath).splitlines() if l.strip()]
    if not lines or len(lines[0]) != 2:
        malformed(NAME, "graph file must start with a line \"n m\"")
    n, m = parse_int(lines[0][0], "n"), parse_int(lines[0][1], "m")
    if not 1 <= n <= MAX_N or m < 0:
        malformed(NAME, f"n must be between 1 and {MAX_N} and m must not be negative")
    if len(lines) - 1 != m:
        malformed(NAME, f"graph file has {len(lines) - 1} edge lines, header says {m}")
    edges, seen = [], set()
    for k, parts in enumerate(lines[1:], 2):
        if len(parts) != 3:
            malformed(NAME, f"graph line {k}: expected \"i j w\"")
        a, b, w = (parse_int(x, f"graph line {k}") for x in parts)
        if not (1 <= a <= n and 1 <= b <= n) or a == b:
            malformed(NAME, f"graph line {k}: bad edge {a} {b}")
        pair = (min(a, b), max(a, b))
        if pair in seen:
            malformed(NAME, f"graph line {k}: edge {a} {b} is repeated")
        seen.add(pair)
        edges.append((a, b, w))
    side = "".join(load_text(cpath).split())
    if len(side) != n or set(side) - {"0", "1"}:
        malformed(NAME, f"cut file must hold {n} characters 0/1")
    value = sum(w for a, b, w in edges if side[a - 1] != side[b - 1])
    fields = dict(graph_sha256=sha256(gpath), n=n, m=m, cut_value=value)
    if claimed is not None:
        fields["claimed_value"] = claimed
        if value != claimed:
            report(NAME, cpath, False, reason="cut value differs from the claimed value", **fields)
    report(NAME, cpath, True, **fields)


if __name__ == "__main__":
    run(NAME, main)
