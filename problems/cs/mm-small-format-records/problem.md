---
id: mm-small-format-records
title: "Beat a record in the fast matrix multiplication catalogue"
field: cs
subfield: "algebraic complexity / matrix multiplication"
kind: construction
checker: "Pinned verifier: exact arithmetic check of the decomposition (over Z, Q or F2 as stated)"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "A. Sedoglavic, Yet another catalogue of fast matrix multiplication algorithms"
source_url: https://fmm.univ-lille.fr/
source_urls: "https://fmm.univ-lille.fr/"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Beat a record in the fast matrix multiplication catalogue

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a lower-rank decomposition than the catalogued record for any small format <m,n,p> of matrix multiplication.

## Why it is open

Catalogue (read Nov 2026) is being updated with AlphaEvolve-era records (e.g. <2,4,5> rank 32, Novikov et al. 2025); flip-graph papers in 2025-2026 kept setting records for many formats, so many entries are not known to be optimal.

Source: A. Sedoglavic, Yet another catalogue of fast matrix multiplication algorithms (https://fmm.univ-lille.fr/)

## Checker

Kind: `construction`. Pinned verifier: exact arithmetic check of the decomposition (over Z, Q or F2 as stated)

## Success test

A decomposition of format <m,n,p> with rank below the catalogue's current entry for the same coefficient ring, verified exactly by a pinned script.

## Why no lab is needed

Search only.

## Notes

State the ring; Z2-only schemes are a separate tier.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
