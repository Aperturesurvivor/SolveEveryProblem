---
id: capri-blind-complex-prediction-next-round
title: "Blind prediction of protein complexes in the next CAPRI round"
field: bio-med
subfield: "structural biology"
kind: prediction
checker: "none for self-assessment: CAPRI assessors score submissions against the unreleased experimental structure; after release, DockQ against the deposited PDB entry is the pinned recheck"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: "CAPRI (Critical Assessment of PRedicted Interactions), PDBe: Round 66 (registration 20 Oct - 19 Nov 2026, three nanobody targets, tied to the SEPIQ 2026 epitope challenge); Round 65 was the 7th joint CASP-CAPRI assembly challenge"
source_url: https://www.ebi.ac.uk/pdbe/complex-pred/capri
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Blind prediction of protein complexes in the next CAPRI round

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Antibody- and nanobody-antigen complexes and multi-component assemblies remain hard enough that CAPRI keeps running blind rounds on them, with model quality judged by independent assessors.

## Why it is open

Opened the CAPRI page in Nov 2026: Round 66 is the listed active round with registration closing 19 Nov 2026 and scoring 23-27 Nov 2026, and Round 65 ran alongside the CASP17 season. The series is continuing, so the open action is to register for the next round; the page does not name DockQ or the CAPRI quality classes, so the exact metric must be taken from the round's rules.

Source: CAPRI (Critical Assessment of PRedicted Interactions), PDBe: Round 66 (registration 20 Oct - 19 Nov 2026, three nanobody targets, tied to the SEPIQ 2026 epitope challenge); Round 65 was the 7th joint CASP-CAPRI assembly challenge (https://www.ebi.ac.uk/pdbe/complex-pred/capri)

## Checker

Kind: `prediction`. none for self-assessment: CAPRI assessors score submissions against the unreleased experimental structure; after release, DockQ against the deposited PDB entry is the pinned recheck

## Success test

Register for the next CAPRI round, submit within the round's window, and have the assessors rate at least one target's top-ranked model as medium quality or better; after the structure is released, publish code that reproduces that model and its DockQ score from public inputs alone.

## Why no lab is needed

Targets are complexes solved elsewhere; predictors need only sequences and compute.

## Notes

Round 66's window has closed as of 29 Nov 2026; this entry is for the next announced round. Targets are confidential during a round, so nothing can be pre-tested, which is the point.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
