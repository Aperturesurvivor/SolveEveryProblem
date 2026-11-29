"""Shared helpers for the board's verifiers.

Every verifier reads one input file, prints one JSON report on stdout and exits 0 when the
input is a valid certificate, 1 when it is not, and 2 on a malformed input. The report holds
the input's SHA-256, so a verdict can be tied to the exact file that was checked. Verifiers
use only the Python standard library and exact arithmetic where the claim is exact.
"""
import hashlib, json, sys


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def report(verifier, path, valid, **fields):
    out = {"verifier": verifier, "input": str(path), "input_sha256": sha256(path), "valid": bool(valid)}
    out.update(fields)
    print(json.dumps(out, sort_keys=True))
    sys.exit(0 if valid else 1)


def malformed(verifier, msg):
    print(json.dumps({"verifier": verifier, "valid": False, "error": msg}, sort_keys=True))
    sys.exit(2)
