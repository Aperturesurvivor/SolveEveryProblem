---
id: fc-erdosproblems-erdos-700-variants-prime-power-divisor
title: "Erdős Problem 700: erdos_700.variants.prime_power_divisor"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/700.lean#L93
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_700.variants.prime_power_divisor
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 700: erdos_700.variants.prime_power_divisor

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/700.lean#L93), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Characterise those composite $n$ such that $f(n) = n/Q(n)$, where $Q(n)$ is the largest
prime-power divisor of $n$. This is the reading of part (a) in Erdős–Szekeres
[ErSz78, pp. 98–99](https://combinatorica.hu/~p_erdos/1978-46.pdf).

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_700.variants.prime_power_divisor` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_700.variants.prime_power_divisor :
    {n : ℕ | ¬ n.Prime ∧ 1 < n ∧ f n = n / Q n} = erdos_700.variants.prime_power_divisor.answer
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
