---
id: bb-2-5-holdouts
title: "Resolve BB(2,5) holdouts"
field: cs
subfield: "computability / busy beaver"
kind: proof
checker: "Rocq (Coq) decider proofs as in the bbchallenge development; pinned simulator for halting machines"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Busy Beaver Challenge wiki, TMBR July 2026 newsletter"
source_url: https://wiki.bbchallenge.org/wiki/TMBR:_July_2026
source_urls: "https://wiki.bbchallenge.org/wiki/TMBR:_July_2026"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Resolve BB(2,5) holdouts

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Decide, with machine-checked proofs, the remaining holdout machines for the 2-state 5-symbol busy beaver problem.

## Why it is open

July 2026 newsletter reports a BB(2,5) holdout simulated to halting on 30 July 2026, so the list is still being worked on; BB(2,5) contains the Hydra cryptid (Collatz-like), so a full solve is not expected. Searched bbchallenge wiki and newsletters.

Source: Busy Beaver Challenge wiki, TMBR July 2026 newsletter (https://wiki.bbchallenge.org/wiki/TMBR:_July_2026)

## Checker

Kind: `proof`. Rocq (Coq) decider proofs as in the bbchallenge development; pinned simulator for halting machines

## Success test

Rocq proof (or accepted decider certificate) that a listed BB(2,5) holdout halts or not; passes if it checks and the machine leaves the public holdout list.

## Why no lab is needed

Pure computation.

## Notes

I did not open a current BB(2,5) holdout count; check the wiki before starting.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
