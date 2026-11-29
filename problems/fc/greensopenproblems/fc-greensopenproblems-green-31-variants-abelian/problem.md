---
id: fc-greensopenproblems-green-31-variants-abelian
title: "Ben Green's Open Problem 31: Green31.green_31.variants.abelian"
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
citation: "FormalConjectures/GreensOpenProblems/31.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/31.lean#L213
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Green31.green_31.variants.abelian
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Ben Green's Open Problem 31: Green31.green_31.variants.abelian

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/31.lean#L213), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

It is not known whether, if $G$ is an abelian group of size $n$, there always exists a Sidon subset
of $G$ of size $0.01\sqrt{n}$ [Gr24].

Green defines a Sidon set by $r_A(n) \le 1$ [Gr24, Section 4]. Read literally, this forbids
$a + a = b + b$ with $a \ne b$, and the answer is trivially negative: a Sidon subset of a group
of exponent $2$ then has at most one element. We use the definition of Babai and Sós [BS85]
instead, see `IsGroupSidon`.

## Formal statement (from the source)

The authoritative statement is the declaration `Green31.green_31.variants.abelian` in the source file above, which may use definitions and notation from that file.

```lean
theorem green_31.variants.abelian :
    ∀ (G : Type) [AddCommGroup G] [Fintype G],
      ∃ S : Finset G, IsGroupSidon (S : Set G) ∧
        0.01 * Real.sqrt (Fintype.card G) ≤ S.card
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
