#!/usr/bin/env python3
"""Check an independent set in a strong power of the 7-cycle, for Shannon capacity bounds.

Usage: python3 -I tools/verify/c7_independent.py <certificate.json>

Certificate JSON: {"factors": [{"k": k, "set": [[x1, ..., xk], ...]}, ...]} with entries 0..6.
Each factor must be an independent set in C7^k (strong product): two distinct tuples are
adjacent when every coordinate differs by 0 or +-1 mod 7. The product of independent sets is
independent in the product power, so the certificate shows alpha(C7^K) >= M with K the sum of
the k and M the product of the set sizes, and Theta(C7) >= M^(1/K). The verifier reports K, M
and the bound. Compare with the frozen record exactly: the bound beats a record R when M > R^K.
"""
import itertools, json, math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed  # noqa: E402

NAME = "c7_independent"
SHIFTS = (-1, 0, 1)


def independent(k, pts):
    s = set(pts)
    if len(s) != len(pts):
        return "a tuple is repeated"
    if 3 ** k <= len(pts):
        for x in pts:
            for d in itertools.product(SHIFTS, repeat=k):
                if any(d):
                    y = tuple((a + b) % 7 for a, b in zip(x, d))
                    if y in s:
                        return f"{list(x)} and {list(y)} are adjacent"
    else:
        for x, y in itertools.combinations(pts, 2):
            if all((a - b) % 7 in (0, 1, 6) for a, b in zip(x, y)):
                return f"{list(x)} and {list(y)} are adjacent"
    return None


def main():
    if len(sys.argv) != 2:
        malformed(NAME, "usage: c7_independent.py <certificate.json>")
    path = sys.argv[1]
    try:
        cert = json.load(open(path, encoding="utf-8"))
        factors = []
        for f in cert["factors"]:
            k = int(f["k"])
            pts = [tuple(int(v) for v in t) for t in f["set"]]
            if k < 1 or not pts or any(len(t) != k or min(t) < 0 or max(t) > 6 for t in pts):
                raise ValueError("bad factor")
            factors.append((k, pts))
    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as e:
        malformed(NAME, str(e))
    K, M = 0, 1
    for idx, (k, pts) in enumerate(factors):
        why = independent(k, pts)
        if why:
            report(NAME, path, False, reason=f"factor {idx}: {why}")
        K += k
        M *= len(pts)
    report(NAME, path, True, K=K, M=str(M), bound=math.exp(math.log(M) / K),
           note="compare M > R^K exactly")


if __name__ == "__main__":
    main()
