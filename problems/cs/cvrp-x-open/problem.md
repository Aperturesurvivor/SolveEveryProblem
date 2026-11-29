---
id: cvrp-x-open
title: "Prove optimality for the 39 open CVRPLIB X instances"
field: cs
subfield: "optimization / vehicle routing"
kind: construction
checker: "Pinned CVRP solution checker for upper bounds; optimality by reproducible exact solver with logs"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Uchoa et al., The XL Instances for the CVRP (arXiv 2601.11467); CVRP Challenge for Exact Methods"
source_url: https://arxiv.org/html/2601.11467v1
source_urls: "https://arxiv.org/html/2601.11467v1 ; https://galgos.inf.puc-rio.br/cvrplib/en/exactChallenge"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Prove optimality for the 39 open CVRPLIB X instances

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Prove optimal solutions (or find better ones) for the 39 of 100 Uchoa X instances still without proven optima.

## Why it is open

Jan 2026 paper: 61 of 100 X instances proven optimal; last BKS improvement June 2021. The exact-methods prize page (2014) is still posted with no award.

Source: Uchoa et al., The XL Instances for the CVRP (arXiv 2601.11467); CVRP Challenge for Exact Methods (https://arxiv.org/html/2601.11467v1 ; https://galgos.inf.puc-rio.br/cvrplib/en/exactChallenge)

## Checker

Kind: `construction`. Pinned CVRP solution checker for upper bounds; optimality by reproducible exact solver with logs

## Success test

A route set better than the BKS (pinned checker), or a citable, reproducible proof of optimality for an open instance.

## Why no lab is needed

Public instances and compute only.

## Notes

XL set (1k-10k customers) is a heuristic-only sibling.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
