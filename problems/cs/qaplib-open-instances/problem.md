---
id: qaplib-open-instances
title: "Close open QAPLIB instances"
field: cs
subfield: "optimization / quadratic assignment"
kind: construction
checker: "Pinned objective evaluator for permutations; lower bounds need a reproducible bound computation (no standard certificate format)"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "QAPLIB (Polytechnique Montreal mirror), instance and news pages"
source_url: https://qaplib.mgi.polymtl.ca/
source_urls: "https://qaplib.mgi.polymtl.ca/ ; https://qaplib.mgi.polymtl.ca/news.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Close open QAPLIB instances

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve best known solutions or lower bounds, or prove optimality, for QAPLIB instances not yet solved (e.g. tai40a, tai50a, sko42 to sko100f, tho40, wil100).

## Why it is open

Site (last updated 27 May 2018) lists 32 instances without OPT, e.g. tai30a 6.12% gap, tai100a 15.16%, sko42 3.04%, wil100 1.50%. A 2021 paper (arXiv 2101.09629, not opened) reports solving tai35b and tai40b, so the site lags.

Source: QAPLIB (Polytechnique Montreal mirror), instance and news pages (https://qaplib.mgi.polymtl.ca/ ; https://qaplib.mgi.polymtl.ca/news.html)

## Checker

Kind: `construction`. Pinned objective evaluator for permutations; lower bounds need a reproducible bound computation (no standard certificate format)

## Success test

A permutation beating the listed best value (pinned evaluator), or a reproducible branch-and-bound run proving optimality with released logs.

## Why no lab is needed

Public instances and compute only.

## Notes

Check recent literature first since the site is stale.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
