---
id: snake-in-box-9
title: "Longest snake in the 9-dimensional hypercube"
field: cs
subfield: "combinatorial search / hypercubes"
kind: construction
checker: "Pinned verifier script (induced-path check), as released by the paper"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Orland et al., New Snake-in-the-Box Records via Snakepit Surgery and Learned Construction (arXiv 2607.15270)"
source_url: https://arxiv.org/pdf/2607.15270
source_urls: "https://arxiv.org/pdf/2607.15270"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Longest snake in the 9-dimensional hypercube

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a longer induced path (snake) in the 9-cube than the current record of 191 edges.

## Why it is open

v3 dated 30 Sep 2026 reports 191 in dimension 9 (previous 190, Wynn 2012) and records in dims 10-13 (379, 746, 1476, 2924). Optimum known only through dimension 8.

Source: Orland et al., New Snake-in-the-Box Records via Snakepit Surgery and Learned Construction (arXiv 2607.15270) (https://arxiv.org/pdf/2607.15270)

## Checker

Kind: `construction`. Pinned verifier script (induced-path check), as released by the paper

## Success test

A vertex sequence in Q9 of length 192+ edges that is an induced path, checked by the pinned verifier; same for dims 10-13 against the paper's table.

## Why no lab is needed

Search only.

## Notes

Active 2026 area; check for newer records first.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
