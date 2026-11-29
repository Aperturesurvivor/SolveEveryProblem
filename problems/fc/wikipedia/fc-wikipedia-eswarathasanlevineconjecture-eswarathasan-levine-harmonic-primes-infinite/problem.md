---
id: fc-wikipedia-eswarathasanlevineconjecture-eswarathasan-levine-harmonic-primes-infinite
title: "Eswarathasan–Levine conjectures on harmonic numerators: EswarathasanLevineConjecture.eswarathasan_levine_harmonic_primes_infinite"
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
citation: "FormalConjectures/Wikipedia/EswarathasanLevineConjecture.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EswarathasanLevineConjecture.lean#L97
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: EswarathasanLevineConjecture.eswarathasan_levine_harmonic_primes_infinite
license: "Apache-2.0 (Lean statement only; Copyright 2025-2026 The Formal Conjectures Authors). Description not copied (may quote Wikipedia, CC BY-SA 4.0)"
---

# Eswarathasan–Levine conjectures on harmonic numerators: EswarathasanLevineConjecture.eswarathasan_levine_harmonic_primes_infinite

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/EswarathasanLevineConjecture.lean#L97), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Not copied: the description in the source may quote Wikipedia, whose text is CC BY-SA 4.0 (share-alike). Read it in the source file linked above, which also names the Wikipedia article.

## Formal statement (from the source)

The authoritative statement is the declaration `EswarathasanLevineConjecture.eswarathasan_levine_harmonic_primes_infinite` in the source file above, which may use definitions and notation from that file.

```lean
theorem eswarathasan_levine_harmonic_primes_infinite :
    {p : ℕ | IsHarmonicPrime p}.Infinite
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
