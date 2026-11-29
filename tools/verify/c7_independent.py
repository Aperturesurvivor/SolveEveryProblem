#!/usr/bin/env python3
"""Check an independent set in a strong power of the 7-cycle, for Shannon capacity bounds.

Usage: python3 -I tools/verify/c7_independent.py <certificate.json>

Certificate JSON: {"factors": [{"k": k, "set": [[x1, ..., xk], ...]}, ...]} with JSON integer
entries 0..6, 1 to 1000 factors, 1 <= k <= 20 and a non-empty set of at most 200000 tuples per
factor, and a total checking budget. Each factor must be an independent set in C7^k (strong product): two distinct tuples
are adjacent when every coordinate differs by 0 or +-1 mod 7. The product of independent sets
is independent in the product power, so the certificate shows alpha(C7^K) >= M with K the sum
of the k and M the product of the set sizes, and Theta(C7) >= M^(1/K). The verifier reports K,
M and the bound. Compare with the frozen record exactly: the bound beats a record R when
M > R^K.
"""
import itertools, math, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, run, load_json, json_int, json_list, Malformed  # noqa: E402

NAME = "c7_independent"
SHIFTS = (-1, 0, 1)
MAX_FACTORS, MAX_K, MAX_SET = 1000, 20, 200_000
MAX_WORK = 20_000_000  # total over all factors, about 30 s


def independent(k, pts, budget):
    """Returns (reason or None, work used). Raises Malformed when the work would pass budget."""
    s = set(pts)
    if len(s) != len(pts):
        return "a tuple is repeated", 0
    pair_work = len(pts) * (len(pts) - 1) // 2
    nbr_work = len(pts) * 3 ** k
    work = min(pair_work, nbr_work)
    if work > budget:
        raise Malformed(f"the certificate is too large to check here (work budget {MAX_WORK})")
    if pair_work <= nbr_work:
        for x, y in itertools.combinations(pts, 2):
            if all((a - b) % 7 in (0, 1, 6) for a, b in zip(x, y)):
                return f"{list(x)} and {list(y)} are adjacent", work
    else:
        for x in pts:
            for d in itertools.product(SHIFTS, repeat=k):
                if any(d):
                    y = tuple((a + b) % 7 for a, b in zip(x, d))
                    if y in s:
                        return f"{list(x)} and {list(y)} are adjacent", work
    return None, work


def main():
    if len(sys.argv) != 2:
        malformed(NAME, "usage: c7_independent.py <certificate.json>")
    path = sys.argv[1]
    cert = load_json(path)
    if type(cert) is not dict:
        raise Malformed("top level must be a JSON object")
    raw = json_list(cert.get("factors"), "factors")
    if not 1 <= len(raw) <= MAX_FACTORS:
        raise Malformed(f"need 1 to {MAX_FACTORS} factors")
    factors = []
    for idx, f in enumerate(raw):
        if type(f) is not dict:
            raise Malformed(f"factor {idx} must be a JSON object")
        k = json_int(f.get("k"), f"factor {idx} k")
        if not 1 <= k <= MAX_K:
            raise Malformed(f"factor {idx}: k must be between 1 and {MAX_K}")
        tuples = json_list(f.get("set"), f"factor {idx} set")
        if not 1 <= len(tuples) <= MAX_SET:
            raise Malformed(f"factor {idx}: the set must hold 1 to {MAX_SET} tuples")
        pts = []
        for t in tuples:
            t = json_list(t, f"factor {idx} tuple")
            if len(t) != k:
                raise Malformed(f"factor {idx}: every tuple must have {k} entries")
            t = tuple(json_int(v, f"factor {idx} entry") for v in t)
            if min(t) < 0 or max(t) > 6:
                raise Malformed(f"factor {idx}: entries must be 0..6")
            pts.append(t)
        factors.append((k, pts))
    K, M, budget = 0, 1, MAX_WORK
    for idx, (k, pts) in enumerate(factors):
        why, used = independent(k, pts, budget)
        budget -= used
        if why:
            report(NAME, path, False, reason=f"factor {idx}: {why}")
        K += k
        M *= len(pts)
    report(NAME, path, True, K=K, M=str(M), bound=repr(math.exp(math.log(M) / K)),
           note="the bound is rounded; compare M > R^K exactly")


if __name__ == "__main__":
    run(NAME, main)
