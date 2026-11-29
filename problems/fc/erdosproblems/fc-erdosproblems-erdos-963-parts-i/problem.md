---
id: fc-erdosproblems-erdos-963-parts-i
title: "Erdős Problem 963: Erdos963.erdos_963.parts.i"
field: math
subfield: "combinatorics; number theory"
kind: proof
task: determine-value
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/963.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/963.lean#L81
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos963.erdos_963.parts.i
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 963: Erdos963.erdos_963.parts.i

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/963.lean#L81), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $f(n)$ be the maximal $k$ such that in any set $A\subset \mathbb{R}$ of size $n$ there is a
subset $B\subseteq A$ of size $\lvert B\rvert\geq k$ which is dissociated that is, the sums
$\sum_{b\in S}b$ are distinct for all $S\subseteq B$. Estimate $f(n)$ - in particular, is it true
that $f(n)\geq \lfloor \log_2 n\rfloor$?

This is the first part, a problem of Erdős [Er65, p. 188]. We read "estimate" as an asymptotic
equivalence $f(n)\sim$ `answer n`. The order of magnitude $\log n$ is easy (see
`erdos_963.variants.greedy` and the example $a_i=i$ in [Er65, p. 188]), so the question is the
constant.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos963.erdos_963.parts.i` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_963.parts.i :
    (fun n : ℕ ↦ (f n : ℝ)) ~[atTop] erdos_963.parts.i.answer
```

## Success test

Determine the value. Replace the `sorry` in the answer definition `Erdos963.erdos_963.parts.i.answer` with an explicit term, and prove the statement with that definition. The term must be self-contained: it adds no new definitions and refers to no definition or theorem from the source file. It is a numeral, `some`/`none` of one, a rational or other explicit literal, or, where the answer's type is a function, set or predicate, an explicit formula built from these with ordinary arithmetic, logic and standard named functions. It must not use `sSup`, `sInf`, `iSup`, `iInf`, `Finset.sup`, `Finset.inf`, `Finset.max'`, `Finset.min'`, `Nat.find`, `Nat.findGreatest`, `Nat.count`, `Set.ncard`, `Set.encard`, `Classical.choose`, `Classical.some`, `Classical.epsilon`, `Exists.choose`, a search run by `decide`, or an `if` or `dite` whose condition is the statement or part of it. A term that is not a numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement could be closed by defining the answer as the quantity itself. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
