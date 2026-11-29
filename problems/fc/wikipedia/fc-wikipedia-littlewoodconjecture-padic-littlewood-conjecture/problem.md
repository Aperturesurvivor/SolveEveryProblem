---
id: fc-wikipedia-littlewoodconjecture-padic-littlewood-conjecture
title: "Littlewood conjectures"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LittlewoodConjecture.lean#L58
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: padic_littlewood_conjecture
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Littlewood conjectures

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/LittlewoodConjecture.lean#L58), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

For real number $\alpha$ and prime $p$,
$$
  \liminf\_{n \to\infty} n |n|\_{p}\||n\alpha\|| = 0
$$
where $\||x\|| := \min(|x - \lfloor x \rfloor|, |x - \lceil x \rceil|)$ is the distance
to the nearest integer, and $|x|\_{p}$ is the $p$-adic norm.

## Formal statement (from the source)

The authoritative statement is the declaration `padic_littlewood_conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem padic_littlewood_conjecture (α : ℝ) (p : ℕ) (hp : p.Prime) :
    atTop.liminf (fun (n : ℕ) ↦ n * padicNorm p n * distToNearestInt (n * α)) = 0
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
