---
id: cofolding-novel-ligand-generalization
title: "Protein-ligand co-folding that generalises to ligands unlike the training set"
field: bio-med
subfield: "structural biology"
kind: prediction
checker: "pinned verifier script: runs-n-poses evaluation code at a fixed commit, success = ligand RMSD < 2 A and LDDT-PLI > 0.8, with PoseBusters validity checks, stratified by the published similarity bins"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Skrinjar et al., Have protein-ligand cofolding methods moved beyond memorisation? bioRxiv 2025.02.03.636309 (Runs N' Poses: 2,600 systems released after the 30 Sep 2021 training cutoff, annotated by training-set similarity)"
source_url: https://www.biorxiv.org/content/10.1101/2025.02.03.636309.full.pdf
source_urls: "https://www.biorxiv.org/content/10.1101/2025.02.03.636309.full.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Protein-ligand co-folding that generalises to ligands unlike the training set

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

AlphaFold3-class co-folding models lose most of their accuracy on protein-ligand complexes dissimilar to their training data, and training on more PDB entries has not fixed it.

## Why it is open

Opened the Runs N' Poses preprint: accuracy declines with decreasing similarity for AlphaFold3, Boltz-1, Chai-1 and Protenix, about 90% of systems have the pocket modelled correctly (LDDT-LP > 0.8) so the failure is the ligand pose, and Boltz-2 showed no discernible improvement in generalisation. A Dec 2025 follow-up preprint reports physics-based docking (Attracting Cavities, AutoDock Vina) beating co-folding on novel ligands and pockets, so the gap is still open as of Nov 2026.

Source: Skrinjar et al., Have protein-ligand cofolding methods moved beyond memorisation? bioRxiv 2025.02.03.636309 (Runs N' Poses: 2,600 systems released after the 30 Sep 2021 training cutoff, annotated by training-set similarity) (https://www.biorxiv.org/content/10.1101/2025.02.03.636309.full.pdf)

## Checker

Kind: `prediction`. pinned verifier script: runs-n-poses evaluation code at a fixed commit, success = ligand RMSD < 2 A and LDDT-PLI > 0.8, with PoseBusters validity checks, stratified by the published similarity bins

## Success test

Hand in predicted poses for the Runs N' Poses common subset plus code; pass if success rate in the lowest training-similarity bin (restricted to distinct, non-prevalent ligands) exceeds the best of AlphaFold3, Boltz-1, Chai-1 and Protenix as recomputed in the same run by >= 5 percentage points, with PB-valid rate no worse.

## Why no lab is needed

Targets are deposited PDB structures released after the models' cutoffs; only compute is needed.

## Notes

Data on Zenodo (10.5281/zenodo.14794785), code at github.com/plinder-org/runs-n-poses, ML-ready copy on Polaris Hub; the preprint does not state a licence, so check the deposit. Reporting RMSD without the similarity stratification is how memorisation gets hidden.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
