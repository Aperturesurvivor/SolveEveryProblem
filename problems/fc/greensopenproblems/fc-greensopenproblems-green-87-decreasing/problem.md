---
id: fc-greensopenproblems-green-87-decreasing
title: "Green's Open Problem 87: Green87.green_87.decreasing"
field: math
subfield: "combinatorics; group theory; probability"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/87.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/87.lean#L73
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green87.green_87.decreasing
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Green's Open Problem 87: Green87.green_87.decreasing

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/87.lean#L73), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $p(k)$ be the limit, as $n \to \infty$, of the probability that a random permutation of
$[n]$ preserves some set of size $k$. Is $p(k)$ a decreasing function of $k$?

This is a conjecture of Peter Cameron (2010), see [BW15]. The statement is taken in the strict
sense, as in [BW15]: they verified $p(k) > p(k + 1)$ for $k < 30$, and the values computed
numerically in [Ve26] satisfy it for $k < 121$. Note $p(0) = 1$, since the empty set is always
fixed, and $p(1) = 1 - 1/e$. The limit $p$ is quantified inside the statement; it exists and is
unique by `green_87.variants.exists_tendsto`.

## Formal statement (from the source)

The authoritative statement is the declaration `Green87.green_87.decreasing` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_87.decreasing :
    ∀ p : ℕ → ℝ, (∀ k, Tendsto (fun n ↦ i n k) atTop (𝓝 (p k))) → StrictAnti p
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
