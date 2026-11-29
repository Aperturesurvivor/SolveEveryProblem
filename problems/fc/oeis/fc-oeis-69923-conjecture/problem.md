---
id: fc-oeis-69923-conjecture
title: "Number of primes $p$ such that $2^n \\le p \\le 2^n + \\mathrm{prime}(n)$"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/69923.lean#L78
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: conjecture
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Number of primes $p$ such that $2^n \le p \le 2^n + \mathrm{prime}(n)$

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/69923.lean#L78), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

For any $n > 0$, is there always at least one prime $p$ such that
$2^n \le p \le 2^n + \mathrm{prime}(n)$?
(checked up to $n = 250$). In this case, that would be stronger than the Schinzel conjecture:
"for $m > 1$ there's at least one prime $p$ such that $m \le p \le m + \log(m)^2$" since,
for $n > 2$, $\mathrm{prime}(n) < \log(2^n)^2 = n^2 \log(2)$.

## Formal statement (from the source)

The authoritative statement is the declaration `conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem conjecture (n : ℕ) (hn : 0 < n) : 1 ≤ a n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
