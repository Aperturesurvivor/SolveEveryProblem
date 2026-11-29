---
id: fc-wikipedia-sidorenkoconjecture-tournament-anti-sidorenko-trees-conjecture-tournamenton
title: "Sidorenko's conjecture (1993)"
field: math
subfield: "combinatorics"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SidorenkoConjecture.lean#L171
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: tournament_anti_sidorenko_trees_conjecture_tournamenton
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Sidorenko's conjecture (1993)

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SidorenkoConjecture.lean#L171), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Tournament Anti-Sidorenko (TAS) Trees Conjecture (Tournamenton limit version).**

For every finite undirected tree $T$, there exists an orientation $\vec{T}$ of its edges such that
for every tournamenton $W : [0, 1]^2 \to [0, 1]$, the homomorphism density satisfies:
$$ t_{\vec{T}}(W) \le 2^{-e(T)} $$
where $e(T)$ is the total number of edges in $T$.

## Formal statement (from the source)

The authoritative statement is the declaration `tournament_anti_sidorenko_trees_conjecture_tournamenton` in the source file above, which may use definitions and notation from that file.

```lean
theorem tournament_anti_sidorenko_trees_conjecture_tournamenton :
    ∀ {V : Type*} [Fintype V] [DecidableEq V] (T : SimpleGraph V) [DecidableRel T.Adj],
      T.IsTree →
      ∃ (D : Digraph V),
        D.IsOrientation T ∧
        ∀ (W : LimitObjects.Tournamenton),
          tournamentonHomDensity D W ≤ (1 / 2 : ℝ) ^ T.edgeFinset.card
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
