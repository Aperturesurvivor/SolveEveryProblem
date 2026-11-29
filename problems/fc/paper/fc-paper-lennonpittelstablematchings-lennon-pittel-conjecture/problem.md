---
id: fc-paper-lennonpittelstablematchings-lennon-pittel-conjecture
title: "Lennon–Pittel conjecture on random stable matchings: LennonPittel.lennon_pittel_conjecture"
field: math
subfield: "combinatorics; probability"
kind: proof
task: prove-or-disprove
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/Paper/LennonPittelStableMatchings.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/LennonPittelStableMatchings.lean#L53
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: LennonPittel.lennon_pittel_conjecture
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Lennon–Pittel conjecture on random stable matchings: LennonPittel.lennon_pittel_conjecture

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Paper/LennonPittelStableMatchings.lean#L53), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The [Lennon–Pittel conjecture](https://doi.org/10.1017/S0963548308009607) states that for every
positive nonincreasing sequence $\varepsilon_n \to 0$, the probability that the number $S_n$ of
stable matchings is at least $\varepsilon_n \mathbb{E}[S_n]$ tends to one.

## Formal statement (from the source)

The authoritative statement is the declaration `LennonPittel.lennon_pittel_conjecture` in the source file above, which may use definitions and notation from that file.

```lean
theorem lennon_pittel_conjecture (ε : ℕ → ℝ) (hε_pos : ∀ n, 0 < ε n) (hε_antitone : Antitone ε)
    (hε_tendsto : Tendsto ε atTop (𝓝 0)) :
    Tendsto
      (fun n ↦
        (StableMarriage.uniformProfile n).toMeasure
          {p | (StableMarriage.numStableMatchings p : ℝ) ≥
            ε n * StableMarriage.expectedNumStableMatchings n})
      atTop (𝓝 1)
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
