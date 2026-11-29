#!/usr/bin/env python3
"""Self-tests for tools/verify: known valid and invalid certificates. Run with python3 -I."""
import itertools, json, pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent.parent
TMP = pathlib.Path(tempfile.mkdtemp(prefix="verify-tests-"))
fails = 0


def write(name, text):
    p = TMP / name
    p.write_text(text, encoding="ascii")
    return str(p)


def run(script, args, want, check=None):
    global fails
    try:
        r = subprocess.run([sys.executable, "-I", str(HERE / script), *args], capture_output=True, text=True,
                           timeout=60)
    except subprocess.TimeoutExpired:
        fails += 1
        print("FAIL", script, args[0].split("/")[-1], "timed out")
        return
    out = json.loads(r.stdout) if r.stdout.strip() else {}
    ok = r.returncode == want and (check is None or check(out))
    if not ok:
        fails += 1
    print(("ok  " if ok else "FAIL"), script, args[0].split("/")[-1], r.returncode, r.stdout.strip()[:160])


def matrix(n, edge):
    return f"{n}\n" + "\n".join("".join("1" if i != j and edge(i, j) else "0" for j in range(n)) for i in range(n)) + "\n"


# Ramsey: Paley(17) shows R(4,4) >= 18; C5 shows R(3,3) >= 6; K5 fails.
qr = {(x * x) % 17 for x in range(1, 17)}
run("ramsey.py", [write("paley17.txt", matrix(17, lambda i, j: (i - j) % 17 in qr)), "4", "4"], 0,
    lambda o: o["shows"] == "R(4,4) >= 18")
run("ramsey.py", [write("c5.txt", matrix(5, lambda i, j: (i - j) % 5 in (1, 4))), "3", "3"], 0)
run("ramsey.py", [write("paley17b.txt", matrix(17, lambda i, j: (i - j) % 17 in qr)), "4", "3"], 1)
run("ramsey.py", [write("k5.txt", matrix(5, lambda i, j: True)), "4", "2"], 1)
run("ramsey.py", [write("asym.txt", "3\n010\n000\n000\n"), "3", "3"], 2)

# Snake: the longest snake in Q3 has 4 edges; a chord or a jump fails.
run("snake.py", [write("q3.txt", "000\n001\n011\n111\n110\n"), "3"], 0, lambda o: o["edges"] == 4)
run("snake.py", [write("chord.txt", "000\n001\n011\n010\n"), "3"], 1)
run("snake.py", [write("jump.txt", "000\n011\n"), "3"], 1)
run("snake.py", [write("rep.txt", "000\n001\n000\n"), "3"], 1)

# Kissing: D4 roots (24 in dim 4) and E8 roots (240 in dim 8) are valid; adding a vector fails.
d4 = []
for i, j in itertools.combinations(range(4), 2):
    for a, b in itertools.product((1, -1), repeat=2):
        v = [0] * 4; v[i], v[j] = a, b; d4.append(v)
run("kissing.py", [write("d4.txt", "\n".join(" ".join(map(str, v)) for v in d4)), "4"], 0, lambda o: o["count"] == 24)
e8 = []
for i, j in itertools.combinations(range(8), 2):
    for a, b in itertools.product((2, -2), repeat=2):
        v = [0] * 8; v[i], v[j] = a, b; e8.append(" ".join(map(str, v)))
for signs in itertools.product((1, -1), repeat=8):
    if signs.count(-1) % 2 == 0:
        e8.append(" ".join(f"{s}" for s in signs))
run("kissing.py", [write("e8.txt", "\n".join(e8)), "8"], 0, lambda o: o["count"] == 240)
run("kissing.py", [write("d4bad.txt", "\n".join(" ".join(map(str, v)) for v in d4) + "\n1 1 1 1"), "4"], 1)
run("kissing.py", [write("d4half.txt", "1/2 1/2 0 0\n1/2 -1/2 0 0\n0 0 1/2 1/2"), "4"], 0)
run("kissing.py", [write("dec.txt", "1.5 0\n-0.75 1.299"), "2"], 1)
run("kissing.py", [write("sqrt.txt", "sqrt(3) 0"), "2"], 2)

# Thomson: two antipodal points have energy 1/2; the tetrahedron 3.674234614...
run("thomson.py", [write("n2.txt", "0 0 1\n0 0 -5\n")], 0, lambda o: o["energy"].startswith("0.5000000000"))
run("thomson.py", [write("tet.txt", "1 1 1\n1 -1 -1\n-1 1 -1\n-1 -1 1\n")], 0, lambda o: o["energy"].startswith("3.67423461417476"))
run("thomson.py", [write("dup.txt", "0 0 1\n0 0 2\n")], 1)

# Matrix multiplication: Strassen's rank-7 algorithm for <2,2,2> is valid; dropping a term fails.
def E(r, c, val=1, rows=2, cols=2):
    m = [[0] * cols for _ in range(rows)]
    for (i, j), v in zip(r, c):
        m[i][j] = v
    return m
def M(*entries):
    m = [[0, 0], [0, 0]]
    for (i, j), v in entries:
        m[i][j] += v
    return m
A11, A12, A21, A22 = (0, 0), (0, 1), (1, 0), (1, 1)
st = [
    (M((A11, 1), (A22, 1)), M((A11, 1), (A22, 1)), M((A11, 1), (A22, 1))),
    (M((A21, 1), (A22, 1)), M((A11, 1)), M((A21, 1), (A22, -1))),
    (M((A11, 1)), M((A12, 1), (A22, -1)), M((A12, 1), (A22, 1))),
    (M((A22, 1)), M((A21, 1), (A11, -1)), M((A11, 1), (A21, 1))),
    (M((A11, 1), (A12, 1)), M((A22, 1)), M((A11, -1), (A12, 1))),
    (M((A21, 1), (A11, -1)), M((A11, 1), (A12, 1)), M((A22, 1))),
    (M((A12, 1), (A22, -1)), M((A21, 1), (A22, 1)), M((A11, 1))),
]
dec = {"m": 2, "n": 2, "p": 2, "ring": "Z", "terms": [{"a": a, "b": b, "c": c} for a, b, c in st]}
run("matmul.py", [write("strassen.json", json.dumps(dec))], 0, lambda o: o["rank"] == 7)
bad = dict(dec, terms=dec["terms"][:6])
run("matmul.py", [write("strassen6.json", json.dumps(bad))], 1)

# Max-cut: a triangle with unit weights has cut value 2.
g = write("tri.txt", "3 3\n1 2 1\n2 3 1\n1 3 1\n")
run("maxcut.py", [g, write("cut.txt", "011")], 0, lambda o: o["cut_value"] == 2)
run("maxcut.py", [g, write("cutbad.txt", "01")], 2)

# C7: {0,2,4} is independent in C7; its square has 9 elements; {0,1} is not independent.
run("c7_independent.py", [write("c7.json", json.dumps({"factors": [{"k": 1, "set": [[0], [2], [4]]}]}))], 0)
run("c7_independent.py", [write("c7sq.json", json.dumps({"factors": [{"k": 1, "set": [[0], [2], [4]]}] * 2}))], 0,
    lambda o: o["K"] == 2 and o["M"] == "9")
run("c7_independent.py", [write("c7bad.json", json.dumps({"factors": [{"k": 1, "set": [[0], [1]]}]}))], 1)
run("c7_independent.py", [write("c7k2bad.json", json.dumps({"factors": [{"k": 2, "set": [[0, 0], [1, 6]]}]}))], 1)

# Hostile inputs from the adversarial review: each must be rejected as malformed (exit 2), fast.
run("ramsey.py", [write("k3.txt", matrix(3, lambda i, j: True)), "-1", "-1"], 2)
run("ramsey.py", [write("k3b.txt", matrix(3, lambda i, j: True)), "1_0", "3"], 2)
run("snake.py", [write("q3b.txt", "000\n001\n"), "31"], 2)
run("kissing.py", [write("exp.txt", "1e99999999 0"), "2"], 2)
run("kissing.py", [write("uscore.txt", "1_0 0"), "2"], 2)
run("thomson.py", [write("texp.txt", "1e99999999 0 0\n0 0 1\n")], 2)
run("thomson.py", [write("tinf.txt", "Infinity 0 0\n0 0 1\n")], 2)
run("thomson.py", [write("tscale.txt", "1e5 0 0\n-1e-5 0 0\n")], 0, lambda o: o["energy"].startswith("0.5000000000"))
run("thomson.py", [write("tzero.txt", "0 0 0\n0 0 1\n")], 1)
run("c7_independent.py", [write("c7empty.json", json.dumps({"factors": []}))], 2)
run("c7_independent.py", [write("c7emptyset.json", json.dumps({"factors": [{"k": 1, "set": []}]}))], 2)
run("c7_independent.py", [write("c7float.json", '{"factors": [{"k": 1, "set": [[0.0], [2], [4]]}]}')], 2)
run("c7_independent.py", [write("c7bool.json", '{"factors": [{"k": 1, "set": [[true], [3]]}]}')], 2)
run("c7_independent.py", [write("c7kstr.json", '{"factors": [{"k": "1", "set": [[0]]}]}')], 2)
run("c7_independent.py", [write("c7big.json", json.dumps({"factors": [{"k": 20, "set": [[0] * 20]}]}))], 0)
g2 = write("dupedge.txt", "3 3\n1 2 1\n1 2 1\n2 3 1\n")
run("maxcut.py", [g2, write("cut2.txt", "011")], 2)
run("maxcut.py", [write("uscore2.txt", "3 2\n1 2 1\n2 3 1_0\n"), write("cut3.txt", "010")], 2)
run("maxcut.py", [g, write("cut4.txt", "011"), "2"], 0, lambda o: o["claimed_value"] == 2)
run("maxcut.py", [g, write("cut5.txt", "011"), "3"], 1)
run("matmul.py", [write("mmstr.json", json.dumps(dict(dec, terms=[{"a": [["1", 0], [0, 0]], "b": t["b"], "c": t["c"]}
                                                                    for t in dec["terms"]])))], 2)
run("matmul.py", [write("mmbool.json", json.dumps(dict(dec, m=True)))], 2)
run("matmul.py", [write("mmbig.json", json.dumps(dict(dec, m=17)))], 2)
half = [{"a": [[2 * x for x in r] for r in t["a"]], "b": t["b"], "c": [[f"{x}/2" for x in r] for r in t["c"]]}
        for t in dec["terms"]]
run("matmul.py", [write("mmhalf.json", json.dumps(dict(dec, ring="Q", terms=half)))], 0)
run("matmul.py", [write("mmf2.json", json.dumps(dict(dec, ring="F2")))], 0)
run("matmul.py", [write("mmhalfz.json", json.dumps(dict(dec, terms=half)))], 2)

# Second review: total work caps must stop big certificates fast, with exit 2.
import time
t0 = time.time()
big = [list(t) for t in itertools.islice(itertools.product((0, 2, 4), repeat=9), 10000)]
run("c7_independent.py", [write("c7slow.json", json.dumps({"factors": [{"k": 9, "set": big}] * 5}))], 2)
ones = {"a": [[1] * 16] * 16, "b": [[1] * 16] * 16, "c": [[1] * 16] * 16}
run("matmul.py", [write("mmdense.json", json.dumps({"m": 16, "n": 16, "p": 16, "ring": "Z", "terms": [ones, ones]}))], 2)
run("snake.py", [write("closed.txt", "00\n01\n11\n10\n"), "2"], 1)
if time.time() - t0 > 60:
    fails += 1
    print("FAIL caps took", round(time.time() - t0), "s")

print("failures:", fails)
sys.exit(1 if fails else 0)
