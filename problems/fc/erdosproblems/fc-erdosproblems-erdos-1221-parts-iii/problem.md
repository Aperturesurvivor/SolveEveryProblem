---
id: fc-erdosproblems-erdos-1221-parts-iii
title: "Erdős Problem 1221: Erdos1221.erdos_1221.parts.iii"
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
citation: "FormalConjectures/ErdosProblems/1221.lean"
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1221.lean#L173
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: Erdos1221.erdos_1221.parts.iii
license: "Apache-2.0 (statement and description copied unchanged; Copyright 2025-2026 The Formal Conjectures Authors)"
---

# Erdős Problem 1221: Erdos1221.erdos_1221.parts.iii

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/1221.lean#L173), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description

Let $a=(a_1,\ldots,a_n)$ be points, ordered consecutively, around the circle (normalised to have
circumference $1$). Let
$$M_r(a)=\max_r \lvert a_{i+r}-a_i\rvert$$
and
$$m_r(a)=\min_r \lvert a_{i+r}-a_i\rvert,$$
where the indices are interpreted in a cyclic fashion and the distance is around the circle (in
other words, the maximum and minimum distance between $r$-consecutive points).

Let
$$\Lambda_r=\inf_a \limsup_n n M_r(a_1,\ldots,a_n),$$
$$\lambda_r = \sup_a \liminf_n nm_r(a_1,\ldots,a_n),$$
and
$$\mu_r=\inf_a \limsup_n \frac{M_r(a)}{m_r(a)},$$
where the outer $\inf/\sup$ is over all infinite sequences $a=(a_1,\ldots)$.

Is it true that $r(\Lambda_r-1)$, $r(1-\lambda_r)$, and $r(\mu_r-1)$ tend to infinity as
$r\to \infty$?

This is the third part. The quantity $\mu_r$ needs no normalisation, and the third part asks
whether $r(\mu_r-1)\to\infty$, that is, whether $\mu_r>1+K/r$ for every $K$ and all large $r$.

## Formal statement (from the source)

The authoritative statement is the declaration `Erdos1221.erdos_1221.parts.iii` in the source file above, which may use definitions and notation from that file.

```lean
theorem erdos_1221.parts.iii :
    ∀ K : ℝ, ∀ᶠ r : ℕ in atTop, ENNReal.ofReal (1 + K / (r : ℝ)) < mu r
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] The success test cannot be met trivially (for a value question, the answer rule above holds).
- [ ] No lab needed (always true for this kind).
