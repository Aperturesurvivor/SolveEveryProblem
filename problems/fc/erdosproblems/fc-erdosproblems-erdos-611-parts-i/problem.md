---
id: fc-erdosproblems-erdos-611-parts-i
title: "Erdős Problem 611: Erdos611.erdos_611.parts.i"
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
citation: "FormalConjectures/ErdosProblems/611.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/611.lean#L66
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos611.erdos_611.parts.i
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 611: Erdos611.erdos_611.parts.i

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/611.lean#L66), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

For a graph $G$ let $\tau(G)$ denote the minimal number of vertices that include at least one
from each maximal clique of $G$. Is it true that if all maximal cliques in $G$ have at least $cn$
vertices then $\tau(G) = o_c(n)$?

Here $n$ is the number of vertices, and $o_c(n)$ is uniform over all such graphs on $n$ vertices.
$\tau(G)$ is `SimpleGraph.cliqueTransversalNumber`, which (as in Erdős Problem 151) ignores
maximal cliques on one vertex; this makes no difference here, since for large $n$ every maximal
clique has at least $cn \geq 2$ vertices.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos611.erdos_611.parts.i` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_611.parts.i :
    ∀ c > (0 : ℝ), ∀ ε > (0 : ℝ), ∀ᶠ n : ℕ in atTop, ∀ G : SimpleGraph (Fin n),
      AllMaximalCliquesAtLeast G (c * (n : ℝ)) →
        (G.cliqueTransversalNumber : ℝ) ≤ ε * (n : ℝ)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
