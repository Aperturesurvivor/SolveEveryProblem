---
id: fc-oeis-11545-conjecture2
title: "$a(n)$ is the integer whose decimal digits are the first $n+1$ decimal digits of $\\pi$"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/11545.lean#L84
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: conjecture2
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# $a(n)$ is the integer whose decimal digits are the first $n+1$ decimal digits of $\pi$

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/11545.lean#L84), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Number of collisions occurring in a system consisting of an infinitely massive,
rigid wall at the origin, a ball with mass m stationary at position $x_1 > 0$,
and a ball with mass $(10^2n)m$ at position $x_2 > x_1$ and rolling toward the origin,
assuming perfectly elastic collisions and no friction.

Strictly speaking, this property, which is equivalent to the statement that the interval
$(m\pi, \pi/\textrm{arctan}(1/m))$ does not contain an integer for all $m = 10^n$, is not
known to be true for sure. In other words, we do not know for certain that A332045 does not
contain a power of $10$.

## Formal statement (from the source)

The authoritative statement is the declaration `conjecture2` in the source file above, which may use definitions and notation from that file.

```lean
theorem conjecture2 :
    ∀ n : ℕ, ¬ ∃ (k : ℤ),
      (Real.pi * (10 : ℝ) ^ n.cast < k.cast) ∧
      (k.cast < Real.pi / Real.arctan (1 / (10 : ℝ) ^ n.cast))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
