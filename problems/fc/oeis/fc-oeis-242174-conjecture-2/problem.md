---
id: fc-oeis-242174-conjecture-2
title: "Least primitive prime divisor of the Franel numbers of order $4$: OeisA242174.conjecture_2"
field: math
subfield: "number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/OEIS/242174.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/242174.lean#L85
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: OeisA242174.conjecture_2
license: "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (OEIS, CC BY-SA 4.0)"
---

# Least primitive prime divisor of the Franel numbers of order $4$: OeisA242174.conjecture_2

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/242174.lean#L85), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Not copied: the description in the source quotes OEIS, whose text is CC BY-SA 4.0 (share-alike). Read it in the source file linked above, or at [OEIS](https://oeis.org/A242174).

## Formal statement (from the source)

The authoritative statement is the declaration `OeisA242174.conjecture_2` in the source file above, which may use definitions and notation from that file.

```lean
theorem conjecture_2 (r : ℕ) (hr : 2 < r) :
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n → primitivePrimeDivisorFranel r n ≠ 1
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
