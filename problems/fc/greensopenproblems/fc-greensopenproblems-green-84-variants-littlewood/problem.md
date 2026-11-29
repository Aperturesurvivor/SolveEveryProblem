---
id: fc-greensopenproblems-green-84-variants-littlewood
title: "Ben Green's Open Problem 84: Green84.green_84.variants.littlewood"
field: math
subfield: "combinatorics; complex analysis; harmonic analysis"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/84.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/84.lean#L114
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green84.green_84.variants.littlewood
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 84: Green84.green_84.variants.littlewood

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/84.lean#L114), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Littlewood's problem asks "whether there is in fact such a polynomial with
$|P(z)| = (1 + o(1))\sqrt{N}$ always"; [Gr24] adds that "the answer to this may well be no".

We read it as for `green_84`: for every $\varepsilon > 0$ and all sufficiently large $N$ there is
$f : [N] \to \{-1, 1\}$ with $\bigl||\hat f(\theta)| - \sqrt{N}\bigr| \le \varepsilon\sqrt{N}$ for
all $\theta$. With unimodular complex coefficients in place of $\pm 1$ such polynomials exist,
by Kahane's theorem `Erdos230.erdos_230.variants.ultraflat`. For $\pm 1$ coefficients the upper
half holds: for every $\eta > 0$ and all large $N$ some choice gives $\max_\theta |\hat f(\theta)|
\le (1 + \eta)\sqrt{N}$ [OAI26a, Theorem 1.1] (which answers `Erdos1150.erdos_1150`), but that
theorem gives no lower bound for $|\hat f|$.

## Formal statement (from the source)

The authoritative statement is the declaration `Green84.green_84.variants.littlewood` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_84.variants.littlewood :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ N in atTop, ∃ f : ℕ → ℤ, IsSignOn N f ∧
      ∀ θ : ℝ, |‖fourierSum N f θ‖ - √N| ≤ ε * √N
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
