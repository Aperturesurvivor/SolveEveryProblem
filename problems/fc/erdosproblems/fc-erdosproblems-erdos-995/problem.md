---
id: fc-erdosproblems-erdos-995
title: "Erdős Problem 995"
field: math
subfield: "number theory; harmonic analysis"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/995.lean#L59
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_995
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 995

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/995.lean#L59), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Erdős Problem 995:

For every lacunary sequence $(n_k)$ of integers and every $f \in L^2([0,1])$ with
$\int_0^1 f = 0$, is it true that for almost all $\alpha$,
$$\sum_{k < N} f(\{\alpha n_k\}) = o\!\left(N \sqrt{\log\log N}\right)?$$

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_995` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_995 :
    ∀ (n : ℕ → ℕ), IsLacunary n → ∀ (f : ℝ → ℝ),
      MemLp f 2 (volume.restrict (Icc (0 : ℝ) 1)) →
      ∫ x in (0 : ℝ)..1, f x = 0 →
      ∀ᵐ α ∂(volume.restrict (Icc (0 : ℝ) 1)),
        partialSum n f α =o[atTop] fun N => (N : ℝ) * Real.sqrt (Real.log (Real.log N))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
