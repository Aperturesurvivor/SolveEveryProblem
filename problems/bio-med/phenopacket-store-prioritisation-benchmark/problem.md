---
id: phenopacket-store-prioritisation-benchmark
title: "Open benchmark of phenotype-driven gene prioritisation on the phenopacket corpus"
field: bio-med
subfield: "diagnostic genomics"
kind: curation
checker: "pinned verifier script: fixed phenopacket-store release zip, pinned tool versions and pinned HPO and disease-gene releases, top-k gene recall and mean reciprocal rank computed by a submitted script"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "A corpus of GA4GH phenopackets: case-level phenotyping for genomic diagnostics and discovery, HGG Advances (Jan 2025): v0.1.19 holds 6,668 phenopackets over 475 Mendelian and chromosomal diseases and 423 genes, curated from published case reports; Phenopacket Store releases"
source_url: https://monarch-initiative.github.io/phenopacket-store
source_urls: "https://monarch-initiative.github.io/phenopacket-store"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Open benchmark of phenotype-driven gene prioritisation on the phenopacket corpus

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

The GA4GH phenopacket corpus was built partly to test gene and disease prioritisation software, but there is no public, versioned benchmark run of the standard tools on it.

## Why it is open

Opened the Phenopacket Store docs site in Nov 2026: releases are published as all_phenopackets.zip, the docs reference version tags (0.1.16, 0.1.18) and state no licence or current counts, and the stats are left to a notebook. Searches for a 2025-2026 benchmark paper running Exomiser or LIRICAL on the corpus found none, so the intended use is unrealised.

Source: A corpus of GA4GH phenopackets: case-level phenotyping for genomic diagnostics and discovery, HGG Advances (Jan 2025): v0.1.19 holds 6,668 phenopackets over 475 Mendelian and chromosomal diseases and 423 genes, curated from published case reports; Phenopacket Store releases (https://monarch-initiative.github.io/phenopacket-store)

## Checker

Kind: `curation`. pinned verifier script: fixed phenopacket-store release zip, pinned tool versions and pinned HPO and disease-gene releases, top-k gene recall and mean reciprocal rank computed by a submitted script

## Success test

Hand in a container plus results that run at least three phenotype-driven prioritisation tools on a pinned phenopacket-store release and report top-1, top-10 and MRR gene recall, broken down by disease and by HPO term count; pass if a stranger reproduces every number from the container and the leaderboard artefact regenerates on a newer release by changing one version string.

## Why no lab is needed

The corpus is derived from published case reports and distributed as release archives; no patient contact or private record is involved.

## Notes

Published case reports only; no individual patient data beyond what is already in the literature. The docs state no licence, so confirm terms on the GitHub repository before redistributing the archive. Report per-disease results: aggregate recall hides that rare presentations fail.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
