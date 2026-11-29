---
id: curate-scn-gene-functional-variant-table
title: "Versioned table of patch-clamp-characterised variants across the nine sodium channel genes"
field: bio-med
subfield: "rare disease curation"
kind: curation
checker: "pinned verifier script: schema validation (HGVS c. and p. on a fixed transcript, gene, assay type, GoF/LoF/mixed/benign call, effect direction per biophysical parameter, PMID, figure or table locator), duplicate detection, and a held-out re-extraction check"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Brunklaus et al., Gene variant effects across sodium channelopathies predict function and guide precision therapy, Brain 145(12):4275-4286 (2022): 951 records screened, 437 variants included (141 epilepsy, 79 neuromuscular, 149 cardiac, 68 benign), literature searched to 28 April 2021, CC BY-NC"
source_url: https://eprints.gla.ac.uk/262478
source_urls: "https://eprints.gla.ac.uk/262478"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Versioned table of patch-clamp-characterised variants across the nine sodium channel genes

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

The largest published compilation of electrophysiologically characterised sodium channel variants covers 437 variants from literature up to April 2021 and is not distributed as a downloadable dataset.

## Why it is open

Opened the Glasgow repository record in Nov 2026: 437 variants, search cut-off 28 April 2021, licence CC BY-NC, and the record's data availability statement is marked 'No' with only the SCN-viewer web tool released, so there is no machine-readable table. More than four years of subsequent patch-clamp literature (including high-throughput SCN2A work reported at AES 2025) is uncollated.

Source: Brunklaus et al., Gene variant effects across sodium channelopathies predict function and guide precision therapy, Brain 145(12):4275-4286 (2022): 951 records screened, 437 variants included (141 epilepsy, 79 neuromuscular, 149 cardiac, 68 benign), literature searched to 28 April 2021, CC BY-NC (https://eprints.gla.ac.uk/262478)

## Checker

Kind: `curation`. pinned verifier script: schema validation (HGVS c. and p. on a fixed transcript, gene, assay type, GoF/LoF/mixed/benign call, effect direction per biophysical parameter, PMID, figure or table locator), duplicate detection, and a held-out re-extraction check

## Success test

Hand in a versioned TSV plus extraction code covering all nine SCN genes with literature through a stated cut-off; pass if (a) every row carries a PMID and an in-paper locator, (b) the table reproduces >= 95% of the 437 calls in the Brain 2022 supplement, and (c) an independent re-extraction of 30 randomly drawn new rows by a second reader agrees on the functional call for >= 90%.

## Why no lab is needed

Every measurement has already been published; the work is reading papers and normalising them.

## Notes

Source paper is CC BY-NC, so an openly licensed derivative table must carry the facts plus citations rather than redistribute the paper's own file. This table is the input to the SCN cross-gene transfer proposal in this list.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
