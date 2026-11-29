#!/usr/bin/env python3
"""Check a Ramsey lower-bound graph: no clique of size s and no independent set of size t.

Usage: python3 -I tools/verify/ramsey.py <graph.txt> <s> <t>

Input: first line n, then n lines of n characters 0/1, the adjacency matrix (symmetric,
zero diagonal). A valid graph shows R(s,t) >= n+1. The search is exact (branch and bound
with a greedy colouring bound), so a valid verdict is a proof for this graph.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed  # noqa: E402

NAME = "ramsey"


def read(path):
    lines = [l.strip() for l in open(path, encoding="ascii") if l.strip()]
    n = int(lines[0])
    rows = lines[1:]
    if len(rows) != n or any(len(r) != n or set(r) - {"0", "1"} for r in rows):
        malformed(NAME, "expected n rows of n characters 0/1")
    adj = [0] * n
    for i, r in enumerate(rows):
        if r[i] != "0":
            malformed(NAME, f"nonzero diagonal at {i}")
        for j, c in enumerate(r):
            if c == "1":
                if rows[j][i] != "1":
                    malformed(NAME, f"not symmetric at {i},{j}")
                adj[i] |= 1 << j
    return n, adj


def has_clique(adj, k):
    """True if the graph given by bitset rows adj has a clique of size k. Returns a witness."""
    n = len(adj)

    def colour_order(cand):
        # greedy colouring of cand; returns vertices with colour numbers, ascending
        order, colours, c, rest = [], [], 0, cand
        while rest:
            c += 1
            q = rest
            while q:
                v = (q & -q).bit_length() - 1
                q &= ~(1 << v)
                q &= ~adj[v]
                rest &= ~(1 << v)
                order.append(v)
                colours.append(c)
        return order, colours

    def expand(clique, cand):
        if len(clique) >= k:
            return list(clique)
        order, colours = colour_order(cand)
        for idx in range(len(order) - 1, -1, -1):
            if len(clique) + colours[idx] < k:
                return None
            v = order[idx]
            clique.append(v)
            w = expand(clique, cand & adj[v])
            if w:
                return w
            clique.pop()
            cand &= ~(1 << v)
        return None

    return expand([], (1 << n) - 1)


def main():
    if len(sys.argv) != 4:
        malformed(NAME, "usage: ramsey.py <graph.txt> <s> <t>")
    path, s, t = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    n, adj = read(path)
    full = (1 << n) - 1
    comp = [(full & ~a) & ~(1 << i) for i, a in enumerate(adj)]
    w = has_clique(adj, s)
    if w:
        report(NAME, path, False, n=n, s=s, t=t, reason=f"clique of size {s}", witness=sorted(w))
    w = has_clique(comp, t)
    if w:
        report(NAME, path, False, n=n, s=s, t=t, reason=f"independent set of size {t}", witness=sorted(w))
    report(NAME, path, True, n=n, s=s, t=t, shows=f"R({s},{t}) >= {n + 1}")


if __name__ == "__main__":
    main()
