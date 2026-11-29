---
id: fc-wikipedia-smallcohenmacaulaymodules-exists-issmallcohenmacaulay
title: "The small Cohen-Macaulay modules conjecture"
field: math
subfield: "commutative algebra"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SmallCohenMacaulayModules.lean#L115
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: exists_isSmallCohenMacaulay
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# The small Cohen-Macaulay modules conjecture

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/SmallCohenMacaulayModules.lean#L115), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

**The small Cohen-Macaulay modules conjecture.** If $R$ is a complete Noetherian local ring, then
there is a finitely generated $R$-module $M \ne 0$ such that some system of parameters of $R$ is
a regular sequence on $M$.

Hochster stated the conjecture for complete local domains [Ho17, Conjecture 2.1]. The two forms
are equivalent: for a minimal prime $P$ of $R$ with $\dim R/P = \dim R$, a small Cohen-Macaulay
module over the complete local domain $R/P$ is one over $R$. In the 2000s Hochster conjectured
the opposite, that some complete local domain has no small Cohen-Macaulay module
[Ho17, Conjecture 2.2], so this statement may well be false.

## Formal statement (from the source)

The authoritative statement is the declaration `exists_isSmallCohenMacaulay` in the source file above, which may use definitions and notation from that file.

```lean
theorem exists_isSmallCohenMacaulay [IsAdicComplete (maximalIdeal R) R] :
    ∃ (M : Type u) (_ : AddCommGroup M) (_ : Module R M), IsSmallCohenMacaulay R M
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
