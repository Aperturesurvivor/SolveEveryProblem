---
id: superpermutation-7
title: "Minimal superpermutation length for n=7"
field: cs
subfield: "combinatorics on words"
kind: construction
checker: "Pinned verifier script (checks every permutation of 7 symbols appears as a substring)"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Wikipedia, Superpermutation"
source_url: https://en.wikipedia.org/wiki/Superpermutation
source_urls: "https://en.wikipedia.org/wiki/Superpermutation"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Minimal superpermutation length for n=7

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Narrow the gap between the shortest known superpermutation on 7 symbols (5905) and the lower bound (5884).

## Why it is open

Wikipedia (read Nov 2026): upper bound 5905 by Andrei Teodorescu on 17 Aug 2026 (from 5906, Egan 2019); lower bound 5884 (2018). n=6 is also unresolved there (867 to 872), with an unrefereed certificate claim on the superpermutators forum.

Source: Wikipedia, Superpermutation (https://en.wikipedia.org/wiki/Superpermutation)

## Checker

Kind: `construction`. Pinned verifier script (checks every permutation of 7 symbols appears as a substring)

## Success test

A string over 7 symbols of length 5904 or less containing all 5040 permutations, checked by a pinned script; or a machine-checked lower-bound improvement.

## Why no lab is needed

Search only.

## Notes

Lower-bound side is harder and needs a certified search.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
