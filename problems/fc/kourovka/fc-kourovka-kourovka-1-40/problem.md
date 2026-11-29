---
id: fc-kourovka-kourovka-1-40
title: "Conjecture 1.40: Kourovka.«1.40».kourovka_1_40"
field: math
subfield: "group theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Kourovka/1_40.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Kourovka/1_40.lean#L66
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Kourovka.«1.40».kourovka_1_40
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Conjecture 1.40: Kourovka.«1.40».kourovka_1_40

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Kourovka/1_40.lean#L66), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Is a group a nilgroup if it is the product of two normal nilsubgroups?

Since $H$ and $K$ are normal, the product $HK$ coincides with the join
$H \sqcup K$, so "$G$ is the product of $H$ and $K$" is stated as
$H \sqcup K = G$.

## Formal statement (from the source)

The authoritative statement is the declaration `Kourovka.«1.40».kourovka_1_40` in the source file above, which may use definitions and notation from that file.

```lean
theorem kourovka_1_40 :
    ∀ (G : Type) [Group G] (H K : Subgroup G),
      H.Normal → K.Normal → IsEngelGroup H → IsEngelGroup K → H ⊔ K = ⊤ →
      IsEngelGroup G
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
