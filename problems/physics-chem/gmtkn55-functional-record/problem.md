---
id: gmtkn55-functional-record
title: "A density functional with lower GMTKN55 WTMAD-2 than the best known"
field: physics-chem
subfield: "quantum chemistry / density functional theory"
kind: measurement
checker: "pinned verifier script (GMTKN55 reference values with a fixed basis set and grid, run in an open code such as PySCF)"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Consistent GMTKN55 and molecular-crystal accuracy using minimally empirical DFT with XDM(Z), arXiv:2602.04172 (2026), Table 4; Skala, arXiv:2506.14665 (v6, 21 Apr 2026)"
source_url: https://arxiv.org/pdf/2602.04172
source_urls: "https://arxiv.org/pdf/2602.04172 ; https://arxiv.org/abs/2506.14665"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# A density functional with lower GMTKN55 WTMAD-2 than the best known

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Design a fully specified exchange-correlation functional (hand-built or machine-learned) whose GMTKN55 WTMAD-2 beats the best published value for its class.

## Why it is open

Table 4 of arXiv:2602.04172 (2026) lists the lowest WTMAD-2 as DH24 and revDH23 at 1.72 kcal/mol (double hybrids); best hybrid ωB97M-V 3.18; machine-learned Skala 3.83 and DM21m 3.89. The same paper also reports WTMAD-4, so report both metrics.

Source: Consistent GMTKN55 and molecular-crystal accuracy using minimally empirical DFT with XDM(Z), arXiv:2602.04172 (2026), Table 4; Skala, arXiv:2506.14665 (v6, 21 Apr 2026) (https://arxiv.org/pdf/2602.04172 ; https://arxiv.org/abs/2506.14665)

## Checker

Kind: `measurement`. pinned verifier script (GMTKN55 reference values with a fixed basis set and grid, run in an open code such as PySCF)

## Success test

Hand in the functional's code and parameters. Pass if the pinned evaluation over all 55 subsets gives WTMAD-2 below 1.72 kcal/mol overall, or below 3.18 for functionals without MP2-type correlation, with no GMTKN55 data used in fitting (or a reported cross-validated score).

## Why no lab is needed

Quantum chemistry calculations on public benchmark molecules; compute only.

## Notes

Overfitting to GMTKN55 is the main pitfall; hold out subsets. Reference energies have their own errors at the 1 kcal/mol level.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
