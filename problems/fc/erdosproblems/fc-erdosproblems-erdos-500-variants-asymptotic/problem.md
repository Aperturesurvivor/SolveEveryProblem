---
id: fc-erdosproblems-erdos-500-variants-asymptotic
title: "Erdős Problem 500: Erdos500.erdos_500.variants.asymptotic"
field: math
subfield: "combinatorics"
kind: proof
task: determine-value
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
citation: "FormalConjectures/ErdosProblems/500.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/500.lean#L112
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos500.erdos_500.variants.asymptotic
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 500: Erdos500.erdos_500.variants.asymptotic

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/500.lean#L112), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

The asymptotic form of the question: what is the Turán density
$$\pi(K_4^3)=\lim_{n\to\infty}\frac{\mathrm{ex}_3(n,K_4^3)}{\binom{n}{3}}?$$
By `erdos_500.variants.lower_bound`, $\pi(K_4^3)\geq\frac{5}{9}$.
Turán's conjecture says that $\pi(K_4^3)=\frac{5}{9}$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos500.erdos_500.variants.asymptotic` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_500.variants.asymptotic :
    Tendsto (fun n : ℕ ↦ (Hypergraph.cliqueExtremalNumber n 3 4 : ℝ) / (n.choose 3 : ℝ))
      atTop (𝓝 erdos_500.variants.asymptotic.answer)
```

## Success test

Determine the value. Replace the `sorry` in the answer definition `Erdos500.erdos_500.variants.asymptotic.answer` with an explicit value, and prove the statement with that definition. The value must be written out: a numeral, `some`/`none` of one, a rational or other explicit literal, or a formula built from these with ordinary arithmetic and standard named functions. It must not mention the set, function or predicate that the statement describes, and must not use `sSup`, `sInf`, `iSup`, `iInf`, `Classical.choose`, `Classical.epsilon`, `Nat.find` or a search run by `decide`. A value that is not a numeral counts only if all three verifiers agree that it is in closed form. Without this rule the statement could be closed by defining the answer as the quantity itself. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
