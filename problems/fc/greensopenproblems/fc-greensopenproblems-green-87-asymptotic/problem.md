---
id: fc-greensopenproblems-green-87-asymptotic
title: "Green's Open Problem 87: Green87.green_87.asymptotic"
field: math
subfield: "combinatorics; group theory; probability"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/GreensOpenProblems/87.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/87.lean#L94
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green87.green_87.asymptotic
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Green's Open Problem 87: Green87.green_87.asymptotic

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/87.lean#L94), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Is $p(k) = (C + o(1)) k^{-\delta} (\log k)^{-3/2}$ for some absolute constant $C$?

Green and Sawhney [GS26] proved $p(k) = (1 + o(1)) f(\{\log_2 k\}) k^{-\delta} (\log k)^{-3/2}$
for an explicit smooth, positive $f$ on $\mathbb{R} / \mathbb{Z}$ with
$\max f / \min f < 1 + 2 \cdot 10^{-7}$. The question is therefore equivalent to whether $f$ is
constant; they conjecture that it is not, so the expected answer is no, but this has not been
proved.

## Formal statement (from the source)

The authoritative statement is the declaration `Green87.green_87.asymptotic` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_87.asymptotic :
    ∀ p : ℕ → ℝ, (∀ k, Tendsto (fun n ↦ i n k) atTop (𝓝 (p k))) →
      ∃ C : ℝ, 0 < C ∧
        p ~[atTop] fun k : ℕ ↦ C * (k : ℝ) ^ (-δ) * (Real.log k) ^ (-(3 / 2 : ℝ))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
