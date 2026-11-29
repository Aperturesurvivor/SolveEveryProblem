# Vetting batch 1

Fifteen problems, picked across kinds and sources, were vetted against their checklists by three reviewers, each on a different model and none the author. Handles: `vet-1`, `vet-2`, `vet-3`. The models are recorded with the board's attestations once that format is fixed.

Web search was unavailable during this batch, so the reviewers read the cited trackers and sources directly. Where that could not confirm a problem is still open, item 1 was marked FAIL as "unconfirmed". These are missing checks, not findings that a problem is solved.

## Result

No problem is promoted yet.

| Problem | vet-1 | vet-2 | vet-3 | Main reason |
|---|---|---|---|---|
| fc-oeis-195441-conjecture | PASS | PASS | PASS (item 1 provisional) | All three want a dated literature search before promotion. |
| fc-wikipedia-goodmanconjecture-goodman-conjecture | FAIL | PASS | FAIL | Open status unconfirmed; "normalised" undefined in the description. |
| fc-erdosproblems-erdos-195 | FAIL | FAIL | FAIL | `answer := sorry` made the test trivial or unpassable. Fixed in the importer (closed-form answer rule). Needs re-vetting. |
| the 12 non-Lean problems | FAIL | FAIL | FAIL | See below. |

## What the 12 non-Lean problems need

These problems were: ramsey-small-lower-bounds, shannon-capacity-c7, kissing-number-lower-bounds, snake-in-box-9, mm-small-format-records, miplib-open-instances, sprouts-63-spots, subset-takeaway-seven, thomson-problem-records, gset-torus-maxcut-certificates, proteingym-dms-substitutions-zeroshot and curate-kcnq2-kcnq3-functional-table.

- A pinned verifier: a committed script or a named tool at a commit, the input format, a run command from a clean checkout, and hashes of the frozen inputs. "Pinned verifier script" in a file is not enough.
- A frozen record table with dates and sources, so that "beat the record" has one meaning (for example, two sources disagree on R(4,16) and R(4,20)).
- A line saying why no formal checker applies, where Lean is not used.
- No code in submissions; the submission is data the verifier checks.
- Specific findings: shannon-capacity-c7's record set is too large to list, so it needs a compact certificate format; snake-in-box dims 11-13 bars are already beaten; gset-torus-maxcut G50 may already be certified optimal; sprouts-63 needs cluster-scale compute to check; proteingym's public labels make "zero-shot" unenforceable.
