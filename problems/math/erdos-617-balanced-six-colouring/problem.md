---
id: erdos-617-balanced-six-colouring
title: "Erdős-Gyárfás balanced colourings, next case r = 6"
field: math
subfield: "Ramsey theory"
kind: proof
checker: "pinned SAT/UNSAT proof checker (DRAT, drat-trim) plus Lean 4 + Mathlib for the reduction, as in Xia-Szeider; an explicit colouring is checked by a pinned script"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Erdős Problems #617 (Erdős-Gyárfás 1999); Xia-Szeider, arXiv:2610.24484 (2026, settles r=5)"
source_url: https://www.erdosproblems.com/617
source_urls: "https://www.erdosproblems.com/617 ; https://arxiv.org/pdf/2610.24484"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős-Gyárfás balanced colourings, next case r = 6

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Is there a 6-colouring of the edges of K_37 in which every K_7 sees all six colours (conjectured: no), and does K_36 admit such a colouring?

## Why it is open

r=3,4 proved 1999; r=5 settled in 2026 by Xia-Szeider (SAT modulo symmetries + Lean reduction + DRAT), who state it is open whether even K_36 has a balanced 6-colouring. The erdosproblems page (last edited 1 Apr 2026) predates the r=5 result.

Source: Erdős Problems #617 (Erdős-Gyárfás 1999); Xia-Szeider, arXiv:2610.24484 (2026, settles r=5) (https://www.erdosproblems.com/617 ; https://arxiv.org/pdf/2610.24484)

## Checker

Kind: `proof`. pinned SAT/UNSAT proof checker (DRAT, drat-trim) plus Lean 4 + Mathlib for the reduction, as in Xia-Szeider; an explicit colouring is checked by a pinned script

## Success test

Either an explicit balanced 6-colouring of K_36 (or K_37, disproving the conjecture) verified by enumerating all K_7, or a DRAT-certified proof that K_37 has none with a reduction checked in Lean.

## Why no lab is needed

Pure finite combinatorics; the r=5 case shows the SAT-plus-Lean pipeline works on compute alone.

## Notes

General conjecture (all r >= 3) remains open. 6 is not a prime power, so no affine-plane colouring of K_36 exists; deciding K_36 is the natural first milestone.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
