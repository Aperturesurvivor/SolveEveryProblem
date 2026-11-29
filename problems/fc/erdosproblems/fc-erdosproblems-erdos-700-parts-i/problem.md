---
id: fc-erdosproblems-erdos-700-parts-i
title: "Erdős Problem 700: erdos_700.parts.i"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/700.lean#L83
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_700.parts.i
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 700: erdos_700.parts.i

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/700.lean#L83), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Let $f(n) = \min_{1 < k \le n/2} \gcd(n, \binom{n}{k})$ and let $P(n)$ be the largest prime
dividing $n$.

**(a)** Characterise those composite $n$ such that $f(n) = n/P(n)$.

Erdős–Szekeres [ErSz78] note that $f(n) = n/P(n)$ when $n$ is a product of two primes
(`erdos_700.variants.prime_mul`), with $n = 30$ a further example. The characterisation itself is
open; we state it as the (unknown) set of all composite `n` with `f n = n / P n`.

This follows the largest-prime reading on erdosproblems.com. In [ErSz78, p. 98], the first prose
line below (7) reads: "where $P(n)$ is the greatest prime power which divides $n$."
The paper's reading is stated with $Q(n)$ in `erdos_700.variants.prime_power_divisor`.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_700.parts.i` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_700.parts.i :
    {n : ℕ | ¬ n.Prime ∧ 1 < n ∧ f n = n / P n} = erdos_700.parts.i.answer
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
