---
id: fc-wikipedia-infinite-iswallsunsunprime-of-disc-eq
title: "Infinitude of Wall–Sun–Sun primes"
field: math
subfield: "number theory"
kind: proof
checker: "Lean 4 + Mathlib at the formal-conjectures pin (leanprover/lean4:v4.33.1)"
status: unvetted
review: pending
difficulty: unrated
agent_progress: unrated
source: google-deepmind/formal-conjectures
source_url: https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/WallSunSun.lean#L213
source_commit: 9097e2f90e66d2f6244209cb1c07f7120d17ec53
declaration: infinite_isWallSunSunPrime_of_disc_eq
license: Apache-2.0 (statement and description copied unchanged; Copyright The Formal Conjectures Authors)
---

# Infinitude of Wall–Sun–Sun primes

Imported from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/Wikipedia/WallSunSun.lean#L213), where it is tagged `research open`. Not yet vetted here: it may since have been solved, and its formal statement has not been reviewed against its description on this board.

## Description (from the source)

Let $K$ be a real quadratic field of discriminant $D$ and let $\varepsilon$ be a fundamental unit
of $K$. Following [EJ10, Remark 2.2.8], an odd prime $p \nmid D$ is a Wall–Sun–Sun prime for $K$
if, in $\mathcal{O}_K$, $\varepsilon^{p-1} \equiv 1 \pmod{p^2}$ when
$\left(\tfrac{D}{p}\right) = 1$, and $\varepsilon^{2p+2} \equiv 1 \pmod{p^2}$ when
$\left(\tfrac{D}{p}\right) = -1$. Both exponents are even, so the condition does not depend on the
choice of $\varepsilon$, and it is equivalent to asking the same congruence for every unit of $K$.
For $K = \mathbb{Q}(\sqrt{5})$ and $\varepsilon = \frac{1 + \sqrt{5}}{2}$ these are the classical
Wall–Sun–Sun primes other than $2$ and $5$ [EJ10, Proposition 2.2.6].

It is conjectured that for every fundamental discriminant $D \neq 1$ there are infinitely many
Wall–Sun–Sun primes with discriminant $D$ (Wikipedia; [EJ10, §4.1] gives the heuristic for
$\mathbb{Q}(\sqrt{5})$). It is stated here for $D > 0$ only. Wikipedia's sentence also covers
$D < 0$, but [EJ10] gives the definition above only for real quadratic fields, and its literal
extension to imaginary quadratic fields is degenerate: there every unit is a root of unity of
order dividing $4$ or $6$, and that order divides the relevant exponent $p - 1$ or $2p + 2$ for
every odd prime $p \nmid D$.

## Formal statement (from the source)

The authoritative statement is the declaration `infinite_isWallSunSunPrime_of_disc_eq` in the source file above, which may use definitions and notation from that file.

```lean
theorem infinite_isWallSunSunPrime_of_disc_eq {K : Type*} [Field K] [NumberField K]
    [IsQuadraticExtension ℚ K] [IsTotallyReal K] {D : ℤ} (hD : discr K = D) :
    {p : ℕ | p.Prime ∧ Odd p ∧ ¬ (p : ℤ) ∣ D ∧ ∀ ε : (𝓞 K)ˣ,
      (p : 𝓞 K) ^ 2 ∣ (ε : 𝓞 K) ^ (if J(D | p) = 1 then p - 1 else 2 * p + 2) - 1}.Infinite
```

## Success test

Prove the statement, or prove its negation. The proof must compile against the source file at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` with toolchain `leanprover/lean4:v4.33.1`, contain no `sorry`, and use no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. `native_decide` is not allowed. Three verifiers, each on a different model, must each check it (see `docs/build-brief.md` §6).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search).
- [ ] The formal statement says what the description says (meaning review, three reviewers on different models).
- [ ] No lab needed (always true for this kind).
