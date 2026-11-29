---
id: fc-oeis-227923-conjecture-3
title: "Representations using Sophie Germain primes and twin prime pairs"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/227923.lean#L81
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: conjecture_3
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Representations using Sophie Germain primes and twin prime pairs

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/227923.lean#L81), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Conjecture (ii), cousin prime variant: Any integer $n > 1$ can be written as $x + y$
($x, y > 0$) such that $6x - 1$ is a Sophie Germain prime and $\{6y + 1, 6y + 5\}$ is a
cousin prime pair.

## Formal statement (from the source)

The authoritative statement is the declaration `conjecture_3` in the source file above, which may use definitions and notation from that file.

```lean
theorem conjecture_3 (n : ℕ) (hn : n > 1) :
    ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ x + y = n ∧
      (6 * x - 1).Prime ∧ (12 * x - 1).Prime ∧
      (6 * y + 1).Prime ∧ (6 * y + 5).Prime
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
