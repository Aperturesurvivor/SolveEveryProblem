---
id: erdos-64-power-of-two-cycles
title: "Erdős #64: cycles of length 2^k in min-degree-3 graphs ($1000)"
field: math
subfield: "graph theory"
kind: construction
checker: "pinned verifier script (cycle-length enumeration) for a counterexample; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/64.lean theorem erdos_64 for a proof"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Erdős Problems #64 (Erdős-Gyárfás); Liu-Montgomery 2020 (true for large minimum degree)"
source_url: https://www.erdosproblems.com/64
source_urls: "https://www.erdosproblems.com/64"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős #64: cycles of length 2^k in min-degree-3 graphs ($1000)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Does every finite graph with minimum degree at least 3 contain a cycle whose length is a power of 2 (at least 4)?

## Why it is open

Open and falsifiable per page last edited 10 Apr 2026; no accepted solution in comments (5 proof claims logged in the status DB, none accepted). Searched erdosproblems.com and the teorth status DB.

Source: Erdős Problems #64 (Erdős-Gyárfás); Liu-Montgomery 2020 (true for large minimum degree) (https://www.erdosproblems.com/64)

## Checker

Kind: `construction`. pinned verifier script (cycle-length enumeration) for a counterexample; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/64.lean theorem erdos_64 for a proof

## Success test

A finite graph (edge list) with min degree >= 3 and a machine-checked certificate (exhaustive cycle enumeration or SAT/UNSAT proof) that it has no cycle of length 4, 8, 16, ...; or a Lean proof of erdos_64.

## Why no lab is needed

Counterexample search over cubic and near-cubic graphs is pure computation; proof attempts are formal.

## Notes

Erdős-Gyárfás expected a counterexample. Partial tier: verify all cubic graphs up to a new vertex count with published code; new graph families covered.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
