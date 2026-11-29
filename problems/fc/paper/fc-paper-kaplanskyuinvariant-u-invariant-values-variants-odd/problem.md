---
id: fc-paper-kaplanskyuinvariant-u-invariant-values-variants-odd
title: "Kaplansky's problem on the values of the $u$-invariant: KaplanskyUInvariant.u_invariant_values.variants.odd"
field: math
subfield: "number theory; field theory"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/KaplanskyUInvariant.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/KaplanskyUInvariant.lean#L230
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: KaplanskyUInvariant.u_invariant_values.variants.odd
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Kaplansky's problem on the values of the $u$-invariant: KaplanskyUInvariant.u_invariant_values.variants.odd

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/KaplanskyUInvariant.lean#L230), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The expectation recorded in [MerkurjevParimala2025, §5.1]: every odd integer $\ge 9$ is a
$u$-invariant. By `u_invariant_values.variants.karpenko` this is open exactly for the integers
$2^r - 1$ and $2^r - 3$ with $r \ge 4$.

## Formal statement (from the source)

The authoritative statement is the declaration `KaplanskyUInvariant.u_invariant_values.variants.odd` in the source file above, which may use definitions and notation from that file.

```lean
theorem u_invariant_values.variants.odd :
    ∀ n, Odd n → 9 ≤ n → IsUInvariant n
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
