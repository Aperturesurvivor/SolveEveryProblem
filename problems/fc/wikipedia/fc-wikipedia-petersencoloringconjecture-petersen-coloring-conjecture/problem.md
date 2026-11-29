---
id: fc-wikipedia-petersencoloringconjecture-petersen-coloring-conjecture
title: "The Petersen colouring conjecture (Jaeger 1988)"
field: math
subfield: "combinatorics"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/PetersenColoringConjecture.lean#L62
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: petersen_coloring_conjecture
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# The Petersen colouring conjecture (Jaeger 1988)

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/PetersenColoringConjecture.lean#L62), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**The Petersen colouring conjecture (Jaeger 1988).**

Every bridgeless cubic graph has a Petersen colouring: an edge colouring by the edges of the
Petersen graph such that the three edges at each vertex are mapped onto the three edges at
some vertex of the Petersen graph. Jaeger showed that this conjecture implies both the
Berge–Fulkerson conjecture and the cycle double cover conjecture.

## Formal statement (from the source)

The authoritative statement is the declaration `petersen_coloring_conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem petersen_coloring_conjecture :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      (∀ v, G.degree v = 3) → G.IsBridgeless →
      ∃ φ : Sym2 V → Sym2 PetersenVertex, IsPetersenColoring G φ
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
