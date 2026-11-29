---
id: antihydra-halting
title: "Does the Antihydra Turing machine halt?"
field: cs
subfield: "computability / busy beaver"
kind: proof
checker: "Rocq (Coq) or Lean 4 proof of non-halting; halting would be shown by a pinned simulator run"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Busy Beaver Challenge wiki, Antihydra page"
source_url: https://wiki.bbchallenge.org/wiki/Antihydra
source_urls: "https://wiki.bbchallenge.org/wiki/Antihydra"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Does the Antihydra Turing machine halt?

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Decide whether the 6-state cryptid Antihydra (1RB1RA_0LC1LE_1LD1LC_1LA0LB_1LF1RE_---0RA) halts, equivalent to a Collatz-like question about iterating n -> floor(3n/2)+2.

## Why it is open

Wiki lists 'Does Antihydra run forever?' as unsolved; simulated to 2^38 rule steps; only a probabilistic argument that it never halts. BB(6) page (Oct 2026) still treats BB(6) as Hard because of it. No 2025-2026 proof found in the wiki or newsletters.

Source: Busy Beaver Challenge wiki, Antihydra page (https://wiki.bbchallenge.org/wiki/Antihydra)

## Checker

Kind: `proof`. Rocq (Coq) or Lean 4 proof of non-halting; halting would be shown by a pinned simulator run

## Success test

A formal proof (Rocq or Lean 4) that the stated machine never halts, or a halting step count reproduced by a pinned simulator.

## Why no lab is needed

Pure mathematics and computation.

## Notes

Famous-hard: Collatz-type. Partial progress (e.g. proving a weaker statement about the map) has no clean pass test.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
