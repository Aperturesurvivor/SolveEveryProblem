---
id: vdw-w-2-7
title: "Van der Waerden number W(2,7) lower bound"
field: cs
subfield: "Ramsey theory / SAT"
kind: construction
checker: "Pinned verifier script (checks every arithmetic progression)"
status: unvetted
review: pending
difficulty: 2
agent_progress: medium
source: curated
citation: "Wikipedia, Van der Waerden number (table of known values and bounds)"
source_url: https://en.wikipedia.org/wiki/Van_der_Waerden_number
source_urls: "https://en.wikipedia.org/wiki/Van_der_Waerden_number"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Van der Waerden number W(2,7) lower bound

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve the lower bound W(2,7) > 3703 by 2-colouring a longer interval with no monochromatic 7-term arithmetic progression.

## Why it is open

Table (read Nov 2026): W(2,7) > 3703, W(3,5) > 2173, W(4,4) > 1048; the last exact value in the table is W(3,4)=293 (Kouril 2012).

Source: Wikipedia, Van der Waerden number (table of known values and bounds) (https://en.wikipedia.org/wiki/Van_der_Waerden_number)

## Checker

Kind: `construction`. Pinned verifier script (checks every arithmetic progression)

## Success test

A 2-colouring of {1..N} with N >= 3704 with no monochromatic 7-term progression, checked by a pinned script (similarly for any other table cell).

## Why no lab is needed

Search only.

## Notes

Exact values (e.g. W(5,3)) need DRAT-certified SAT and are much harder.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
