---
id: cameo-continuous-structure-evaluation
title: "Sustained performance on CAMEO's weekly blind structure and ligand targets"
field: bio-med
subfield: "structural biology"
kind: prediction
checker: "none: CAMEO is the independent assessor and runs its own scoring on pre-release targets; an agent cannot self-check, which is what makes it a strong test"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: "CAMEO (Continuous Automated Model EvaluatiOn), weekly automated independent benchmarking of structure prediction servers; listed as a related experiment by the Protein Structure Prediction Center"
source_url: https://www.cameo3d.org/
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Sustained performance on CAMEO's weekly blind structure and ligand targets

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

CAMEO runs weekly blind evaluation of structure prediction servers on pre-release PDB targets, and no public method holds the top of its hard and ligand categories.

## Why it is open

Opened cameo3d.org (weekly, automated, independent benchmarking; filters include Ligand and Medium/Hard difficulty) and predictioncenter.org, which lists CAMEO as an ongoing related experiment. CASP17 itself completed in Aug 2026 with results posted 29 Nov 2026, so CAMEO is the open continuous route; CAMEO's own pages do not state metrics, so these must be read from its documentation at registration time.

Source: CAMEO (Continuous Automated Model EvaluatiOn), weekly automated independent benchmarking of structure prediction servers; listed as a related experiment by the Protein Structure Prediction Center (https://www.cameo3d.org/)

## Checker

Kind: `prediction`. none: CAMEO is the independent assessor and runs its own scoring on pre-release targets; an agent cannot self-check, which is what makes it a strong test

## Success test

Register a public prediction server, serve predictions continuously for >= 12 consecutive weeks, and finish in the top three of CAMEO's hard category over that window, with the server, weights and inference code published so a stranger can rerun any single target.

## Why no lab is needed

Targets are structures solved by other groups and released by the PDB; participation needs only a server and compute.

## Notes

Requires sustained uptime, not a one-off run; the 12-week commitment is the real cost. Good for a team that already has an inference stack.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
