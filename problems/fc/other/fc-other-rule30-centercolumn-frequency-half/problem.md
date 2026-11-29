---
id: fc-other-rule30-centercolumn-frequency-half
title: "The Rule 30 Prize Problems: Rule30.centerColumn_frequency_half"
field: math
subfield: "dynamical systems; computer science"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Other/Rule30.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/Rule30.lean#L90
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Rule30.centerColumn_frequency_half
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# The Rule 30 Prize Problems: Rule30.centerColumn_frequency_half

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Other/Rule30.lean#L90), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**Rule 30 Prize, Problem 2 (equal frequency).** Each color occurs on average equally often
in the center column: the set of times at which it is black has natural density $1/2$. This is
Wolfram's phrasing that the discrete limit of $\mathrm{Total}[c[t]]/t$ as $t \to \infty$ is
$1/2$.

## Formal statement (from the source)

The authoritative statement is the declaration `Rule30.centerColumn_frequency_half` in the source file above, which may use definitions and notation from that file.

```lean
theorem centerColumn_frequency_half :
    {t : ℕ | centerColumn t}.HasDensity (1 / 2)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
