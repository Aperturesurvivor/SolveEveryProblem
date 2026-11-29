---
id: erdos-242-erdos-straus
title: "Erdős-Straus conjecture 4/n = 1/x+1/y+1/z"
field: math
subfield: "number theory (unit fractions)"
kind: proof
checker: "Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/242.lean theorem erdos_242; a counterexample is checked by a pinned exhaustive solver"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Erdős Problems #242; Mihăilescu-Dubois 2025 (verified n <= 10^18); Elsholtz-Tao 2013"
source_url: https://www.erdosproblems.com/242
source_urls: "https://www.erdosproblems.com/242"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős-Straus conjecture 4/n = 1/x+1/y+1/z

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

For every integer n > 2, are there positive integers x < y < z with 4/n = 1/x + 1/y + 1/z?

## Why it is open

Open per page last edited 28 Jan 2026; verification to 10^18 (2025) is the latest computational step. No proof found.

Source: Erdős Problems #242; Mihăilescu-Dubois 2025 (verified n <= 10^18); Elsholtz-Tao 2013 (https://www.erdosproblems.com/242)

## Checker

Kind: `proof`. Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/242.lean theorem erdos_242; a counterexample is checked by a pinned exhaustive solver

## Success test

A Lean proof of erdos_242 that compiles with no sorry, or a prime n with a certified exhaustive proof that no x,y,z exist.

## Why no lab is needed

Pure number theory and computation.

## Notes

Famous (1948). Extending verification past 10^18 is not by itself counted as progress; covering new residue classes mod 840 or 120120 by explicit polynomial identities, each Lean-checked, is a checkable partial tier.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
