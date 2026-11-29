---
id: fc-erdosproblems-erdos-661
title: "Erdős Problem 661: Erdos661.erdos_661"
field: math
subfield: "convex and discrete geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/661.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/661.lean#L74
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos661.erdos_661
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 661: Erdos661.erdos_661

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/661.lean#L74), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Are there, for all large $n$, some points $x_1,\ldots,x_n,y_1,\ldots,y_n\in \mathbb{R}^2$ such that
the number of distinct distances $d(x_i,y_j)$ is
$$o\left(\frac{n}{\sqrt{\log n}}\right)?$$

We require all $2n$ points to be distinct; without any distinctness one could take all points
equal and get a single distance. Writing $F(n)$ for the minimal number of such distances
(`minimalCrossDistances ℝ² n`), the question asks whether $F(n) = o(n / \sqrt{\log n})$. This is
equivalent to the existence, for all large $n$, of configurations whose count is at most $g(n)$
for some fixed $g(n) = o(n / \sqrt{\log n})$, since the infimum is attained.

The source adds that one can also ask this for points in $\mathbb{R}^3$. Taken literally, the
question is easy there, since a cubic grid of $2n$ points determines only $O(n^{2/3})$ distinct
distances, so we do not state it.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos661.erdos_661` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_661 :
    (fun n => (minimalCrossDistances ℝ² n : ℝ)) =o[atTop]
      (fun (n : ℕ) => (n : ℝ) / (n : ℝ).log.sqrt)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
