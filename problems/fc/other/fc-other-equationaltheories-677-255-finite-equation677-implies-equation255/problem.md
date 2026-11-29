---
id: fc-other-equationaltheories-677-255-finite-equation677-implies-equation255
title: "Equational Theories: EquationalTheories_677_255.Finite.Equation677_implies_Equation255"
field: math
subfield: "general algebra"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Other/EquationalTheories_677_255.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/EquationalTheories_677_255.lean#L67
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: EquationalTheories_677_255.Finite.Equation677_implies_Equation255
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Equational Theories: EquationalTheories_677_255.Finite.Equation677_implies_Equation255

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/EquationalTheories_677_255.lean#L67), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Equational Theories, Problem 8.1.** Does Equation 677 imply Equation 255 in every finite
magma? The project tentatively conjectures that the answer is no; a false answer is equivalent to
the existence of a finite countermodel satisfying Equation 677 but not Equation 255.


Discussion thread:
https://leanprover.zulipchat.com/#narrow/channel/458659-Equational/topic/FINITE.3A.20677.20-.3E.20255

## Formal statement (from the source)

The authoritative statement is the declaration `EquationalTheories_677_255.Finite.Equation677_implies_Equation255` in the source file above, which may use definitions and notation from that file.

```lean
theorem Finite.Equation677_implies_Equation255 :
    ∀ (G : Type) (_ : Magma G), Finite G → Equation677 G → Equation255 G
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
