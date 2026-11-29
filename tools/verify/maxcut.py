#!/usr/bin/env python3
"""Compute the weight of a cut in a G-set graph.

Usage: python3 -I tools/verify/maxcut.py <graph file> <cut.txt>

Graph file: the G-set format, first line "n m", then m lines "i j w" with vertices 1..n and
integer weights. Cut file: n characters 0/1 (spaces and newlines ignored), the side of each
vertex in order. Reports the total weight of edges whose ends are on different sides. This
checks a claimed cut value only; an optimality claim needs a separate certificate.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, sha256  # noqa: E402

NAME = "maxcut"


def main():
    if len(sys.argv) != 3:
        malformed(NAME, "usage: maxcut.py <graph file> <cut.txt>")
    gpath, cpath = sys.argv[1], sys.argv[2]
    lines = [l.split() for l in open(gpath, encoding="ascii") if l.strip()]
    try:
        n, m = int(lines[0][0]), int(lines[0][1])
        edges = [(int(a), int(b), int(w)) for a, b, w in lines[1:]]
    except (ValueError, IndexError):
        malformed(NAME, "graph file is not in G-set format")
    if len(edges) != m or any(not (1 <= a <= n and 1 <= b <= n) or a == b for a, b, _ in edges):
        malformed(NAME, "graph file has a wrong edge count or a bad edge")
    side = "".join(open(cpath, encoding="ascii").read().split())
    if len(side) != n or set(side) - {"0", "1"}:
        malformed(NAME, f"cut file must hold {n} characters 0/1")
    value = sum(w for a, b, w in edges if side[a - 1] != side[b - 1])
    report(NAME, cpath, True, graph_sha256=sha256(gpath), n=n, m=m, cut_value=value)


if __name__ == "__main__":
    main()
