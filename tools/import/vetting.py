"""Vetting state that must survive a re-import: sources/vetting/status.tsv (id, status, review)."""
import csv, pathlib, sys

STATUSES = {"unvetted", "open"}


def load(root):
    p = pathlib.Path(root) / "sources" / "vetting" / "status.tsv"
    if not p.exists():
        return {}
    out = {}
    with p.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["status"] not in STATUSES:
                sys.exit(f"status.tsv: {r['id']}: status must be one of {sorted(STATUSES)}")
            out[r["id"]] = (r["status"], r["review"].strip().strip('"'))
    return out


def apply(body, pid, table):
    """Replace the status and review lines of a generated problem file."""
    if pid not in table:
        return body
    status, review = table[pid]
    review = '"' + review.replace("\\", "\\\\").replace('"', '\\"') + '"'
    body = body.replace("\nstatus: unvetted\n", f"\nstatus: {status}\n", 1)
    return body.replace("\nreview: pending\n", f"\nreview: {review}\n", 1)
