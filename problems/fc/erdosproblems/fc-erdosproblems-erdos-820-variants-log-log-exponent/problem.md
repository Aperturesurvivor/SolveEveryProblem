---
id: fc-erdosproblems-erdos-820-variants-log-log-exponent
title: "Erdős Problem 820: Erdos820.erdos_820.variants.log_log_exponent"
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
citation: "FormalConjectures/ErdosProblems/820.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/820.lean#L142
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos820.erdos_820.variants.log_log_exponent
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 820: Erdos820.erdos_820.variants.log_log_exponent

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/820.lean#L142), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Is it true that there exists some constant $c > 0$ such that, for all $\epsilon > 0$,
$$
H(n) > \exp\left(n^{(c-\epsilon)/\log\log n}\right)
$$
for infinitely many $n$ and
$$
H(n) < \exp\left(n^{(c+\epsilon)/\log\log n}\right)
$$
for all large enough $n$?

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos820.erdos_820.variants.log_log_exponent` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_820.variants.log_log_exponent :
    ∃ c > (0 : ℝ), ∀ ε > (0 : ℝ),
      (∃ᶠ n : ℕ in atTop,
        Real.exp ((n : ℝ) ^ ((c - ε) / Real.log (Real.log (n : ℝ)))) < (H n : ℝ)) ∧
      ∀ᶠ n : ℕ in atTop,
        (H n : ℝ) < Real.exp ((n : ℝ) ^ ((c + ε) / Real.log (Real.log (n : ℝ))))
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
