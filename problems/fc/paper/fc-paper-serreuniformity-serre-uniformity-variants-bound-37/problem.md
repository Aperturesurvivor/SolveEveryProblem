---
id: fc-paper-serreuniformity-serre-uniformity-variants-bound-37
title: "Serre's uniformity conjecture over the rationals: SerreUniformity.serre_uniformity.variants.bound_37"
field: math
subfield: "number theory; algebraic geometry"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/SerreUniformity.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/SerreUniformity.lean#L81
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: SerreUniformity.serre_uniformity.variants.bound_37
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Serre's uniformity conjecture over the rationals: SerreUniformity.serre_uniformity.variants.bound_37

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/SerreUniformity.lean#L81), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Serre's uniformity conjecture over $\mathbb{Q}$, explicit form**: the bound $C = 37$
works, i.e. every non-CM elliptic curve over $\mathbb{Q}$ has surjective mod-$p$ Galois
representation for every prime $p > 37$. From the introduction of [Lem17]: "This conjecture
remains open today, but, over the last forty years, there has been a lot of progress towards
a proof for $K = \mathbb{Q}$ — it is believed that, in this case, $p_K = 37$."

## Formal statement (from the source)

The authoritative statement is the declaration `SerreUniformity.serre_uniformity.variants.bound_37` in the source file above, which may use definitions and notation from that file.

```lean
theorem serre_uniformity.variants.bound_37 :
    ∀ (E : WeierstrassCurve ℚ) [E.IsElliptic], E.j ∉ cmJInvariants →
      ∀ p : ℕ, p.Prime → 37 < p → HasFullTorsionAction E p
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
