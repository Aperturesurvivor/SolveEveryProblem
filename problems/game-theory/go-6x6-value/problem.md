---
id: go-6x6-value
title: "Value of 6x6 Go under area scoring"
field: game-theory
subfield: "combinatorial-games/finite-game-solving"
kind: construction
checker: "pinned proof-tree verifier for Go under PSK: an independent rules engine that replays a stored proof tree (lower bound by a Black strategy, upper bound by a White strategy) including superko history"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Kharma and Schintke, 'Solving Go under Positional Superko: Sound Proof Transfer and New Board Values', arXiv 2610.29414 (Oct 2026)"
source_url: https://arxiv.org/pdf/2610.29414
source_urls: "https://arxiv.org/pdf/2610.29414"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Value of 6x6 Go under area scoring

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine the exact area-scoring value (optimal komi) of 6x6 Go under positional superko, with an externally checkable proof.

## Why it is open

Kharma and Schintke (arXiv, references accessed 20 Oct 2026) give new PSK values up to 30 points (5x6 = 4, 3x10 = 8, 4x7 = 12) and call 6x6 'beyond reach', estimating about 10^14 expansions or about 50 days on one machine; they also state their proofs are not externally checkable certificates. Searched '7x7 Go solved', '6x6 Go solved': only unverified human claims (Li Zhe, 2015) found.

Source: Kharma and Schintke, 'Solving Go under Positional Superko: Sound Proof Transfer and New Board Values', arXiv 2610.29414 (Oct 2026) (https://arxiv.org/pdf/2610.29414)

## Checker

Kind: `construction`. pinned proof-tree verifier for Go under PSK: an independent rules engine that replays a stored proof tree (lower bound by a Black strategy, upper bound by a White strategy) including superko history

## Success test

Hand in the claimed value v with two proof trees (Black guarantees at least v, White holds Black to at most v) and a pinned verifier; passes if the verifier accepts both trees under the stated ruleset.

## Why no lab is needed

Go on a 36-point board is finite; the authors' own estimate puts it within reach of a cluster for weeks, and the gap is compute plus certificate engineering.

## Notes

Partial tiers: externally checkable certificates for the already-claimed 5x6 and 4x7 values; then 6x6. 64-bit position keys are a known limit above 30 points (per the paper).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
