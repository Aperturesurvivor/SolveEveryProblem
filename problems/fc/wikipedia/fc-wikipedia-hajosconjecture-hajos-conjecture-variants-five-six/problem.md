---
id: fc-wikipedia-hajosconjecture-hajos-conjecture-variants-five-six
title: "Hajós' conjecture (1961) — disproved: hajos_conjecture.variants.five_six"
field: math
subfield: "combinatorics"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/HajosConjecture.lean#L96
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: hajos_conjecture.variants.five_six
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Hajós' conjecture (1961) — disproved: hajos_conjecture.variants.five_six

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/HajosConjecture.lean#L96), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**The cases $k = 5$ and $k = 6$ remain open.**

Whether every $5$-chromatic graph contains a subdivision of $K_5$, and every $6$-chromatic graph
a subdivision of $K_6$, is unknown (see [Th05]).

## Formal statement (from the source)

The authoritative statement is the declaration `hajos_conjecture.variants.five_six` in the source file above, which may use definitions and notation from that file.

```lean
theorem hajos_conjecture.variants.five_six :
    ∀ {V : Type} [Fintype V] (G : SimpleGraph V) (k : ℕ), k = 5 ∨ k = 6 →
      (k : ℕ∞) ≤ G.chromaticNumber → ContainsSubdivision (completeGraph (Fin k)) G
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
