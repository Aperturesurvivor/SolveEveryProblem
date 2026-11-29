#!/usr/bin/env python3
"""Check a kissing configuration in R^d, exactly.

Usage: python3 -I tools/verify/kissing.py <vectors.txt> <d>

Input: one vector per line, d coordinates separated by spaces, each a plain integer, decimal
(like 0.25) or fraction (like -1/2); no exponents. 1 <= d <= 64, at most 200,000 vectors.
Vectors may be scaled: they are valid if all have the same squared norm r > 0 and every pair
has inner product at most r/2 (angle at least 60 degrees), in exact arithmetic. Then N unit
spheres can touch a central one, so the kissing number in dimension d is at least N.
Irrational coordinates (for example square roots) are not accepted.
"""
import sys, pathlib
from math import lcm
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, run, load_text, parse_rat, arg_int  # noqa: E402

NAME = "kissing"
MAX_VECTORS = 200_000


def main():
    if len(sys.argv) != 3:
        malformed(NAME, "usage: kissing.py <vectors.txt> <d>")
    path, d = sys.argv[1], arg_int(sys.argv[2], "d", 1, 64)
    vs = []
    for k, line in enumerate(load_text(path).splitlines()):
        parts = line.split()
        if not parts:
            continue
        if len(parts) != d:
            malformed(NAME, f"line {k + 1}: expected {d} coordinates")
        vs.append(tuple(parse_rat(p, f"line {k + 1} coordinate") for p in parts))
        if len(vs) > MAX_VECTORS:
            malformed(NAME, f"more than {MAX_VECTORS} vectors")
    if not vs:
        malformed(NAME, "no vectors")
    den = 1
    for v in vs:
        for x in v:
            den = lcm(den, x.denominator)
    iv = [tuple(int(x * den) for x in v) for v in vs]
    r = sum(x * x for x in iv[0])
    if r == 0:
        report(NAME, path, False, d=d, reason="zero vector")
    for i, v in enumerate(iv):
        if sum(x * x for x in v) != r:
            report(NAME, path, False, d=d, reason=f"vector {i} has a different norm")
    for i in range(len(iv)):
        a = iv[i]
        for j in range(i + 1, len(iv)):
            if 2 * sum(x * y for x, y in zip(a, iv[j])) > r:
                report(NAME, path, False, d=d, reason=f"vectors {i} and {j} are closer than 60 degrees")
    report(NAME, path, True, d=d, count=len(iv))


if __name__ == "__main__":
    run(NAME, main)
