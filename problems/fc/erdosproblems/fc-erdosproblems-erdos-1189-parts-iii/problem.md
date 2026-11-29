---
id: fc-erdosproblems-erdos-1189-parts-iii
title: "Erdős Problem 1189: erdos_1189.parts.iii"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1189.lean#L132
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: erdos_1189.parts.iii
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Erdős Problem 1189: erdos_1189.parts.iii

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1189.lean#L132), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Call a set of distinct integers $1<n_1<\cdots<n_k$ a covering set if there is a choice of
$a_i\pmod{n_i}$ for $1\leq i\leq k$ such that every integer satisfies at least one of these
congruences. A set is an irreducible covering set if no proper subset is a covering set.

Determine or estimate $\max \sum\frac{1}{n_i}$, where the maximum ranges over all irreducible
covering sets of size $k$.

This is the third part. We read "determine or estimate" as an estimate up to constant factors.
In [Er80, p. 95] the maximum is taken over the irreducible covering sets
$1<n_1<\cdots<n_k\leq x$, as a function of $x$; we follow the problem page, which takes it over
the irreducible covering sets of size $k$.

## Formal statement (from the source)

The authoritative statement is the declaration `erdos_1189.parts.iii` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1189.parts.iii :
    maxReciprocalSum =Θ[atTop] erdos_1189.parts.iii.answer
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
