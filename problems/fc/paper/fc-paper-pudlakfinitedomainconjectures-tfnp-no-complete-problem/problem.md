---
id: fc-paper-pudlakfinitedomainconjectures-tfnp-no-complete-problem
title: "Pudlák's conjectures on incompleteness in the finite domain: PudlakFiniteDomain.tfnp_no_complete_problem"
field: math
subfield: "logic; computer science"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/PudlakFiniteDomainConjectures.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PudlakFiniteDomainConjectures.lean#L151
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: PudlakFiniteDomain.tfnp_no_complete_problem
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Pudlák's conjectures on incompleteness in the finite domain: PudlakFiniteDomain.tfnp_no_complete_problem

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PudlakFiniteDomainConjectures.lean#L151), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**TFNP has no complete problem** (Megiddo–Papadimitriou [MP91]; Pudlák's conjecture `TFNP`
[Pu17]).

No total NP search problem is complete under polynomial-time many-one reductions of search
problems. Equivalently [Pu17], for every consistent polynomial-time axiomatized theory
`T ⊇ S¹₂` some total NP search problem is not polynomially reducible to any total NP
search problem provably total in `T`.

## Formal statement (from the source)

The authoritative statement is the declaration `PudlakFiniteDomain.tfnp_no_complete_problem` in the source file above, which may use definitions and notation from that file.

```lean
theorem tfnp_no_complete_problem : ¬∃ T : TFNPProblem, T.IsComplete
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
