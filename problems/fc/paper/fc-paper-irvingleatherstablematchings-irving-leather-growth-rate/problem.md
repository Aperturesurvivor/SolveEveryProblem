---
id: fc-paper-irvingleatherstablematchings-irving-leather-growth-rate
title: "The Irving–Leather conjecture on stable matchings: IrvingLeather.irving_leather_growth_rate"
field: math
subfield: "combinatorics"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/IrvingLeatherStableMatchings.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/IrvingLeatherStableMatchings.lean#L66
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: IrvingLeather.irving_leather_growth_rate
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# The Irving–Leather conjecture on stable matchings: IrvingLeather.irving_leather_growth_rate

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/IrvingLeatherStableMatchings.lean#L66), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

A proposed weaker variant states that $M(n)^{1/n}$ and $a_k^{1/2^k}$ converge to the same real
number. Thomas's recurrence analysis gives approximately $2.280142$ for the second limit.
The first sequence is indexed by $n+1$ to start at positive sizes.

## Formal statement (from the source)

The authoritative statement is the declaration `IrvingLeather.irving_leather_growth_rate` in the source file above, which may use definitions and notation from that file.

```lean
theorem irving_leather_growth_rate :
    ∃ c : ℝ,
      Tendsto (fun n : ℕ ↦ Real.rpow (maxStableMatchings (n + 1) : ℝ)
        (1 / ((n : ℝ) + 1))) atTop (𝓝 c) ∧
      Tendsto (fun k : ℕ ↦ Real.rpow (irvingLeatherCount k : ℝ)
        (1 / (2 : ℝ) ^ k)) atTop (𝓝 c)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
