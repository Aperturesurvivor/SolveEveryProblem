---
id: sunflower-free-capacity
title: "Erdős-Szemerédi 3-sunflower-free capacity"
field: math
subfield: "extremal set theory"
kind: construction
checker: "pinned verifier script (exhaustive sunflower-free check of the base family plus exact transfer-matrix Perron root); Lean for the gluing lemma"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Optimization Constants in Mathematics #49; Naslund-Sawin 2017 (upper); 2026 constructions (IRSI, Claude-assisted, Sylla, Koshta, Tilley)"
source_url: https://teorth.github.io/optimizationproblems/constants/49a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/49a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Erdős-Szemerédi 3-sunflower-free capacity

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve the lower bound 1.567866388 (or upper bound 1.8899) on lim f(n)^(1/n), where f(n) is the largest 3-sunflower-free family of subsets of [n].

## Why it is open

Lower bound improved about eight times in Oct-Nov 2026 (latest 20 Nov 2026, Tilley, starred); upper bound unchanged since 2017.

Source: Optimization Constants in Mathematics #49; Naslund-Sawin 2017 (upper); 2026 constructions (IRSI, Claude-assisted, Sylla, Koshta, Tilley) (https://teorth.github.io/optimizationproblems/constants/49a.html)

## Checker

Kind: `construction`. pinned verifier script (exhaustive sunflower-free check of the base family plus exact transfer-matrix Perron root); Lean for the gluing lemma

## Success test

An explicit base family plus gluing scheme giving a certified growth rate above the current record, rechecked by an independent checker.

## Why no lab is needed

Finite family search and exact counting are pure compute.

## Notes

Asterisked rows await independent replay; a replay is a curation tier.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
