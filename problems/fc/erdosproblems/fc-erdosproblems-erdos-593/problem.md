---
id: fc-erdosproblems-erdos-593
title: "Erdős Problem 593"
field: math
subfield: "combinatorics"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/593.lean#L63
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_593
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 593

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/593.lean#L63), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**Erdős Problem 593 (\$500)**: Characterize those finite 3-uniform hypergraphs which appear
in every 3-uniform hypergraph of chromatic number $> \aleph_0$.

The answer is the set of obligatory finite 3-uniform hypergraphs, represented here on the
labelled vertex sets `Fin n`.

Two-colorability (Property B) is a necessary condition, see
`erdos_593.variants.obligatory_implies_two_colorable`, but it is not sufficient: two triples
sharing a pair form a 2-colorable hypergraph that is not obligatory, see
`erdos_593.variants.common_pair_not_obligatory`. In the graph case ($r = 2$) the problem is
completely solved by Erdős–Galvin–Hajnal [EGH75]: the obligatory graphs are exactly the finite
bipartite graphs.

A resolution has been claimed by E. Li (arXiv:2606.24882, 2026); at the time of writing
erdosproblems.com still lists the problem as open.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_593` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_593 :
    {p : Σ n : ℕ, UniformHypergraph (Fin n) 3 | p.2.IsObligatory} = erdos_593.answer
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
