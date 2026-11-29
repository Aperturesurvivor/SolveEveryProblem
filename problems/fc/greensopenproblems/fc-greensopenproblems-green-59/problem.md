---
id: fc-greensopenproblems-green-59
title: "Ben Green's Open Problem 59: Green59.green_59"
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
citation: "FormalConjectures/GreensOpenProblems/59.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/59.lean#L69
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green59.green_59
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 59: Green59.green_59

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/59.lean#L69), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Is every $n \le N$ the sum of two integers, all of whose prime factors are at most
$N^\varepsilon$?

We read this as: for every $\varepsilon > 0$ and every sufficiently large $N$, every integer
$2 \le n \le N$ is $a + b$ with positive integers $a, b$ whose prime factors are all at most
$N^\varepsilon$. Positive summands exclude $n = 1$. [Gr24] quotes Erdős [Er82] for an
essentially equivalent conjecture, which is
[Erdős Problem 334](https://www.erdosproblems.com/334). [Gr24] also reports a remark of Wooley:
a positive answer for every $\varepsilon > 0$ would solve Vinogradov's least quadratic
non-residue problem for primes $p \equiv 3 \pmod 4$.

## Formal statement (from the source)

The authoritative statement is the declaration `Green59.green_59` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_59 :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop, ∀ n ∈ Finset.Icc 2 N, ∃ a b : ℕ, 0 < a ∧ 0 < b ∧
      a + b = n ∧ IsSmooth ((N : ℝ) ^ ε) a ∧ IsSmooth ((N : ℝ) ^ ε) b
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
