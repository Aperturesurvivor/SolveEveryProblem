---
id: miplib-open-instances
title: "Solve or improve open MIPLIB 2017 instances"
field: cs
subfield: "optimization / integer programming"
kind: construction
checker: "Pinned MIP solution checker (MIPLIB's solution checker on the .mps file); optimality needs a VIPR certificate for exact verification"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "MIPLIB 2017 site (ZIB); Local-MIP records page"
source_url: https://miplib.zib.de
source_urls: "https://miplib.zib.de ; https://local-mip.github.io/miplib-records"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Solve or improve open MIPLIB 2017 instances

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find better feasible solutions or prove optimality for instances marked open in MIPLIB 2017.

## Why it is open

MIPLIB news: solufile 37 on 24 Sep 2026 added 51 better incumbents and reclassified instances, so the open set is live and moving. Local-MIP (AIJ 2025) set new bests on 10 open instances (e.g. sorrell7 -197, scpm1 544).

Source: MIPLIB 2017 site (ZIB); Local-MIP records page (https://miplib.zib.de ; https://local-mip.github.io/miplib-records)

## Checker

Kind: `construction`. Pinned MIP solution checker (MIPLIB's solution checker on the .mps file); optimality needs a VIPR certificate for exact verification

## Success test

A solution file for an open instance with better objective than the site's current incumbent, accepted by the pinned checker; or a VIPR-certified optimality proof.

## Why no lab is needed

Public instances, solvers and compute only.

## Notes

Tier ladder: better incumbent; improved dual bound; closed instance.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
