---
id: efx-four-additive-ten-goods
title: "EFX for four additive agents with ten goods"
field: game-theory
subfield: "algorithmic-game-theory/fair-division"
kind: proof
checker: "proof-producing SMT: cvc5 with Alethe proofs checked by the Carcara checker (or Lean 4 + Mathlib), plus a pinned case-enumeration script; for a counterexample, a pinned exact-rational program checking all 4^10 allocations"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Alkassar, Fouz, Mehlhorn, 'Complete EFX Allocations Exist for Four Additive Agents and Up to Nine Goods', arXiv 2608.08590 (Jul 2026)"
source_url: https://arxiv.org/pdf/2608.08590
source_urls: "https://arxiv.org/pdf/2608.08590"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# EFX for four additive agents with ten goods

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Prove that every instance with four additive agents and ten indivisible goods has a complete EFX allocation, or give an instance with none.

## Why it is open

Alkassar, Fouz, Mehlhorn (Jul 2026, AI-assisted preprint) prove complete EFX0 for 4 additive agents and m <= 9 using about 36,000 Z3 unsat certificates, and state existence for n >= 4 additive agents is open in general; earlier: m <= n+3 (Mahara 2023), EFX with one good unallocated (Berger et al. 2022). For general monotone/submodular valuations counterexamples now exist (Akrami et al. Apr 2026; Mackenzie and Suzuki May 2026), so the additive case is the live one.

Source: Alkassar, Fouz, Mehlhorn, 'Complete EFX Allocations Exist for Four Additive Agents and Up to Nine Goods', arXiv 2608.08590 (Jul 2026) (https://arxiv.org/pdf/2608.08590)

## Checker

Kind: `proof`. proof-producing SMT: cvc5 with Alethe proofs checked by the Carcara checker (or Lean 4 + Mathlib), plus a pinned case-enumeration script; for a counterexample, a pinned exact-rational program checking all 4^10 allocations

## Success test

Hand in either (a) a case split covering the valuation space for n = 4, m = 10 with one machine-checked proof per region and a pinned coverage checker, or (b) one instance with rational valuations; (b) passes if a pinned exact program finds no EFX allocation among all 4^10; (a) passes if every certificate is checked by an independent proof checker and the coverage check succeeds.

## Why no lab is needed

Finite case analysis and SAT/SMT search; the m = 9 result shows the method scales with compute.

## Notes

The m = 9 paper's certificates are unsat results, not proof objects; re-checking them with proof-producing solvers is a valuable first tier.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
