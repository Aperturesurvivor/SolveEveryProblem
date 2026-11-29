---
id: curate-kcnq2-kcnq3-functional-table
title: "Machine-readable table of functionally characterised KCNQ2 and KCNQ3 variants"
field: bio-med
subfield: "rare disease curation"
kind: curation
checker: "pinned verifier script: schema validation on a fixed transcript, required fields (current density, V-half, dominant-negative flag, retigabine response where reported, PMID, locator), plus a second-reader agreement check"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Vanoye et al., High-throughput evaluation of epilepsy-associated KCNQ2 variants reveals functional and pharmacological heterogeneity, JCI Insight (2022): 79 missense plus 2 in-frame deletions, automated patch clamp in a CHO-KCNQ3 line, 9,480 cells; RIKEE registry"
source_url: https://www.biorxiv.org/content/10.1101/2021.10.18.464842v1.full.pdf+html
source_urls: "https://www.biorxiv.org/content/10.1101/2021.10.18.464842v1.full.pdf+html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Machine-readable table of functionally characterised KCNQ2 and KCNQ3 variants

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

High-throughput and single-variant electrophysiology for KCNQ2 and KCNQ3 is scattered across papers and a registry with no public variant-level functional table.

## Why it is open

Opened the Vanoye preprint in Nov 2026: 81 variants, automated patch clamp, and the preprint is posted with 'No reuse allowed without permission'. Searches found no public RIKEE-wide functional table and no KCNQ3-specific functional dataset, while newer single-variant studies (e.g. R198Q, R144 series) remain uncollated.

Source: Vanoye et al., High-throughput evaluation of epilepsy-associated KCNQ2 variants reveals functional and pharmacological heterogeneity, JCI Insight (2022): 79 missense plus 2 in-frame deletions, automated patch clamp in a CHO-KCNQ3 line, 9,480 cells; RIKEE registry (https://www.biorxiv.org/content/10.1101/2021.10.18.464842v1.full.pdf+html)

## Checker

Kind: `curation`. pinned verifier script: schema validation on a fixed transcript, required fields (current density, V-half, dominant-negative flag, retigabine response where reported, PMID, locator), plus a second-reader agreement check

## Success test

Hand in a versioned TSV plus extraction code; pass if it covers >= 150 distinct KCNQ2/KCNQ3 variants with functional measurements, every row has a PMID and in-paper locator, the 81 variants from the JCI Insight study are all present with matching loss-of-function calls, and a second reader agrees on >= 90% of 30 sampled rows.

## Why no lab is needed

All the electrophysiology is published; this is extraction and normalisation.

## Notes

Redistribute facts with citations, not the source figures: the preprint reserves reuse rights and the journal version has its own terms. Record the expression system (homomeric vs CHO-KCNQ3 heteromeric), since calls are not comparable across systems.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
