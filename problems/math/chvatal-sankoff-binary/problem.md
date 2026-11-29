---
id: chvatal-sankoff-binary
title: "Chvátal-Sankoff constant (binary alphabet)"
field: math
subfield: "combinatorics on words / probability"
kind: proof
checker: "pinned verifier for the finite dynamic-programming / Markov-chain bound computation in exact or interval arithmetic"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Optimization Constants in Mathematics #31a; L. Jack Oct 2026 (upper, unverified)"
source_url: https://teorth.github.io/optimizationproblems
source_urls: "https://teorth.github.io/optimizationproblems"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Chvátal-Sankoff constant (binary alphabet)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Narrow 0.792665992 <= gamma_2 <= 0.824120 for the expected LCS fraction of two random binary strings.

## Why it is open

Constants table lists 0.792665992 (0.79970* unverified, Mar 2026) to 0.824120 (Oct 2026).

Source: Optimization Constants in Mathematics #31a; L. Jack Oct 2026 (upper, unverified) (https://teorth.github.io/optimizationproblems)

## Checker

Kind: `proof`. pinned verifier for the finite dynamic-programming / Markov-chain bound computation in exact or interval arithmetic

## Success test

A rigorous bound beyond the current interval whose finite computation is published and reproduced by an independent checker.

## Why no lab is needed

Bounds come from large finite DP computations.

## Notes

Independent replay of the starred 0.79970 claim is a curation tier.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
