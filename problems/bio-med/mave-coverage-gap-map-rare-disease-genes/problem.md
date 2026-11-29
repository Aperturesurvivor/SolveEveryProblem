---
id: mave-coverage-gap-map-rare-disease-genes
title: "Gap map of multiplexed variant-effect coverage for rare neurodevelopmental and cardiac genes"
field: bio-med
subfield: "rare disease curation"
kind: curation
checker: "pinned verifier script: parse the pinned MaveDB dump, map targets to HGNC and a fixed transcript, join to a pinned ClinVar snapshot, and emit per-gene coverage statistics with reproducible counts"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "MaveDB bulk release v4 (Zenodo, 6 Feb 2026, CC0, 1.8 GB dump of all published MaveDB data); KCNH2 trafficking MAVE of 18,796 variants with 443 overlapping automated patch-clamp measurements (medRxiv 2024.02.01.24301443)"
source_url: https://zenodo.org/records/18511521
source_urls: "https://zenodo.org/records/18511521"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Gap map of multiplexed variant-effect coverage for rare neurodevelopmental and cardiac genes

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

There is no current public map of which rare-disease genes have usable multiplexed assay of variant effect data, which assay type, and what fraction of their ClinVar VUS it covers.

## Why it is open

Opened the MaveDB v4 Zenodo dump (published 6 Feb 2026, CC0) and the KCNH2 MAVE preprint; the Zenodo record does not even state how many score sets it contains, and searches found no published coverage map linking MaveDB score sets to ClinVar VUS counts per rare-disease gene. The STXBP1 authors' call for MAVE-type assays shows the gap is felt in practice.

Source: MaveDB bulk release v4 (Zenodo, 6 Feb 2026, CC0, 1.8 GB dump of all published MaveDB data); KCNH2 trafficking MAVE of 18,796 variants with 443 overlapping automated patch-clamp measurements (medRxiv 2024.02.01.24301443) (https://zenodo.org/records/18511521)

## Checker

Kind: `curation`. pinned verifier script: parse the pinned MaveDB dump, map targets to HGNC and a fixed transcript, join to a pinned ClinVar snapshot, and emit per-gene coverage statistics with reproducible counts

## Success test

Hand in a versioned per-gene table plus code; pass if it reports, for every gene in a stated rare-disease panel, the MaveDB score sets available with assay type, variant count, fraction of that gene's pinned-ClinVar missense VUS with a score, and ClinGen calibration status where published, and the entire table regenerates byte-identically from the pinned dump and snapshot.

## Why no lab is needed

MaveDB is CC0 and ClinVar is public; this is a data-join and documentation task.

## Notes

Immediately useful to the other curation entries here: it tells you which epilepsy and cardiac channel genes still have no multiplexed data at all. Keep the regeneration deterministic so the table can be refreshed each MaveDB release.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
