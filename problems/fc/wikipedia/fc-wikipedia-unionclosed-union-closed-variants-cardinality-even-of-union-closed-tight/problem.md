---
id: fc-wikipedia-unionclosed-union-closed-variants-cardinality-even-of-union-closed-tight
title: "Union-closed sets conjecture: union_closed.variants.cardinality_even_of_union_closed_tight"
field: math
subfield: "combinatorics"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/UnionClosed.lean#L215
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: union_closed.variants.cardinality_even_of_union_closed_tight
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Union-closed sets conjecture: union_closed.variants.cardinality_even_of_union_closed_tight

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/UnionClosed.lean#L215), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

The union-closed sets conjecture is tight for a union-closed family `A` if the largest number of
sets in `A` containing a common element is exactly half of the sets in `A`, that is,
$\max_i |\{X \in A : i \in X\}| = |A| / 2$.

If the union-closed sets conjecture is tight for some family `A` then $|A| = 2^k$ for some $k$.
This is the first part of Conjecture 3 in the reference below; its second part (that the
family then contains the power set of a $k$-element set as a "submatrix") is not formalized here.

Reference: Conjecture 3 in https://www.nieuwarchief.nl/serie5/pdf/naw5-2023-24-4-225.pdf.

## Formal statement (from the source)

The authoritative statement is the declaration `union_closed.variants.cardinality_even_of_union_closed_tight` in the source file above, which may use definitions and notation from that file.

```lean
theorem union_closed.variants.cardinality_even_of_union_closed_tight [Nonempty n]
    (h_ne_singleton_empty : A ≠ {∅})
    (h_ne_empty : A ≠ ∅)
    (h_union_closed : IsUnionClosed A)
    (h_tight : IsGreatest (Set.range fun i : n => (#{x ∈ A | i ∈ x} : ℚ)) ((1 / 2 : ℚ) * #A)) :
    ∃ k, #A = 2 ^ k
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
