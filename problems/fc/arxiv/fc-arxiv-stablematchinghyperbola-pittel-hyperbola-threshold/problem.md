---
id: fc-arxiv-stablematchinghyperbola-pittel-hyperbola-threshold
title: "Pittel's stable-matching hyperbola threshold conjecture: Arxiv.«2406.10319».pittel_hyperbola_threshold"
field: math
subfield: "combinatorics; probability"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Arxiv/2406.10319/StableMatchingHyperbola.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2406.10319/StableMatchingHyperbola.lean#L63
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Arxiv.«2406.10319».pittel_hyperbola_threshold
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Pittel's stable-matching hyperbola threshold conjecture: Arxiv.«2406.10319».pittel_hyperbola_threshold

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2406.10319/StableMatchingHyperbola.lean#L63), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Pittel conjectures a threshold $p_*(n)$ for the rank pairs across stable matchings to trace
out a hyperbola. For all sufficiently large $n$, it lies between $\frac{9}{4}(\log n)^2/n$ and $1$.

The fixed reciprocal arc $(t,t^{-1})$ for $t \in [2/3,3/2]$ specifies the curve to cover in this
formulation. For each fixed $0<\delta<1$, compare probabilities at distance at least
$\delta\min(p_*(n),1-p_*(n))$ from the threshold. The relative margin keeps both comparison
ranges nonempty. On the upper range, the event holds with high probability uniformly at every
positive tolerance. On the lower range, it fails with high probability uniformly at one positive
tolerance for each $\delta$.

## Formal statement (from the source)

The authoritative statement is the declaration `Arxiv.«2406.10319».pittel_hyperbola_threshold` in the source file above, which may use definitions and notation from that file.

```lean
theorem pittel_hyperbola_threshold :
    ∃ pStar : ℕ → Set.Ioo (0 : ℝ) 1,
      let d (n : ℕ) := min (pStar n : ℝ) (1 - (pStar n : ℝ))
      (∀ᶠ (n : ℕ) in atTop, (9 / 4 : ℝ) * (Real.log n) ^ 2 / n < (pStar n : ℝ)) ∧
      ∀ δ ∈ Set.Ioo (0 : ℝ) 1,
        (∀ ε > 0, Tendsto (fun n ↦
          ⨆ p : {p : unitInterval // (pStar n : ℝ) + δ * d n ≤ (p : ℝ)},
            marketLaw n p.1 (hyperbolaEvent n p.1 ε)ᶜ) atTop (𝓝 0)) ∧
        ∃ ε > 0, Tendsto (fun n ↦
          ⨆ p : {p : unitInterval // (p : ℝ) ≤ (pStar n : ℝ) - δ * d n},
            marketLaw n p.1 (hyperbolaEvent n p.1 ε)) atTop (𝓝 0)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
