---
id: fc-paper-kaplanskyuinvariant-u-invariant-values
title: "Kaplansky's problem on the values of the $u$-invariant: KaplanskyUInvariant.u_invariant_values"
field: math
subfield: "number theory; field theory"
kind: proof
task: determine-value
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/KaplanskyUInvariant.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/KaplanskyUInvariant.lean#L136
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: KaplanskyUInvariant.u_invariant_values
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Kaplansky's problem on the values of the $u$-invariant: KaplanskyUInvariant.u_invariant_values

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/KaplanskyUInvariant.lean#L136), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

**The values of the $u$-invariant**, stated as in [MerkurjevParimala2025, §5.1]: which integers
are $u$-invariants of fields (of characteristic not $2$)? The question goes back to
[Kaplansky1953], who conjectured that only powers of $2$ occur
(`u_invariant_values.variants.kaplansky_conjecture`). Every positive even integer is a
$u$-invariant (`u_invariant_values.variants.even`), $3$, $5$ and $7$ are not
(`u_invariant_values.variants.not_three`, `u_invariant_values.variants.not_five`,
`u_invariant_values.variants.not_seven`), and it is expected that every odd integer $\ge 9$ is
(`u_invariant_values.variants.odd`). Granting the preprint [Karpenko2026]
(`u_invariant_values.variants.karpenko`), the answer is known for every $n$ except $n = 2^r - 1$
and $n = 2^r - 3$ with $r \ge 4$.

## Formal statement (from the source)

The authoritative statement is the declaration `KaplanskyUInvariant.u_invariant_values` in the source file above, which may use definitions and notation from that file.

```lean
theorem u_invariant_values :
    ∀ n, n ∈ u_invariant_values.answer ↔ IsUInvariant n
```

## Success test

Determine the value. Replace the `sorry` in the answer definition `KaplanskyUInvariant.u_invariant_values.answer` with an explicit value, and prove the statement with that definition. The value must be written out: a numeral, `some`/`none` of one, a rational or other explicit literal, or a formula built from these with ordinary arithmetic and standard named functions. It must not mention the set, function or predicate that the statement describes, and must not use `sSup`, `sInf`, `iSup`, `iInf`, `Classical.choose`, `Classical.epsilon`, `Nat.find` or a search run by `decide`. A value that is not a numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement could be closed by defining the answer as the quantity itself. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
