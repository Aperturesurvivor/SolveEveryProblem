---
id: fc-paper-pudlakfinitedomainconjectures-sat-no-p-optimal-proof-system
title: "Pudlák's conjectures on incompleteness in the finite domain: PudlakFiniteDomain.sat_no_p_optimal_proof_system"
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
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PudlakFiniteDomainConjectures.lean#L137
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: PudlakFiniteDomain.sat_no_p_optimal_proof_system
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Pudlák's conjectures on incompleteness in the finite domain: PudlakFiniteDomain.sat_no_p_optimal_proof_system

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PudlakFiniteDomainConjectures.lean#L137), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**SAT has no p-optimal proof system** (Pudlák's conjecture `SAT` [Pu17]).

No proof system for `SAT` p-simulates every other proof system for `SAT`. Since the existence of
a p-optimal proof system depends only on the polynomial-time many-one degree of the language
[KMT03], the conjecture is stated here for an arbitrary NP-complete language. Equivalently
[Pu17], for every consistent polynomial-time axiomatized theory `T ⊇ S¹₂` there is a proof
system for `SAT` whose soundness `T` cannot prove.

## Formal statement (from the source)

The authoritative statement is the declaration `PudlakFiniteDomain.sat_no_p_optimal_proof_system` in the source file above, which may use definitions and notation from that file.

```lean
theorem sat_no_p_optimal_proof_system (L : DecisionProblem) (hL : IsCompleteFor NP L) :
    ¬∃ P : List Bool → List Bool, IsPOptimalProofSystem L P
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
