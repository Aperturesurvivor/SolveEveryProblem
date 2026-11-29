"""Shared helpers for the board's verifiers.

Every verifier reads its input files, prints one JSON report on stdout and exits 0 when the
input is a valid certificate, 1 when it is not, and 2 when the input is malformed, too large,
or the verifier fails for any other reason (so a crash is never read as a rejection). The report
holds each input's SHA-256, computed from the same bytes that were parsed. Verifiers use only
the Python standard library and exact arithmetic where the claim is exact. Numbers are parsed
strictly: plain decimal digits only, bounded in length, so hostile literals cannot hang a run.
"""
import hashlib, json, re, sys
from fractions import Fraction

_HASHES = {}
INT_RE = re.compile(r"-?\d{1,40}")
RAT_RE = re.compile(r"-?\d{1,40}(?:\.\d{1,40})?(?:/\d{1,40})?")
MAX_BYTES = 200 * 1024 * 1024


class Malformed(Exception):
    pass


def load_bytes(path):
    with open(path, "rb") as fh:
        data = fh.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise Malformed(f"{path} is larger than {MAX_BYTES} bytes")
    _HASHES[str(path)] = hashlib.sha256(data).hexdigest()
    return data


def load_text(path):
    try:
        return load_bytes(path).decode("ascii")
    except UnicodeDecodeError:
        raise Malformed(f"{path} is not plain ASCII text")


def load_json(path):
    try:
        return json.loads(load_bytes(path).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        raise Malformed(f"{path} is not valid JSON: {e}")


def sha256(path):
    return _HASHES[str(path)]


def parse_int(s, what="number"):
    if not isinstance(s, str) or not INT_RE.fullmatch(s):
        raise Malformed(f"{what} {s!r} is not a plain integer")
    return int(s)


def parse_rat(s, what="number"):
    if not isinstance(s, str) or not RAT_RE.fullmatch(s):
        raise Malformed(f"{what} {s!r} is not a plain integer, decimal or fraction a/b")
    try:
        return Fraction(s)
    except ZeroDivisionError:
        raise Malformed(f"{what} {s!r} divides by zero")


def json_int(v, what="entry"):
    if type(v) is not int or abs(v) >= 10 ** 40:
        raise Malformed(f"{what} {v!r} must be a JSON integer")
    return v


def json_list(v, what="value"):
    if type(v) is not list:
        raise Malformed(f"{what} must be a JSON list")
    return v


def arg_int(s, what, lo=None, hi=None):
    v = parse_int(s, what)
    if (lo is not None and v < lo) or (hi is not None and v > hi):
        raise Malformed(f"{what} must be between {lo} and {hi}")
    return v


class _Done(Exception):
    pass


def report(verifier, path, valid, **fields):
    out = {"verifier": verifier, "input": str(path), "input_sha256": sha256(path), "valid": bool(valid)}
    out.update(fields)
    print(json.dumps(out, sort_keys=True))
    raise _Done(0 if valid else 1)


def malformed(verifier, msg):
    print(json.dumps({"verifier": verifier, "valid": False, "error": msg}, sort_keys=True))
    raise _Done(2)


def run(verifier, main):
    """Run main(); every failure that is not a verdict exits 2."""
    try:
        main()
        code = 2
        print(json.dumps({"verifier": verifier, "valid": False, "error": "no verdict"}))
    except _Done as d:
        code = d.args[0]
    except Malformed as e:
        print(json.dumps({"verifier": verifier, "valid": False, "error": str(e)}, sort_keys=True))
        code = 2
    except (OSError, MemoryError, RecursionError, ValueError, KeyError, TypeError, ArithmeticError) as e:
        print(json.dumps({"verifier": verifier, "valid": False, "error": f"{type(e).__name__}: {e}"}, sort_keys=True))
        code = 2
    sys.exit(code)
