---
id: fc-greensopenproblems-green-17-variants-exponential
title: "Ben Green's Open Problem 17: Green17.green_17.variants.exponential"
field: math
subfield: "combinatorics; number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/17.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/17.lean#L130
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green17.green_17.variants.exponential
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 17: Green17.green_17.variants.exponential

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/17.lean#L130), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Is there a constant $c \in (0, 1)$ such that, for all large $n$, every set
$A \subseteq \mathbb{F}_3^n$ of density at least $(1 - c)^n$ contains a 3-term progression with
nonzero common difference in $\{0, 1\}^n$?

[Gr24] notes that a density $\alpha \to 0$ slowly enough forces such a progression, and that
this may even hold with $\alpha = (1-c)^n$ for some $c > 0$. We require $c < 1$, so that
$(1 - c)^n > 0$.

## Formal statement (from the source)

The authoritative statement is the declaration `Green17.green_17.variants.exponential` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_17.variants.exponential :
    ∃ c : ℝ, 0 < c ∧ c < 1 ∧ ∀ᶠ n : ℕ in atTop, ∀ A : Finset (𝔽₃ n),
      (1 - c) ^ n * 3 ^ n ≤ (A.card : ℝ) → HasRestrictedAP A
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
