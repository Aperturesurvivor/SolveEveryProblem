---
id: erdos-128-dense-sets-force-triangle
title: "Erdős-Rousseau #128: dense halves force a triangle (constant 1/50)"
field: math
subfield: "extremal graph theory"
kind: proof
checker: "rational flag-algebra SDP certificate checked by a pinned exact-arithmetic verifier; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/128.lean theorem erdos_128 for the full result"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Erdős Problems #128; Razborov 2022 (true with 27/1024 in place of 1/50); Keevash-Sudakov 2006"
source_url: https://www.erdosproblems.com/128
source_urls: "https://www.erdosproblems.com/128"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős-Rousseau #128: dense halves force a triangle (constant 1/50)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

If every induced subgraph on at least n/2 vertices of an n-vertex graph G has more than n^2/50 edges, must G contain a triangle?

## Why it is open

Open ($250), page last edited 31 Oct 2025; best constant 27/1024 (Razborov 2022); no newer result found on the page or in the status DB.

Source: Erdős Problems #128; Razborov 2022 (true with 27/1024 in place of 1/50); Keevash-Sudakov 2006 (https://www.erdosproblems.com/128)

## Checker

Kind: `proof`. rational flag-algebra SDP certificate checked by a pinned exact-arithmetic verifier; Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/128.lean theorem erdos_128 for the full result

## Success test

A proof that the statement holds with a constant c < 27/1024 (closer to 1/50), backed by a rounded rational SDP certificate that an independent exact checker accepts; or a finite counterexample graph at 1/50.

## Why no lab is needed

Flag-algebra SDPs and certificate rounding are pure compute.

## Notes

Tier 1: any certified improvement of 27/1024. Tier 2: the full 1/50 statement.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
