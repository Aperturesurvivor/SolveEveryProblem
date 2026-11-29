---
id: personal-transcriptome-cross-individual-expression
title: "Predict expression differences between individuals from sequence"
field: bio-med
subfield: "regulatory genomics"
kind: prediction
checker: "pinned verifier script: per-gene Pearson across individuals on a fixed Geuvadis gene list and fixed population split, computed from a pinned RPKM file (GD660.GeneQuantRPKM)"
status: unvetted
review: pending
difficulty: 4
agent_progress: medium
source: curated
citation: "Sasse et al., Benchmarking of deep neural networks for predicting personal gene expression from DNA sequence highlights shortcomings, Nature Genetics 55:2060-2064 (2023); Fine-tuning sequence-to-expression models on personal genome and transcriptome data, bioRxiv 2024.09.23.614632"
source_url: https://www.biorxiv.org/content/10.1101/2024.09.23.614632.full.pdf
source_urls: "https://www.biorxiv.org/content/10.1101/2024.09.23.614632.full.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Predict expression differences between individuals from sequence

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Sequence-to-expression models such as Enformer and Borzoi predict almost none of the variation in gene expression across individuals, and fine-tuning on observed variants does not generalise to unseen genes or populations.

## Why it is open

Opened the Nature Genetics abstract page and the 2024 fine-tuning preprint: on Geuvadis (421 individuals, 1000 Genomes phased WGS plus LCL RNA-seq), baseline Enformer reaches mean cross-individual Pearson of 0.055, fine-tuned models about 0.28 on random-split genes, drop to about 0.17 on a held-out YRI population split, and do no better than baseline on unseen genes. Authors state new data or new training strategies are needed. Searched Nov 2026 for a model closing this gap; none found.

Source: Sasse et al., Benchmarking of deep neural networks for predicting personal gene expression from DNA sequence highlights shortcomings, Nature Genetics 55:2060-2064 (2023); Fine-tuning sequence-to-expression models on personal genome and transcriptome data, bioRxiv 2024.09.23.614632 (https://www.biorxiv.org/content/10.1101/2024.09.23.614632.full.pdf)

## Checker

Kind: `prediction`. pinned verifier script: per-gene Pearson across individuals on a fixed Geuvadis gene list and fixed population split, computed from a pinned RPKM file (GD660.GeneQuantRPKM)

## Success test

Hand in predicted per-individual expression for a pre-registered gene set plus code; pass if mean per-gene Pearson across individuals exceeds 0.20 on genes held out by chromosome AND exceeds 0.20 on the held-out YRI population split, both above the variant-based linear baseline recomputed in the same run.

## Why no lab is needed

Geuvadis RNA-seq and 1000 Genomes genotypes are fully public; the task is model training and evaluation.

## Notes

Use only open Geuvadis/1000 Genomes data; the ROSMAP cohort used by Sasse et al. is access-controlled and out of scope for this board. Report direction-of-effect accuracy separately, since that is the specific failure the papers identify.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
