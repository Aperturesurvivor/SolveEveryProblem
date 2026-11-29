---
id: fc-erdosproblems-erdos-596-variants-k4-k3-exceptional-iff
title: "Erdős Problem 596: Erdos596.erdos_596.variants.K4_K3_exceptional_iff"
field: math
subfield: "combinatorics"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/596.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/596.lean#L105
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos596.erdos_596.variants.K4_K3_exceptional_iff
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 596: Erdos596.erdos_596.variants.K4_K3_exceptional_iff

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/596.lean#L105), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Whether $(K_4, K_3)$ is Erdős–Hajnal exceptional is precisely the content of
Erdős Problem 595. The finite Ramsey property holds (Folkman 1970, Nešetřil–Rödl
[NeRo75]); the open part is whether every $K_4$-free graph is a countable union of
triangle-free graphs.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos596.erdos_596.variants.K4_K3_exceptional_iff` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_596.variants.K4_K3_exceptional_iff :
    IsErdosHajnalExceptional (completeGraph (Fin 4)) (completeGraph (Fin 3))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
