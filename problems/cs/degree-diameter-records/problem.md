---
id: degree-diameter-records
title: "Larger graphs for the degree-diameter problem"
field: cs
subfield: "graph theory / network design"
kind: construction
checker: "Pinned verifier script (computes max degree and diameter by BFS)"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Wikipedia, Table of the largest known graphs of a given diameter and maximal degree"
source_url: https://en.wikipedia.org/wiki/Table_of_the_largest_known_graphs_of_a_given_diameter_and_maximal_degree
source_urls: "https://en.wikipedia.org/wiki/Table_of_the_largest_known_graphs_of_a_given_diameter_and_maximal_degree"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Larger graphs for the degree-diameter problem

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a graph with maximum degree D and diameter K with more vertices than the best known in the degree-diameter table.

## Why it is open

Table as of 14 Oct 2026, with many 2026 records credited to people using Claude, OpenAI models or agent tools. Most entries are far below the Moore bound, e.g. degree 3 diameter 7: 200 vs 382.

Source: Wikipedia, Table of the largest known graphs of a given diameter and maximal degree (https://en.wikipedia.org/wiki/Table_of_the_largest_known_graphs_of_a_given_diameter_and_maximal_degree)

## Checker

Kind: `construction`. Pinned verifier script (computes max degree and diameter by BFS)

## Success test

An adjacency list with max degree D, diameter K and more vertices than the current table entry, checked by a pinned script.

## Why no lab is needed

Search only.

## Notes

Proved agent-tractable in 2026.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
