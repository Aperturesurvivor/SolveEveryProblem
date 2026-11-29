---
id: fc-wikipedia-bergefulkersonconjecture-berge-fulkerson-conjecture-variants-fan-raspaud
title: "The Berge–Fulkerson conjecture: berge_fulkerson_conjecture.variants.fan_raspaud"
field: math
subfield: "combinatorics"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/BergeFulkersonConjecture.lean#L94
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: berge_fulkerson_conjecture.variants.fan_raspaud
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# The Berge–Fulkerson conjecture: berge_fulkerson_conjecture.variants.fan_raspaud

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/BergeFulkersonConjecture.lean#L94), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**The Fan–Raspaud conjecture (1994).**

Every bridgeless cubic graph has three perfect matchings with no edge common to all three.
This would follow from the Berge–Fulkerson conjecture.

*Reference:* [FR94].

## Formal statement (from the source)

The authoritative statement is the declaration `berge_fulkerson_conjecture.variants.fan_raspaud` in the source file above, which may use definitions and notation from that file.

```lean
theorem berge_fulkerson_conjecture.variants.fan_raspaud :
    ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
      IsCubic G → G.IsBridgeless →
      ∃ M : Fin 3 → G.Subgraph, (∀ i, (M i).IsPerfectMatching) ∧
        ∀ e, ¬ (e ∈ (M 0).edgeSet ∧ e ∈ (M 1).edgeSet ∧ e ∈ (M 2).edgeSet)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
