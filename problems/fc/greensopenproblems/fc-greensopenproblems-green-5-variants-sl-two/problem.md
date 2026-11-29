---
id: fc-greensopenproblems-green-5-variants-sl-two
title: "Ben Green's Open Problem 5: green_5.variants.sl_two"
field: math
subfield: "combinatorics; group theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/5.lean#L83
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: green_5.variants.sl_two
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Ben Green's Open Problem 5: green_5.variants.sl_two

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/5.lean#L83), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

A good model problem would be to determine the largest product-free subsets of
$\mathrm{SL}_2(\mathbb{F}_p)$.

## Formal statement (from the source)

The authoritative statement is the declaration `green_5.variants.sl_two` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_5.variants.sl_two (p : ℕ) [Fact p.Prime] :
    let S : Finset (SL₂ p) := (green_5.variants.sl_two.answer p)
    MaximalFor (IsProductFree (M := SL₂ p)) Set.ncard (S : Set (SL₂ p))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
