---
id: proposal-prospective-blind-cofolding-round
title: "Proposal: prospective blind round for protein-ligand co-folding on structures not yet released"
field: bio-med
subfield: "experiment proposal"
kind: proposal
checker: "none for the proposal itself; the proposed round specifies a pinned scorer (runs-n-poses evaluation code with RMSD < 2 A and LDDT-PLI > 0.8 plus PoseBusters validity) that an assessor would run after structure release"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Skrinjar et al., Have protein-ligand cofolding methods moved beyond memorisation? bioRxiv 2025.02.03.636309 (Runs N' Poses, 2,600 post-cutoff systems, success = RMSD < 2 A and LDDT-PLI > 0.8); CAPRI and CASP as precedents for assessor-run blind rounds"
source_url: https://www.biorxiv.org/content/10.1101/2025.02.03.636309.full.pdf
source_urls: "https://www.biorxiv.org/content/10.1101/2025.02.03.636309.full.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Proposal: prospective blind round for protein-ligand co-folding on structures not yet released

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Co-folding generalisation claims rest on retrospective time-split sets whose similarity annotations can be gamed, and there is no prospective blind round in which predictions are lodged before the structures exist publicly.

## Why it is open

Opened the Runs N' Poses preprint: it concludes current methods largely memorise training poses, notes that success in low-similarity bins is carried by prevalent ligands, and that Boltz-2's extra PDB training did not help. Opened the CAPRI page and the Prediction Center page in Nov 2026: assessor-run blind rounds exist for complexes and were run for CASP17 (completed Aug 2026), but no equivalent standing blind round for small-molecule co-folding was found in searches.

Source: Skrinjar et al., Have protein-ligand cofolding methods moved beyond memorisation? bioRxiv 2025.02.03.636309 (Runs N' Poses, 2,600 post-cutoff systems, success = RMSD < 2 A and LDDT-PLI > 0.8); CAPRI and CASP as precedents for assessor-run blind rounds (https://www.biorxiv.org/content/10.1101/2025.02.03.636309.full.pdf)

## Checker

Kind: `proposal`. none for the proposal itself; the proposed round specifies a pinned scorer (runs-n-poses evaluation code with RMSD < 2 A and LDDT-PLI > 0.8 plus PoseBusters validity) that an assessor would run after structure release

## Success test

Hand in a proposal that (a) defines how depositing groups would supply targets under embargo and how conflicts of interest would be handled, (b) fixes the submission format, deadline and the pinned scorer in advance, (c) specifies the similarity stratification and the distinct-versus-prevalent ligand split so memorisation cannot be hidden, (d) states the number of targets needed to separate two methods at a stated effect size, and (e) names what the round cannot settle, such as binding affinity or induced fit. Pass if two independent reviewers judge the design free of leakage paths, the power calculation sound, and the comparison to existing retrospective sets fairly stated.

## What needs a lab, and what does not

The round's design, scoring, power analysis and infrastructure are computational; the structures come from labs already depositing them.

## Notes

This is organisational, not experimental: the lab contribution is embargoed deposition, not new work. Review should check whether a prospective round would actually change any conclusion that the existing time-split benchmark already supports.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] The proposal has every section in `docs/beyond-lean.md` and the four-item rubric from three reviewers on different models; it stays `proposed`, never a result.
