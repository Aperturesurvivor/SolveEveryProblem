---
id: fc-paper-pfisterpythagorasnumber-pfister-problem
title: "Pfister's problem on the Pythagoras number of $\\mathbb{R}(X_1, \\dots, X_n)$: PfisterPythagorasNumber.pfister_problem"
field: math
subfield: "number theory; field theory; algebraic geometry"
kind: proof
task: determine-value
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/PfisterPythagorasNumber.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PfisterPythagorasNumber.lean#L90
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: PfisterPythagorasNumber.pfister_problem
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Pfister's problem on the Pythagoras number of $\mathbb{R}(X_1, \dots, X_n)$: PfisterPythagorasNumber.pfister_problem

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/PfisterPythagorasNumber.lean#L90), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Pfister's problem** (Problem 1 of [Pfister1971, §4]): what is the true value of
$p(\mathbb{R}(X_1, \dots, X_n))$, as a function of $n$? It is $1$, $2$, $4$ for $n = 0, 1, 2$
(`pfister_problem.variants.zero`, `pfister_problem.variants.one`, `pfister_problem.variants.two`)
and open for every $n \ge 3$, where only the bounds
$n + 2 \le p(\mathbb{R}(X_1, \dots, X_n)) \le 2^n$ are known.

## Formal statement (from the source)

The authoritative statement is the declaration `PfisterPythagorasNumber.pfister_problem` in the source file above, which may use definitions and notation from that file.

```lean
theorem pfister_problem :
    ∀ n, IsLeast (pythagorasBounds (MvRatFunc (Fin n) ℝ)) (pfister_problem.answer n)
```

## Success test

Determine the value. Replace the `sorry` in the answer definition `PfisterPythagorasNumber.pfister_problem.answer` with an explicit term, and prove the statement with that definition. The term must be self-contained: it adds no new definitions and refers to no definition or theorem from the source file. It is a numeral, `some`/`none` of one, a rational or other explicit literal, or, where the answer's type is a function, set or predicate, an explicit formula built from these with ordinary arithmetic, logic and standard named functions. It must not use `sSup`, `sInf`, `iSup`, `iInf`, `Finset.sup`, `Finset.inf`, `Finset.max'`, `Finset.min'`, `Nat.find`, `Nat.findGreatest`, `Nat.count`, `Set.ncard`, `Set.encard`, `Classical.choose`, `Classical.some`, `Classical.epsilon`, `Exists.choose`, a search run by `decide`, or an `if` or `dite` whose condition is the statement or part of it. A term that is not a numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement could be closed by defining the answer as the quantity itself. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
