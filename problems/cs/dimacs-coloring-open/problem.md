---
id: dimacs-coloring-open
title: "Chromatic numbers of open DIMACS benchmark graphs"
field: cs
subfield: "graph colouring"
kind: construction
checker: "Pinned colouring checker; lower bounds need a DRAT-certified UNSAT proof or a checked clique/LP certificate"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "D. Porumbel, DIMACS Graphs: Benchmark Instances and Best Upper Bounds; Moalic and Gondran, Variations on Memetic Algorithms for Graph Coloring Problems (arXiv 1401.2184)"
source_url: https://cedric.cnam.fr/~porumbed/graphs/
source_urls: "https://cedric.cnam.fr/~porumbed/graphs/ ; https://arxiv.org/abs/1401.2184v1"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Chromatic numbers of open DIMACS benchmark graphs

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve colourings or prove chromatic numbers for DIMACS graphs with unknown chromatic number, such as DSJC500.5 (best 47) and DSJC1000.5 (best 82).

## Why it is open

Porumbel's table marks chromatic number unknown for DSJC250.5, DSJC500.5, DSJC1000.5, C2000.5, latin_square_10. HEAD (2014) gave 47 and 82 colourings; a 2019 paper still lists them as best. No better colouring found in my searches.

Source: D. Porumbel, DIMACS Graphs: Benchmark Instances and Best Upper Bounds; Moalic and Gondran, Variations on Memetic Algorithms for Graph Coloring Problems (arXiv 1401.2184) (https://cedric.cnam.fr/~porumbed/graphs/ ; https://arxiv.org/abs/1401.2184v1)

## Checker

Kind: `construction`. Pinned colouring checker; lower bounds need a DRAT-certified UNSAT proof or a checked clique/LP certificate

## Success test

A proper colouring of a listed graph with fewer colours than the best known (pinned checker), or a certified proof that k colours do not suffice for a new k.

## Why no lab is needed

Public instances only.

## Notes

Porumbel's page dates from 2011, so confirm current records first.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
