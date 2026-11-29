---
id: erdos-647-divisor-max
title: "Erdős-Selfridge #647: max of m + tau(m)"
field: math
subfield: "number theory"
kind: construction
checker: "pinned verifier script (exact divisor counts) or Lean 4 + Mathlib decide against formal-conjectures @9097e2f9 (local clone) ErdosProblems/647.lean theorem erdos_647"
status: unvetted
review: pending
difficulty: 3
agent_progress: low
source: curated
citation: "Erdős Problems #647 (Erdős-Selfridge; £25 prize)"
source_url: https://www.erdosproblems.com/647
source_urls: "https://www.erdosproblems.com/647"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős-Selfridge #647: max of m + tau(m)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Is there an n > 24 with max over m < n of (m + tau(m)) at most n + 2, where tau counts divisors?

## Why it is open

Open per page last edited 7 Apr 2026; no partial or complete solutions claimed; status DB 'verifiable'. Searched the page and DB.

Source: Erdős Problems #647 (Erdős-Selfridge; £25 prize) (https://www.erdosproblems.com/647)

## Checker

Kind: `construction`. pinned verifier script (exact divisor counts) or Lean 4 + Mathlib decide against formal-conjectures @9097e2f9 (local clone) ErdosProblems/647.lean theorem erdos_647

## Success test

An explicit n > 24 together with a checker run (or Lean proof by computation) showing m + tau(m) <= n + 2 for all m < n.

## Why no lab is needed

Finite number-theoretic search; heuristics from Hypothesis H point to where to look.

## Notes

A search to a published bound with reproducible code is a benchmark result, not a solve.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
