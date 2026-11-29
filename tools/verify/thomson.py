#!/usr/bin/env python3
"""Compute the Coulomb energy of N points on the unit sphere (the Thomson problem).

Usage: python3 -I tools/verify/thomson.py <points.txt>

Input: one point per line, three decimal numbers x y z. Each point is scaled onto the unit
sphere, then E = sum over pairs of 1/|p_i - p_j| is computed in 60-digit decimal arithmetic,
so rounding in the input or in float arithmetic cannot change the reported value at the board's
tolerance (1e-7 relative). Invalid if a point is zero or two points coincide after scaling.
"""
import sys, pathlib
from decimal import Decimal, getcontext
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed  # noqa: E402

NAME = "thomson"
getcontext().prec = 60


def main():
    if len(sys.argv) != 2:
        malformed(NAME, "usage: thomson.py <points.txt>")
    path = sys.argv[1]
    pts = []
    for k, line in enumerate(open(path, encoding="ascii")):
        parts = line.split()
        if not parts:
            continue
        if len(parts) != 3:
            malformed(NAME, f"line {k + 1}: expected x y z")
        try:
            x, y, z = (Decimal(p) for p in parts)
        except Exception:
            malformed(NAME, f"line {k + 1}: not a number")
        if not all(c.is_finite() for c in (x, y, z)):
            malformed(NAME, f"line {k + 1}: not a finite number")
        r = (x * x + y * y + z * z).sqrt()
        if r == 0:
            report(NAME, path, False, reason=f"point {len(pts)} is zero")
        pts.append((x / r, y / r, z / r))
    if len(pts) < 2:
        malformed(NAME, "need at least two points")
    e = Decimal(0)
    for i in range(len(pts)):
        xi, yi, zi = pts[i]
        for j in range(i + 1, len(pts)):
            xj, yj, zj = pts[j]
            d2 = (xi - xj) ** 2 + (yi - yj) ** 2 + (zi - zj) ** 2
            if d2 == 0:
                report(NAME, path, False, reason=f"points {i} and {j} coincide")
            e += 1 / d2.sqrt()
    report(NAME, path, True, n=len(pts), energy=format(e, ".20f"))


if __name__ == "__main__":
    main()
