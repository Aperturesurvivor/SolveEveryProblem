---
id: fc-erdosproblems-erdos-669-parts-ii
title: "Erdős Problem 669: erdos_669.parts.ii"
field: math
subfield: "convex and discrete geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/669.lean#L164
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_669.parts.ii
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 669: erdos_669.parts.ii

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/669.lean#L164), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Let $F_k(n)$ be minimal such that for any $n$ points in $\mathbb{R}^2$ there exist at most
$F_k(n)$ many distinct lines passing through at least $k$ of the points, and $f_k(n)$ similarly
but with lines passing through exactly $k$ points.

Estimate $f_k(n)$ and $F_k(n)$ - in particular, determine $\lim F_k(n)/n^2$ and
$\lim f_k(n)/n^2$.

This part asks for $\lim f_k(n)/n^2$ for $k \geq 3$ (the case $k = 2$ is trivial). The
original question [Er97f, Problem 16] asks for the limits "if they exist", so the answer allows
nonexistence: the answer at $k$ is `some x` if the limit exists and equals $x$, and `none`
otherwise.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_669.parts.ii` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_669.parts.ii :
    ∀ k : ℕ, 3 ≤ k → ∀ x : ℝ,
      erdos_669.parts.ii.answer k = some x ↔
        Tendsto (fun n : ℕ => (maxLinesExactly k n : ℝ) / (n : ℝ) ^ 2) atTop (𝓝 x)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
