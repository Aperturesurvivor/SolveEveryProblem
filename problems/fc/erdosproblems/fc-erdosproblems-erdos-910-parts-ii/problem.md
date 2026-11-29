---
id: fc-erdosproblems-erdos-910-parts-ii
title: "Erdős Problem 910: Erdos910.erdos_910.parts.ii"
field: math
subfield: "general topology"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/910.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/910.lean#L74
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos910.erdos_910.parts.ii
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 910: Erdos910.erdos_910.parts.ii

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/910.lean#L74), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

If $n\geq 2$ does every connected set in $\mathbb{R}^n$ contain more than $2^{\aleph_0}$ many
connected subsets?

Erdős [Er82e, p. 77] asks this for connected sets of dimension greater than one; [Er44, p. 446]
asks, for these sets, for $2^{\mathfrak{c}}$ connected subsets. The condition $n\geq 2$ alone
would make the answer trivially no: a segment in $\mathbb{R}^2$ has only $2^{\aleph_0}$ connected
subsets, its intervals. So we require `1 < smallInductiveDimension X`, which agrees with the
covering dimension for subsets of $\mathbb{R}^n$. As in `erdos_910.parts.i`, single points are not
counted as connected sets [Er44, p. 445].

Rudin's set $M$ [Ru58] has at most $2^{\aleph_0}$ connected subsets, since each one with more than
one point is $M$ minus a countable set. But $M$ lies in Rudin's continuum
$I=\bigcap_n\Gamma_n^*$, where each $\Gamma_n$ is a chain of $2$-cells whose links have diameter
less than $1/n$ [Ru58, 1.1-1.2], so $I$, and hence $M$, has dimension at most one. Rudin's set
therefore does not answer this question as Erdős states it.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos910.erdos_910.parts.ii` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_910.parts.ii :
    ∀ (n : ℕ) (X : Set (EuclideanSpace ℝ (Fin n))), IsConnected X →
      1 < smallInductiveDimension X →
      𝔠 < Cardinal.mk {Y : Set (EuclideanSpace ℝ (Fin n)) |
        Y ⊆ X ∧ IsConnected Y ∧ Y.Nontrivial}
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
