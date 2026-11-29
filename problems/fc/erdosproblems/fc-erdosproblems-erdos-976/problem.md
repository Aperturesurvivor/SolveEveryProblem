---
id: fc-erdosproblems-erdos-976
title: "Erdős Problem 976: Erdos976.erdos_976"
field: math
subfield: "number theory"
kind: proof
task: determine-value
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/976.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/976.lean#L59
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos976.erdos_976
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 976: Erdos976.erdos_976

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/976.lean#L59), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $f\in \mathbb{Z}[x]$ be an irreducible polynomial of degree $d\geq 2$. Let $F_f(n)$ be maximal
such that there exists $1\leq m\leq n$ with $f(m)$ is divisible by a prime $\geq F_f(n)$.
Equivalently, $F_f(n)$ is the greatest prime divisor of
$$\prod_{1\leq m\leq n}f(m).$$
Estimate $F_f(n)$.

We read "estimate" as determining the order of magnitude of $F_f(n)$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos976.erdos_976` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_976 (f : ℤ[X]) (hf : Irreducible f) (hd : 2 ≤ f.natDegree) :
    (fun n ↦ (F f n : ℝ)) =Θ[atTop] erdos_976.answer f
```

## Success test

Determine the value. Replace the `sorry` in the answer definition `Erdos976.erdos_976.answer` with an explicit value, and prove the statement with that definition. The value must be written out: a numeral, `some`/`none` of one, a rational or other explicit literal, or a formula built from these with ordinary arithmetic and standard named functions. It must not mention the set, function or predicate that the statement describes, and must not use `sSup`, `sInf`, `iSup`, `iInf`, `Classical.choose`, `Classical.epsilon`, `Nat.find` or a search run by `decide`. A value that is not a numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement could be closed by defining the answer as the quantity itself. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
