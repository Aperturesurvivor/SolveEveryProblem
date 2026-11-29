---
id: fc-books-problem10-6-problem-10-6-variant-1
title: "Bugeaud Collection of Conjectures and Open Questions: Rapidly Increasing Sequences Dense Modulo One: Bugeaud06.problem_10_6_variant_1"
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
citation: "FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_6.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_6.lean#L250
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Bugeaud06.problem_10_6_variant_1
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Bugeaud Collection of Conjectures and Open Questions: Rapidly Increasing Sequences Dense Modulo One: Bugeaud06.problem_10_6_variant_1

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_6.lean#L250), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Problem 10.6. Find a very rapidly increasing sequence $(m_n)_{n \ge 1}$ of positive
integers such that $(\{\xi m_n\})_{n \ge 1}$ is dense modulo one for every irrational
number $\xi$. Note: Furstenberg's $2^m3^n$ is sublacunary but requires two parameters.

This is the reading of "very rapidly increasing" as a lower bound on the consecutive ratios,
and it is the one that remains open. It is not answered by runs of consecutive integers, since
inside a run $m_{n+1} - m_n = 1$; and by `not_isLacunary_of_dense` any answer is pinched
between a decaying ratio floor and the failure of lacunarity. [Kat16, Cor. 4.9] gives a
universally densifying sequence of the multiplicative shape $\{2^n 3^e\}$, for which the
ratio condition reduces to a Diophantine statement about the differences of the exponents
$e$ times $\log_2 3$ modulo one.

## Formal statement (from the source)

The authoritative statement is the declaration `Bugeaud06.problem_10_6_variant_1` in the source file above, which may use definitions and notation from that file.

```lean
theorem problem_10_6_variant_1 :
    ∃ m : ℕ → ℕ,
    StrictMono m ∧
    IsGenuinelySublacunary m ∧
    ∀ ξ : ℝ, Irrational ξ →
      Dense (Set.range fun n => (↑(ξ * m n) : AddCircle (1 : ℝ)))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
