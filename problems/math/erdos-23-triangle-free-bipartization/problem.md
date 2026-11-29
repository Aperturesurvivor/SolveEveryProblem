---
id: erdos-23-triangle-free-bipartization
title: "Erdős #23: make triangle-free graphs bipartite by deleting n^2 edges"
field: math
subfield: "extremal graph theory"
kind: proof
checker: "Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/23.lean theorem erdos_23; a counterexample needs only a pinned graph checker (triangle-free + exact max-cut via ILP/SAT certificate)"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Erdős Problems #23 (T. Bloom); Balogh-Clemen-Lidický 2021 (1.064n^2); formal-conjectures erdos_23"
source_url: https://www.erdosproblems.com/23
source_urls: "https://www.erdosproblems.com/23"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős #23: make triangle-free graphs bipartite by deleting n^2 edges

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Can every triangle-free graph on 5n vertices be made bipartite by deleting at most n^2 edges?

## Why it is open

Page lists it open (falsifiable), last edited 18 Jan 2026, no claimed solutions; best bound 1.064n^2 (BCL 2021). teorth/erdosproblems status DB (Nov 2026 pull) still 'falsifiable'. Searched erdosproblems.com, the status DB and FC.

Source: Erdős Problems #23 (T. Bloom); Balogh-Clemen-Lidický 2021 (1.064n^2); formal-conjectures erdos_23 (https://www.erdosproblems.com/23)

## Checker

Kind: `proof`. Lean 4 + Mathlib against formal-conjectures @9097e2f9 (local clone) ErdosProblems/23.lean theorem erdos_23; a counterexample needs only a pinned graph checker (triangle-free + exact max-cut via ILP/SAT certificate)

## Success test

Either a Lean proof of erdos_23 (or its negation) that compiles against the pinned FC statement with no sorry, or an explicit triangle-free graph on 5n vertices plus a DRAT/ILP certificate that every bipartite subgraph misses more than n^2 edges.

## Why no lab is needed

Pure combinatorics: flag-algebra SDPs, exhaustive search over small triangle-free graphs (McKay's lists) and proof search all run on CPUs/GPUs.

## Notes

Partial tiers: improve the 1.064 constant via a rationally certified flag-algebra bound; verify the statement for all triangle-free graphs on 5n vertices for a new n (n=3 is 15 vertices, feasible with nauty).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
