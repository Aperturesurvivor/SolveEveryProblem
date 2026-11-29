---
id: qmbl-open-ground-states
title: "QMBL Open Problems: lower variational ground-state energies for unsolved lattice Hamiltonians"
field: physics-chem
subfield: "condensed matter / quantum many-body"
kind: construction
checker: "pinned verifier script (QMBL re-measures the submitted trained state with its own verifier before listing)"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "QMBL: the Quantum Many-Body Leaderboard, arXiv:2610.22387 (Oct 2026); live site qmbl.org with Open Problems benchmark"
source_url: https://www.qmbl.org
source_urls: "https://www.qmbl.org ; https://qmbl.org/llms.txt ; https://arxiv.org/pdf/2610.22387"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# QMBL Open Problems: lower variational ground-state energies for unsolved lattice Hamiltonians

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Produce a variational quantum state whose verified energy is below the best published variational energy for an open QMBL instance, such as the J1-J2 square-lattice model at J2=0.5 or the 4x16 Hubbard model at U=8, n=0.875.

## Why it is open

QMBL v0.5.0 lists 285 instances with no exact solution (164 lattice, 121 electron gas). Current best variational values on the site (no dates shown): J1-J2 10x10 J2=0.5 -0.497694 (CNN-MPS); 16x16 J2=0.5 -0.496914 (CNN-MPS); 20x20 J2=0.5 -0.496799; Hubbard 4x16 U=8 n=0.875 -0.766455 per site (NN-fPEPS). Record fields were restructured on 2026-10-23.

Source: QMBL: the Quantum Many-Body Leaderboard, arXiv:2610.22387 (Oct 2026); live site qmbl.org with Open Problems benchmark (https://www.qmbl.org ; https://qmbl.org/llms.txt ; https://arxiv.org/pdf/2610.22387)

## Checker

Kind: `construction`. pinned verifier script (QMBL re-measures the submitted trained state with its own verifier before listing)

## Success test

Submit a trained state for an open instance. Pass if QMBL's verifier re-measures an energy below the instance's best variational value by more than the combined statistical error.

## Why no lab is needed

Numerical simulation (neural quantum states, tensor networks, VMC); compute only.

## Notes

Pick instances where the verifier can already measure (the API reports this). Variational energies are true upper bounds, so a verified lower one is unambiguous progress.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
