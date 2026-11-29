---
id: fc-erdosproblems-erdos-1174-parts-i
title: "Erdős Problem 1174: Erdos1174.erdos_1174.parts.i"
field: math
subfield: "logic; combinatorics"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/1174.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1174.lean#L50
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1174.erdos_1174.parts.i
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1174: Erdos1174.erdos_1174.parts.i

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1174.lean#L50), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Erdős Problem 1174, part (i)** [Va99, 7.91]. A problem of Erdős and Hajnal:
does there exist a graph $G$ with no $K_4$ such that every edge colouring of $G$
with countably many colours contains a monochromatic $K_3$?

For simplicity the colourings are given on all unordered pairs $\operatorname{Sym}_2(V)$;
only the values on the edges of $G$ matter, since a monochromatic triangle is witnessed by
edges alone.

Shelah proved that a graph with this property can consistently exist, so the
problem is not disprovable in ZFC; whether such a graph exists outright remains open.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1174.erdos_1174.parts.i` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1174.parts.i :
    ∃ (V : Type) (G : SimpleGraph V), G.CliqueFree 4 ∧
      ∀ c : Sym2 V → ℕ, ∃ x y z : V,
        G.Adj x y ∧ G.Adj y z ∧ G.Adj x z ∧
        c s(x, y) = c s(y, z) ∧ c s(y, z) = c s(x, z)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
