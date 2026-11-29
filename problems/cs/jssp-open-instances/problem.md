---
id: jssp-open-instances
title: "Close open job-shop benchmark instances"
field: cs
subfield: "optimization / scheduling"
kind: construction
checker: "Pinned schedule checker for upper bounds; lower bounds by reproducible CP solver run (no standard certificate)"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "JSPLIB benchmark table (scheduleopt.github.io); Coupvent des Graviers et al., Updating Lower and Upper Bounds for the JSSP Test Instances (arXiv 2504.16106)"
source_url: https://scheduleopt.github.io/benchmarks/jsplib/
source_urls: "https://scheduleopt.github.io/benchmarks/jsplib/ ; https://arxiv.org/abs/2504.16106"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Close open job-shop benchmark instances

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Prove optimal makespan or improve bounds for open job-shop instances (12 Taillard, 45 DMU, 3 SWV).

## Why it is open

Table (read Nov 2026) lists 86 open instances, e.g. ta41 1926/2005, ta50 1848/1923, with 2026 improvements (LLG2026). The April 2025 paper closed ta33 and improved ta26/ta45.

Source: JSPLIB benchmark table (scheduleopt.github.io); Coupvent des Graviers et al., Updating Lower and Upper Bounds for the JSSP Test Instances (arXiv 2504.16106) (https://scheduleopt.github.io/benchmarks/jsplib/ ; https://arxiv.org/abs/2504.16106)

## Checker

Kind: `construction`. Pinned schedule checker for upper bounds; lower bounds by reproducible CP solver run (no standard certificate)

## Success test

A feasible schedule with makespan below the listed UB (pinned checker), or a reproducible solver proof matching LB to UB.

## Why no lab is needed

Public instances and solvers.

## Notes

(none)

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
