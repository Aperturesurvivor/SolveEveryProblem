---
id: world-tsp-gap
title: "Close the World TSP gap"
field: cs
subfield: "optimization / travelling salesman"
kind: construction
checker: "Pinned tour-length evaluator (TSPLIB rounding); lower bound by Concorde-style LP with exact verification"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "W. Cook, World TSP page (University of Waterloo)"
source_url: https://www.math.uwaterloo.ca/tsp/world/
source_urls: "https://www.math.uwaterloo.ca/tsp/world/"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Close the World TSP gap

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a shorter tour or a better lower bound for the 1,904,711-city World TSP instance.

## Why it is open

Page (read Nov 2026): best tour 7,515,755,912 (Y. Nagata, 17 Oct 2025); lower bound 7,512,218,268 (Concorde, June 2007); gap about 0.047%.

Source: W. Cook, World TSP page (University of Waterloo) (https://www.math.uwaterloo.ca/tsp/world/)

## Checker

Kind: `construction`. Pinned tour-length evaluator (TSPLIB rounding); lower bound by Concorde-style LP with exact verification

## Success test

A permutation of all cities with length below 7,515,755,912 under the instance's distance rule, checked by a pinned evaluator; or a verifiable LP lower bound above 7,512,218,268.

## Why no lab is needed

Public instance and compute only.

## Notes

Lower-bound side is harder.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
