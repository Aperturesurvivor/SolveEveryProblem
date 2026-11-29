#!/usr/bin/env python3
"""Check a matrix multiplication decomposition (a bilinear algorithm), exactly.

Usage: python3 -I tools/verify/matmul.py <decomposition.json>

Input JSON: {"m": m, "n": n, "p": p, "ring": "Z" | "Q" | "F2",
             "terms": [{"a": m x n matrix, "b": n x p matrix, "c": m x p matrix}, ...]}
with 1 <= m, n, p <= 16 and at most 20000 terms. Entries are JSON integers; for ring Q they may
also be strings holding an integer, a decimal or a fraction such as "1/2". It is valid if for
all indices the sum over terms of a[i][j] * b[k][l] * c[s][u] equals 1 when j == k, i == s and
l == u, and 0 otherwise (computed mod 2 for F2). This is the matrix multiplication tensor
<m,n,p>: with C = A B, entry C[s][u] = sum over terms of c[s][u] * (sum a[i][j] A[i][j]) *
(sum b[k][l] B[k][l]). The rank is the number of terms.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, run, load_json, json_int, json_list, parse_rat, Malformed  # noqa: E402

NAME = "matmul"
MAX_DIM, MAX_TERMS, MAX_WORK, MAX_KEYS = 16, 20000, 20_000_000, 2_000_000


def entry(x, ring, what):
    if ring == "Q" and isinstance(x, str):
        return parse_rat(x, what)
    return json_int(x, what)


def mat(v, rows, cols, ring, what):
    rws = json_list(v, what)
    if len(rws) != rows:
        raise Malformed(f"{what} must have {rows} rows")
    out = []
    for i, r in enumerate(rws):
        r = json_list(r, f"{what} row {i}")
        if len(r) != cols:
            raise Malformed(f"{what} row {i} must have {cols} entries")
        out.append([entry(x, ring, f"{what}[{i}]") for x in r])
    return out


def nonzero(mx):
    return [((i, j), v) for i, r in enumerate(mx) for j, v in enumerate(r) if v != 0]


def main():
    if len(sys.argv) != 2:
        malformed(NAME, "usage: matmul.py <decomposition.json>")
    path = sys.argv[1]
    d = load_json(path)
    if type(d) is not dict:
        raise Malformed("top level must be a JSON object")
    m, n, p = (json_int(d.get(k), k) for k in ("m", "n", "p"))
    ring = d.get("ring")
    if ring not in ("Z", "Q", "F2"):
        raise Malformed("ring must be Z, Q or F2")
    if not all(1 <= x <= MAX_DIM for x in (m, n, p)):
        raise Malformed(f"m, n and p must be between 1 and {MAX_DIM}")
    raw = json_list(d.get("terms"), "terms")
    if len(raw) > MAX_TERMS:
        raise Malformed(f"more than {MAX_TERMS} terms")
    terms, work = [], 0
    for t, term in enumerate(raw):
        if type(term) is not dict:
            raise Malformed(f"term {t} must be a JSON object")
        a = nonzero(mat(term.get("a"), m, n, ring, f"term {t} a"))
        b = nonzero(mat(term.get("b"), n, p, ring, f"term {t} b"))
        c = nonzero(mat(term.get("c"), m, p, ring, f"term {t} c"))
        work += len(a) * len(b) * len(c)
        if work > MAX_WORK:
            raise Malformed("decomposition is too dense to check here")
        terms.append((a, b, c))
    acc = {}
    for a, b, c in terms:
        for (i, j), x in a:
            for (k, l), y in b:
                xy = x * y
                for (s, u), z in c:
                    key = (i, j, k, l, s, u)
                    acc[key] = acc.get(key, 0) + xy * z
                    if len(acc) > MAX_KEYS:
                        raise Malformed("decomposition touches too many tensor entries to check here")
    target = {(i, j, j, l, i, l) for i in range(m) for j in range(n) for l in range(p)}
    for key in sorted(set(acc) | target):
        v = acc.get(key, 0)
        if ring == "F2":
            v %= 2
        want = 1 if key in target else 0
        if v != want:
            i, j, k, l, s, u = key
            report(NAME, path, False, shape=[m, n, p], ring=ring, rank=len(terms),
                   reason=f"coefficient of a[{i}][{j}] b[{k}][{l}] c[{s}][{u}] is {v}, want {want}")
    report(NAME, path, True, shape=[m, n, p], ring=ring, rank=len(terms))


if __name__ == "__main__":
    run(NAME, main)
