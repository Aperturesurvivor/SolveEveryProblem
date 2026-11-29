---
id: fc-arxiv-collatzlike
title: "Digit $2$ in base $3$ representation of $2^n$: Arxiv.«2107.12475».CollatzLike"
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
citation: "FormalConjectures/Arxiv/2107.12475/CollatzLike.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2107.12475/CollatzLike.lean#L51
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Arxiv.«2107.12475».CollatzLike
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Digit $2$ in base $3$ representation of $2^n$: Arxiv.«2107.12475».CollatzLike

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Arxiv/2107.12475/CollatzLike.lean#L51), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

For $n > 8$, $2^n$ is not the sum of distinct powers of $3$. Expressed here in terms of the base $3$ digits of $2^n$.

This conjecture is equivalent to the non-halting of a $15$-state $2$-symbol Turing Machine.
The Turing Machine version is formalized in
[cryptids](https://github.com/google-deepmind/cryptids/blob/main/Cryptids/Semantics/ErdosTernary15.lean):
`ConjectureMachines.ErdosTernary15.halts_erdosTernary15_iff_exists_counterexample` proves that
this machine halts on the blank tape if and only if some $2^n$ with $n > 8$ has no digit $2$ in
base $3$. The repository also proves this for Tristan Stérin's $14$-state machine.

Source: *Hardness of Busy Beaver Value BB(15)*: https://link.springer.com/chapter/10.1007/978-3-031-72621-7_9
This is also https://arxiv.org/abs/2107.12475.

## Formal statement (from the source)

The authoritative statement is the declaration `Arxiv.«2107.12475».CollatzLike` in the source file above, which may use definitions and notation from that file.

```lean
theorem CollatzLike (n : ℕ) (hn : 8 < n) : 2 ∈ Nat.digits 3 (2^n)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
