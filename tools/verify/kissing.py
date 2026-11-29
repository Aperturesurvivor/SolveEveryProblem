#!/usr/bin/env python3
"""Check a kissing configuration in R^d, exactly.

Usage: python3 -I tools/verify/kissing.py <vectors.txt> <d>

Input: one vector per line, d coordinates (integers, exact decimals like 0.25, or rationals like -1/2) separated by
spaces. The vectors may be scaled: they are valid if all have the same squared norm r > 0 and
every pair has inner product at most r/2 (angle at least 60 degrees), in exact arithmetic.
Then N unit spheres can touch a central one, so the kissing number in dimension d is at least N.
Coordinates outside the rationals (for example square roots) are not accepted.
"""
import sys, pathlib
from fractions import Fraction
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed  # noqa: E402

NAME = "kissing"


def main():
    if len(sys.argv) != 3:
        malformed(NAME, "usage: kissing.py <vectors.txt> <d>")
    path, d = sys.argv[1], int(sys.argv[2])
    vs = []
    for k, line in enumerate(open(path, encoding="ascii")):
        parts = line.split()
        if not parts:
            continue
        if len(parts) != d:
            malformed(NAME, f"line {k + 1}: expected {d} coordinates")
        try:
            vs.append(tuple(Fraction(p) for p in parts))
        except (ValueError, ZeroDivisionError):
            malformed(NAME, f"line {k + 1}: coordinates must be integers or rationals a/b")
    if not vs:
        malformed(NAME, "no vectors")
    # clear denominators so the pairwise check runs on integers
    from math import lcm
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
    main()
