---
id: fc-oeis-38552-largesteven-lt-largestodd-negfunddisc
title: "Conjectures associated with A038552: OeisA38552.largestEven_lt_largestOdd_negFundDisc"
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
citation: "FormalConjectures/OEIS/38552.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/38552.lean#L131
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: OeisA38552.largestEven_lt_largestOdd_negFundDisc
license: "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (OEIS, CC BY-SA 4.0)"
---

# Conjectures associated with A038552: OeisA38552.largestEven_lt_largestOdd_negFundDisc

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/OEIS/38552.lean#L131), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Not copied: the description in the source quotes OEIS, whose text is CC BY-SA 4.0 (share-alike). Read it in the source file linked above, or at [OEIS](https://oeis.org/A038552).

## Formal statement (from the source)

The authoritative statement is the declaration `OeisA38552.largestEven_lt_largestOdd_negFundDisc` in the source file above, which may use definitions and notation from that file.

```lean
theorem largestEven_lt_largestOdd_negFundDisc {n k k' : ℕ} (hn : Even n)
    (hk : IsGreatest {m : ℕ | Odd m ∧ IsFundamentalDiscr (-m : ℤ) ∧
      classNumberOfDiscriminant (-m : ℤ) = n} k)
    (hk' : IsGreatest {m : ℕ | Even m ∧ IsFundamentalDiscr (-m : ℤ) ∧
      classNumberOfDiscriminant (-m : ℤ) = n} k') : k' < k
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
