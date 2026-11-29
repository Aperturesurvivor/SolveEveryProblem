#!/usr/bin/env python3
"""Check a Ramsey lower-bound graph: no clique of size s and no independent set of size t.

Usage: python3 -I tools/verify/ramsey.py <graph.txt> <s> <t>

Input: first line n, then n lines of n characters 0/1, the adjacency matrix (symmetric,
zero diagonal), 1 <= n <= 2000 and s, t >= 2. A valid graph shows R(s,t) >= n+1. The search is
exact (branch and bound with a greedy colouring bound), so a valid verdict is a proof for this
graph. Large t on dense complements can take a long time; that is a limit of the search, not
of the verdict.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, run, load_text, parse_int, arg_int  # noqa: E402

NAME = "ramsey"
MAX_N = 2000


def read(path):
    lines = [l.strip() for l in load_text(path).splitlines() if l.strip()]
    if not lines:
        malformed(NAME, "empty file")
    n = parse_int(lines[0], "n")
    if not 1 <= n <= MAX_N:
        malformed(NAME, f"n must be between 1 and {MAX_N}")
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


def find_clique(adj, k):
    """A clique of size k in the graph given by bitset rows, or None. Requires k >= 1."""
    n = len(adj)

    def colour_order(cand):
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
            if w is not None:
                return w
            clique.pop()
            cand &= ~(1 << v)
        return None

    return expand([], (1 << n) - 1)


def main():
    if len(sys.argv) != 4:
        malformed(NAME, "usage: ramsey.py <graph.txt> <s> <t>")
    path = sys.argv[1]
    s, t = arg_int(sys.argv[2], "s", 2, 10 ** 6), arg_int(sys.argv[3], "t", 2, 10 ** 6)
    n, adj = read(path)
    sys.setrecursionlimit(max(1000, 4 * n + 100))
    full = (1 << n) - 1
    comp = [(full & ~a) & ~(1 << i) for i, a in enumerate(adj)]
    w = find_clique(adj, s)
    if w is not None:
        report(NAME, path, False, n=n, s=s, t=t, reason=f"clique of size {s}", witness=sorted(w))
    w = find_clique(comp, t)
    if w is not None:
        report(NAME, path, False, n=n, s=s, t=t, reason=f"independent set of size {t}", witness=sorted(w))
    report(NAME, path, True, n=n, s=s, t=t, shows=f"R({s},{t}) >= {n + 1}")


if __name__ == "__main__":
    run(NAME, main)
