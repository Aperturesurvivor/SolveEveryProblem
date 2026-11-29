---
id: fc-wikipedia-montgomerypaircorrelationconjecture-montgomery-pair-correlation-conjecture-variants-general-interval
title: "Montgomery's GUE pair correlation conjecture for zeta zeros: montgomery_pair_correlation_conjecture.variants.general_interval"
field: math
subfield: "number theory; complex analysis"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MontgomeryPairCorrelationConjecture.lean#L127
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: montgomery_pair_correlation_conjecture.variants.general_interval
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Montgomery's GUE pair correlation conjecture for zeta zeros: montgomery_pair_correlation_conjecture.variants.general_interval

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/MontgomeryPairCorrelationConjecture.lean#L127), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

General-interval form of Montgomery's Pair Correlation Conjecture: given `RiemannHypothesis`,
for any fixed $\alpha \le \beta$, the normalized pair count converges to
$\int_\alpha^\beta \left(1 - \operatorname{sinc}(\pi u)^2\right) du + \mathbf{1}_{0 \in [\alpha,
\beta]}$ as $T \to \infty$.

## Formal statement (from the source)

The authoritative statement is the declaration `montgomery_pair_correlation_conjecture.variants.general_interval` in the source file above, which may use definitions and notation from that file.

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
- [ ] No lab needed (always true for this kind).
