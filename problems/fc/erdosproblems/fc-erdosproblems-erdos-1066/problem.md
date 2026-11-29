---
id: fc-erdosproblems-erdos-1066
title: "Erdős Problem 1066"
field: math
subfield: "combinatorics; convex and discrete geometry"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1066.lean#L83
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_1066
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 1066

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1066.lean#L83), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Let $G$ be a graph given by $n$ points in $\mathbb{R}^2$, where any two distinct points are at
least distance $1$ apart, and we draw an edge between two points if they are distance $1$ apart.

Let $g(n)$ be maximal such that any such graph always has an independent set on at least $g(n)$
vertices. Estimate $g(n)$, or perhaps $\lim \frac{g(n)}{n}$.

We ask for $\lim g(n)/n$. The limit exists by Fekete's lemma, since placing two configurations far
apart shows $g(a+b) \leq g(a)+g(b)$.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_1066` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1066 :
    Tendsto (fun n : ℕ ↦ (g n : ℝ) / n) atTop (𝓝 erdos_1066.answer)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
