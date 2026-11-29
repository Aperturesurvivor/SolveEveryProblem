#!/usr/bin/env python3
"""Check a matrix multiplication decomposition (a bilinear algorithm), exactly.

Usage: python3 -I tools/verify/matmul.py <decomposition.json>

Input JSON: {"m": m, "n": n, "p": p, "ring": "Z" | "Q" | "F2",
             "terms": [{"a": m x n matrix, "b": n x p matrix, "c": m x p matrix}, ...]}
Entries are integers, or rationals as strings like "1/2" (ring Q only). It is valid if for all
indices sum over terms of a[i][j] * b[k][l] * c[s][u] equals 1 when j == k, i == s and l == u,
and 0 otherwise (computed mod 2 for F2). This is the matrix multiplication tensor <m,n,p>
with C = A B, entry C[s][u] = sum over terms of c[s][u] * (sum a[i][j] A[i][j]) * (sum b[k][l] B[k][l]).
The rank is the number of terms.
"""
import json, sys, pathlib
from fractions import Fraction
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed  # noqa: E402

NAME = "matmul"


def num(x, ring):
    if ring == "Q":
        return Fraction(x)
    if isinstance(x, bool) or not isinstance(x, int):
        raise ValueError("integer entries only for rings Z and F2")
    return x


def main():
    if len(sys.argv) != 2:
        malformed(NAME, "usage: matmul.py <decomposition.json>")
    path = sys.argv[1]
    try:
        d = json.load(open(path, encoding="utf-8"))
        m, n, p, ring = int(d["m"]), int(d["n"]), int(d["p"]), d["ring"]
        if ring not in ("Z", "Q", "F2") or min(m, n, p) < 1:
            raise ValueError("bad ring or shape")
        terms = []
        for t in d["terms"]:
            a = [[num(x, ring) for x in row] for row in t["a"]]
            b = [[num(x, ring) for x in row] for row in t["b"]]
            c = [[num(x, ring) for x in row] for row in t["c"]]
            if (len(a), len(b), len(c)) != (m, n, m) or any(len(r) != n for r in a) \
                    or any(len(r) != p for r in b) or any(len(r) != p for r in c):
                raise ValueError("a term has the wrong shape")
            terms.append((a, b, c))
    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as e:
        malformed(NAME, str(e))
    for i in range(m):
        for j in range(n):
            for k in range(n):
                for l in range(p):
                    for s in range(m):
                        for u in range(p):
                            v = sum(a[i][j] * b[k][l] * c[s][u] for a, b, c in terms)
                            want = 1 if (j == k and i == s and l == u) else 0
                            if ring == "F2":
                                v %= 2
                            if v != want:
                                report(NAME, path, False, shape=[m, n, p], ring=ring, rank=len(terms),
                                       reason=f"wrong coefficient at a[{i}][{j}] b[{k}][{l}] c[{s}][{u}]")
    report(NAME, path, True, shape=[m, n, p], ring=ring, rank=len(terms))


if __name__ == "__main__":
    main()
