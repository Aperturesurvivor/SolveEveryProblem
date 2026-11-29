---
id: fc-wikipedia-chebyshevbias-rubinstein-sarnak-unconditional-chebyshev-bias
title: "Chebyshev's bias"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ChebyshevBias.lean#L95
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: rubinstein_sarnak_unconditional_chebyshev_bias
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Chebyshev's bias

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/ChebyshevBias.lean#L95), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Unconditional Rubinstein–Sarnak Chebyshev bias conjecture modulo $4$ (obtained by removing GRH
and the linear independence hypothesis LI from Rubinstein and Sarnak's conditional theorem): the
set of $n \in \mathbb{N}$ satisfying $\pi(n; 4, 3) > \pi(n; 4, 1)$ admits a logarithmic density
$\delta \in (1/2, 1)$.

## Formal statement (from the source)

The authoritative statement is the declaration `rubinstein_sarnak_unconditional_chebyshev_bias` in the source file above, which may use definitions and notation from that file.

```lean
theorem rubinstein_sarnak_unconditional_chebyshev_bias :
    ∃ δ : ℝ, (1 : ℝ) / 2 < δ ∧ δ < 1 ∧ Set.HasLogDensity chebyshevModFourLeadSet δ
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
