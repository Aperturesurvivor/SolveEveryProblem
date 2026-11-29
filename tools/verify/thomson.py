#!/usr/bin/env python3
"""Compute the Coulomb energy of N points on the unit sphere (the Thomson problem).

Usage: python3 -I tools/verify/thomson.py <points.txt>

Input: one point per line, three decimal numbers x y z (plain digits, an optional fraction
part and an optional exponent of at most three digits, such as 1.25e-3), 2 <= N <= 5000. Each
point is scaled onto the unit sphere, then E = sum over pairs of 1/|p_i - p_j| is computed in
60-digit decimal arithmetic, so rounding in float arithmetic cannot change the reported value
at the board's tolerance (1e-7 relative). Invalid if a point is zero or two points coincide
after scaling. The report also gives the smallest distance between two points. N = 5000 takes
several minutes; that is a limit of the arithmetic, not of the verdict.
"""
import re, sys, pathlib
from decimal import Decimal, getcontext
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, run, load_text  # noqa: E402

NAME = "thomson"
MAX_N = 5000
NUM_RE = re.compile(r"-?\d{1,40}(?:\.\d{1,40})?(?:[eE][-+]?\d{1,3})?")
getcontext().prec = 60


def num(s, k):
    if not NUM_RE.fullmatch(s):
        malformed(NAME, f"line {k}: {s!r} is not a plain decimal number")
    return Decimal(s)


def main():
    if len(sys.argv) != 2:
        malformed(NAME, "usage: thomson.py <points.txt>")
    path = sys.argv[1]
    pts = []
    for k, line in enumerate(load_text(path).splitlines(), 1):
        parts = line.split()
        if not parts:
            continue
        if len(parts) != 3:
            malformed(NAME, f"line {k}: expected x y z")
        if len(pts) >= MAX_N:
            malformed(NAME, f"more than {MAX_N} points")
        x, y, z = (num(p, k) for p in parts)
        m = max(abs(x), abs(y), abs(z))
        if m == 0:
            report(NAME, path, False, reason=f"point {len(pts)} is zero")
        x, y, z = x / m, y / m, z / m
        r = (x * x + y * y + z * z).sqrt()
        pts.append((x / r, y / r, z / r))
    if len(pts) < 2:
        malformed(NAME, "need at least two points")
    e = Decimal(0)
    dmin2 = None
    for i in range(len(pts)):
        xi, yi, zi = pts[i]
        for j in range(i + 1, len(pts)):
            xj, yj, zj = pts[j]
            d2 = (xi - xj) ** 2 + (yi - yj) ** 2 + (zi - zj) ** 2
            if d2 == 0:
                report(NAME, path, False, reason=f"points {i} and {j} coincide")
            if dmin2 is None or d2 < dmin2:
                dmin2 = d2
            e += 1 / d2.sqrt()
    report(NAME, path, True, n=len(pts), energy=format(e, ".20f"),
           min_distance=format(dmin2.sqrt(), ".20f"))


if __name__ == "__main__":
    run(NAME, main)
