---
id: steinlib-puc-open
title: "Solve open SteinLib PUC Steiner tree instances"
field: cs
subfield: "optimization / Steiner trees"
kind: construction
checker: "Pinned Steiner tree checker for upper bounds; optimality by reproducible exact solver run"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Feng et al., FrontierCO (ICLR 2026, arXiv 2505.16952); SteinLib"
source_url: https://arxiv.org/pdf/2505.16952
source_urls: "https://arxiv.org/pdf/2505.16952 ; https://steinlib.zib.de/steinlib.php"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Solve open SteinLib PUC Steiner tree instances

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Prove optima or improve best solutions for SteinLib PUC Steiner tree instances.

## Why it is open

FrontierCO (v3 Mar 2026) says most of its 50 PUC instances cannot be solved in an hour by SCIP-Jack and lack known optima. SteinLib's last news is a March 2015 PUC results update.

Source: Feng et al., FrontierCO (ICLR 2026, arXiv 2505.16952); SteinLib (https://arxiv.org/pdf/2505.16952 ; https://steinlib.zib.de/steinlib.php)

## Checker

Kind: `construction`. Pinned Steiner tree checker for upper bounds; optimality by reproducible exact solver run

## Success test

A Steiner tree with weight below the best known for an open PUC instance (pinned checker), or a reproducible optimality proof.

## Why no lab is needed

Public instances and solvers.

## Notes

I did not open a per-instance open list.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
