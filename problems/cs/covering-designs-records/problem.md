---
id: covering-designs-records
title: "Improve covering design records"
field: cs
subfield: "combinatorial design"
kind: construction
checker: "Pinned verifier script (checks every t-subset is covered)"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "D. Gordon, La Jolla Covering Repository (Zenodo snapshot, Mar 2024)"
source_url: https://zenodo.org/records/10779737
source_urls: "https://zenodo.org/records/10779737 ; https://ljcr.dmgordon.org/cover.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Improve covering design records

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find smaller (v,k,t) covering designs than the records in the La Jolla Covering Repository, or prove exact covering numbers C(v,k,t).

## Why it is open

Repository holds best-known designs for v<100, k<=25, t<=8, all upper bounds unless proven; a 2026 preprint proved C(12,6,4)=41 (search snippet), so exact values are still being settled. The old page says it moved to a new version.

Source: D. Gordon, La Jolla Covering Repository (Zenodo snapshot, Mar 2024) (https://zenodo.org/records/10779737 ; https://ljcr.dmgordon.org/cover.html)

## Checker

Kind: `construction`. Pinned verifier script (checks every t-subset is covered)

## Success test

A set of k-subsets of {1..v} covering all t-subsets with fewer blocks than the current record, checked by a pinned script; or a certified proof of an exact value.

## Why no lab is needed

Search only.

## Notes

Find the successor repository URL before submitting.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
