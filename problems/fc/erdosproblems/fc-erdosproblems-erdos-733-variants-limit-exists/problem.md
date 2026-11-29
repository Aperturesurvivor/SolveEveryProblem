---
id: fc-erdosproblems-erdos-733-variants-limit-exists
title: "Erdős Problem 733: Erdos733.erdos_733.variants.limit_exists"
field: math
subfield: "combinatorics; convex and discrete geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/733.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/733.lean#L122
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos733.erdos_733.variants.limit_exists
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 733: Erdos733.erdos_733.variants.limit_exists

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/733.lean#L122), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Erdős [Er81] writes that it is 'easy' to prove there are at least
$$\exp(cn^{1/2})$$
many such sequences for some constant $c>0$, but expected proving the upper bound to be
difficult. Once it is done, he asked for the existence and value of
$$\lim_{n\to \infty}\frac{\log f(n)}{n^{1/2}},$$
where $f(n)$ counts the number of line-compatible sequences. Does this limit exist?

In [Er81], $f(n)$ counts the sequences of the numbers of points on all the lines determined by
$n$ points, i.e. `(allLinesSequences n).ncard`; this set is finite, as a subset of
`compatibleSequences n`.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos733.erdos_733.variants.limit_exists` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_733.variants.limit_exists :
    ∃ c : ℝ, Tendsto
      (fun n : ℕ ↦ Real.log ((allLinesSequences n).ncard : ℝ) / Real.sqrt n)
      atTop (𝓝 c)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
