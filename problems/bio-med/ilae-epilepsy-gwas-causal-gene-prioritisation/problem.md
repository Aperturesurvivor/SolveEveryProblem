---
id: ilae-epilepsy-gwas-causal-gene-prioritisation
title: "Reproducible causal gene prioritisation at the 26 epilepsy GWAS loci"
field: bio-med
subfield: "statistical genetics"
kind: curation
checker: "pinned verifier script: containerised pipeline (SuSiE or FINEMAP with a pinned LD reference, coloc against pinned public brain and blood eQTL releases, Open Targets CC0 evidence at a pinned release), with a checksum on inputs and outputs"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "ILAE Consortium on Complex Epilepsies, GWAS meta-analysis of over 29,000 people with epilepsy identifies 26 risk loci and subtype-specific genetic architecture, Nature Genetics 55:1471-1482 (31 Aug 2023), CC BY 4.0; summary statistics at epigad.org"
source_url: https://eprints.gla.ac.uk/307631/1/307631.pdf
source_urls: "https://eprints.gla.ac.uk/307631/1/307631.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Reproducible causal gene prioritisation at the 26 epilepsy GWAS loci

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

The causal genes at the 26 genome-wide significant epilepsy loci are not established: the consortium shortlisted 29 likely genes by ten heuristic criteria, and its strongest locus has no supporting brain eQTL.

## Why it is open

Opened the accepted manuscript PDF: loci were defined by LD clumping with FUMA rather than formal fine-mapping, no credible sets are reported, the 29 genes are described as 'most likely implicated' not confirmed, and at the strongest GGE locus (2p16.1) the lead SNPs show no significant association with BCL11A expression in MetaBrain eQTL data. Separately opened epigad.org in Nov 2026 and confirmed the 1.8 GB summary statistics zip is the only downloadable sumstats file there. No 2026 paper resolving these genes was found.

Source: ILAE Consortium on Complex Epilepsies, GWAS meta-analysis of over 29,000 people with epilepsy identifies 26 risk loci and subtype-specific genetic architecture, Nature Genetics 55:1471-1482 (31 Aug 2023), CC BY 4.0; summary statistics at epigad.org (https://eprints.gla.ac.uk/307631/1/307631.pdf)

## Checker

Kind: `curation`. pinned verifier script: containerised pipeline (SuSiE or FINEMAP with a pinned LD reference, coloc against pinned public brain and blood eQTL releases, Open Targets CC0 evidence at a pinned release), with a checksum on inputs and outputs

## Success test

Hand in a container plus config that regenerates, from the epigad.org summary statistics and pinned public references alone, credible sets for all 26 loci and a ranked causal gene list with colocalisation posteriors; pass if a stranger reproduces every number from the container, the output states where it agrees and disagrees with the paper's 29 genes, and each disagreement is justified by a reported statistic.

## Why no lab is needed

Summary statistics are aggregate, publicly downloadable and carry no individual-level data.

## Notes

Summary statistics only; no individual-level or patient data is used or needed. epigad.org states no licence terms on its download page while the paper is CC BY 4.0, so cite both. The honest output may be 'the locus cannot be resolved with current eQTL data', which is still a result.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
