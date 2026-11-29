#!/usr/bin/env python3
"""Check a snake (induced path) in the n-dimensional hypercube Q_n.

Usage: python3 -I tools/verify/snake.py <snake.txt> <n>

Input: one vertex per line, as an n-character 0/1 string (most significant bit first),
1 <= n <= 30. Valid if consecutive vertices differ in exactly one bit, all vertices are
distinct, and no two non-consecutive vertices are adjacent. The reported length is the number
of edges (vertices minus one), the convention used by the snake-in-the-box record tables.
Ends that are adjacent count as a chord, so such a path is rejected (an induced path cannot close up; a coil is a different problem).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import report, malformed, run, load_text, arg_int  # noqa: E402

NAME = "snake"


def main():
    if len(sys.argv) != 3:
        malformed(NAME, "usage: snake.py <snake.txt> <n>")
    path, n = sys.argv[1], arg_int(sys.argv[2], "n", 1, 30)
    vs = []
    for line in load_text(path).splitlines():
        line = line.strip()
        if not line:
            continue
        if len(line) != n or set(line) - {"0", "1"}:
            malformed(NAME, f"bad vertex {line[:50]!r}")
        vs.append(int(line, 2))
    if len(vs) < 2:
        malformed(NAME, "need at least two vertices")
    pos = {}
    for i, v in enumerate(vs):
        if v in pos:
            report(NAME, path, False, n=n, reason=f"vertex repeated at {pos[v]} and {i}")
        pos[v] = i
    for i in range(len(vs) - 1):
        d = vs[i] ^ vs[i + 1]
        if d == 0 or d & (d - 1):
            report(NAME, path, False, n=n, reason=f"steps {i}->{i + 1} are not adjacent")
    for i, v in enumerate(vs):
        for b in range(n):
            j = pos.get(v ^ (1 << b))
            if j is not None and abs(i - j) != 1:
                report(NAME, path, False, n=n, reason=f"chord between positions {i} and {j}")
    report(NAME, path, True, n=n, edges=len(vs) - 1)


if __name__ == "__main__":
    run(NAME, main)
