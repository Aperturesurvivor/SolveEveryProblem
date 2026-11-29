---
id: erdos-7-odd-covering-system
title: "Erdős-Selfridge odd covering system"
field: math
subfield: "number theory (covering systems)"
kind: construction
checker: "pinned verifier script (CRT coverage check mod lcm) or Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/7.lean theorem erdos_7"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Erdős Problems #7; Hough-Nielsen 2019; Balister et al. 2022 (lcm must be divisible by 9 or 15)"
source_url: https://www.erdosproblems.com/7
source_urls: "https://www.erdosproblems.com/7"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős-Selfridge odd covering system

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Is there a covering system of the integers with distinct moduli all of which are odd and greater than 1?

## Why it is open

Open per page last edited 22 Jan 2026, no claimed solutions; status DB 'verifiable' (an explicit example would settle it). Searched erdosproblems.com and the status DB.

Source: Erdős Problems #7; Hough-Nielsen 2019; Balister et al. 2022 (lcm must be divisible by 9 or 15) (https://www.erdosproblems.com/7)

## Checker

Kind: `construction`. pinned verifier script (CRT coverage check mod lcm) or Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/7.lean theorem erdos_7

## Success test

An explicit finite list of residue classes a_i mod n_i, distinct odd n_i > 1, whose union covers Z/lcm(n_i), confirmed by an exact coverage checker; or a Lean proof that none exists.

## Why no lab is needed

Covering checks are finite modular arithmetic; search and SAT methods (as used for min-modulus records) need only compute.

## Notes

Decades-open (Erdős-Selfridge); Selfridge prize up to $2000 for an explicit example. Partial tier: rule out new lcm families by certified search.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
