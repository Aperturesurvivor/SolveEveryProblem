---
id: fc-books-problem10-9-problem-10-9
title: "Bugeaud Collection of Conjectures and Open Questions: Mahler's Z-numbers: Bugeaud09.problem_10_9"
field: math
subfield: "number theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_9.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_9.lean#L44
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Bugeaud09.problem_10_9
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Bugeaud Collection of Conjectures and Open Questions: Mahler's Z-numbers: Bugeaud09.problem_10_9

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Books/BugeaudDistributionModuloOne/Problem10_9.lean#L44), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Problem 10.9. There are no real numbers $\xi$ such that $0 \le \{\xi (3/2)^n\} < 1/2$
for every positive integer $n$, i.e. no Z-number exists. Posed by Mahler [Mah68].

## Formal statement (from the source)

The authoritative statement is the declaration `Bugeaud09.problem_10_9` in the source file above, which may use definitions and notation from that file.

```lean
theorem problem_10_9 : type_of% Mahler32.mahler_conjecture
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
