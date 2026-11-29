---
id: fc-erdosproblems-erdos-554
title: "Erdős Problem 554: Erdos554.erdos_554"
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
citation: "FormalConjectures/ErdosProblems/554.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/554.lean#L84
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos554.erdos_554
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 554: Erdos554.erdos_554

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/554.lean#L84), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $R_k(G)$ denote the minimal $m$ such that if the edges of $K_m$ are $k$-coloured then there
is a monochromatic copy of $G$. Show that
$$\lim_{k\to \infty}\frac{R_k(C_{2n+1})}{R_k(K_3)}=0$$
for any $n\geq 2$.

A problem of Erdős and Graham. The case $n = 1$ is excluded since $C_3 = K_3$. This problem is
#23 in Ramsey Theory in the graphs problem collection.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos554.erdos_554` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_554 (n : ℕ) (hn : 2 ≤ n) :
    Tendsto (fun k : ℕ ↦ (multicolourGraphRamsey k (cycleGraph (2 * n + 1)) : ℝ) /
      (multicolourGraphRamsey k (completeGraph (Fin 3)) : ℝ)) atTop (𝓝 0)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
