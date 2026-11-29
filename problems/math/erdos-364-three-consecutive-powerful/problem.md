---
id: erdos-364-three-consecutive-powerful
title: "Erdős #364: three consecutive powerful numbers"
field: math
subfield: "number theory"
kind: construction
checker: "pinned factorization checker for an example; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/364.lean theorem erdos_364 for a proof of nonexistence"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Erdős Problems #364; Mollin-Walsh 1986; Chan 2025 and Sh25 (special cube-centred cases ruled out)"
source_url: https://www.erdosproblems.com/364
source_urls: "https://www.erdosproblems.com/364"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős #364: three consecutive powerful numbers

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Are there three consecutive positive integers that are all powerful (every prime factor appears at least squared)?

## Why it is open

Open (verifiable) per page last edited 13 Apr 2026; OEIS A076445 search reports none below 7.38e28; most recent partial results are two 2025 papers on special forms.

Source: Erdős Problems #364; Mollin-Walsh 1986; Chan 2025 and Sh25 (special cube-centred cases ruled out) (https://www.erdosproblems.com/364)

## Checker

Kind: `construction`. pinned factorization checker for an example; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/364.lean theorem erdos_364 for a proof of nonexistence

## Success test

An explicit n with n, n+1, n+2 all powerful, with factorizations checked by a pinned primality-certificate verifier; or a Lean proof that none exist.

## Why no lab is needed

Search via Pell-type families and factorization is pure compute; proofs of special cases are formal.

## Notes

Believed none exist (abc implies finitely many). Partial tier: rule out a new infinite parametric family with a Lean-checked proof.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
