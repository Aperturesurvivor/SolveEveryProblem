---
id: fc-wikipedia-montgomerypaircorrelationconjecture-montgomery-pair-correlation-conjecture-variants-general-interval
title: "Montgomery's GUE pair correlation conjecture for zeta zeros: MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.variants.general_interval"
field: math
subfield: "number theory; complex analysis"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Wikipedia/MontgomeryPairCorrelationConjecture.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MontgomeryPairCorrelationConjecture.lean#L128
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.variants.general_interval
license: "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (may quote Wikipedia, CC BY-SA 4.0)"
---

# Montgomery's GUE pair correlation conjecture for zeta zeros: MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.variants.general_interval

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MontgomeryPairCorrelationConjecture.lean#L128), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Not copied: the description in the source may quote Wikipedia, whose text is CC BY-SA 4.0 (share-alike). Read it in the source file linked above, which also names the Wikipedia article.

## Formal statement (from the source)

The authoritative statement is the declaration `MontgomeryPairCorrelationConjecture.montgomery_pair_correlation_conjecture.variants.general_interval` in the source file above, which may use definitions and notation from that file.

```lean
theorem montgomery_pair_correlation_conjecture.variants.general_interval (hRH : RiemannHypothesis) (α β : ℝ) (hαβ : α ≤ β) :
    Filter.Tendsto
      (fun T : ℝ => (zetaPairCorrelationCount T α β : ℝ) / ((T / (2 * Real.pi)) * Real.log T))
      Filter.atTop
      (nhds ((∫ u in α..β, guePairKernel u) + if (0 : ℝ) ∈ Set.Icc α β then 1 else 0))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
