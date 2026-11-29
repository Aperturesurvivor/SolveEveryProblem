---
id: fc-arxiv-spectralsetsandweaktiling-exists-nowheredense-spectralset
title: "Spectral sets and weak tiling: NowhereDenseSpectralSet.exists_nowhereDense_spectralSet"
field: math
subfield: "harmonic analysis; functional analysis"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Arxiv/2209.04540/SpectralSetsAndWeakTiling.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2209.04540/SpectralSetsAndWeakTiling.lean#L48
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: NowhereDenseSpectralSet.exists_nowhereDense_spectralSet
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Spectral sets and weak tiling: NowhereDenseSpectralSet.exists_nowhereDense_spectralSet

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2209.04540/SpectralSetsAndWeakTiling.lean#L48), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

[KLM2023, Problem 7.1] asks whether a bounded, measurable, nowhere dense subset
$\Omega \subset \mathbb{R}^d$ of positive measure can be spectral. The answer is known to be
negative for $d = 1$, so the dimension is restricted to $d \ge 2$, where the problem is open.

## Formal statement (from the source)

The authoritative statement is the declaration `NowhereDenseSpectralSet.exists_nowhereDense_spectralSet` in the source file above, which may use definitions and notation from that file.

```lean
theorem exists_nowhereDense_spectralSet :
    ∃ d : ℕ, 2 ≤ d ∧
      ∃ Ω : Set (Fin d → ℝ), Bornology.IsBounded Ω ∧ MeasurableSet Ω ∧
        IsNowhereDense Ω ∧ 0 < volume Ω ∧ isSpectral Ω
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
