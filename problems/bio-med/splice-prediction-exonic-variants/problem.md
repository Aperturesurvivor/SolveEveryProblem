---
id: splice-prediction-exonic-variants
title: "Close the exonic gap in splice-altering variant prediction"
field: bio-med
subfield: "splicing"
kind: prediction
checker: "pinned verifier script: fixed SpliceVarDB snapshot restricted to high-confidence splice-altering and not-splice-altering labels, exonic subset, auPRC and sensitivity at fixed specificity, with SpliceAI and Pangolin recomputed at pinned versions"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Benchmarking splice variant prediction algorithms using massively parallel splicing assays, Genome Biology (Dec 2023), 3,616 variants; SpliceVarDB (Sullivan et al., Am J Hum Genet 2024), >50,000 assayed variants across >8,000 genes"
source_url: https://compbio.ccia.org.au/splicevardb
source_urls: "https://compbio.ccia.org.au/splicevardb"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Close the exonic gap in splice-altering variant prediction

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Splice prediction tools agree with measured effects less well for exonic variants than intronic ones, and this was named a key area for improvement that has not been closed.

## Why it is open

Opened the SpliceVarDB site in Nov 2026 (live, registration required for downloads, CC BY-NC for academic use, about 25% splice-altering / 25% not / 50% low-frequency evidence). The 2023 Genome Biology benchmark's own conclusion is that even the best tools are less concordant for exonic than intronic variants; searches for a 2025-2026 benchmark closing that gap returned none.

Source: Benchmarking splice variant prediction algorithms using massively parallel splicing assays, Genome Biology (Dec 2023), 3,616 variants; SpliceVarDB (Sullivan et al., Am J Hum Genet 2024), >50,000 assayed variants across >8,000 genes (https://compbio.ccia.org.au/splicevardb)

## Checker

Kind: `prediction`. pinned verifier script: fixed SpliceVarDB snapshot restricted to high-confidence splice-altering and not-splice-altering labels, exonic subset, auPRC and sensitivity at fixed specificity, with SpliceAI and Pangolin recomputed at pinned versions

## Success test

Hand in predictions for a pre-registered exonic subset of a pinned SpliceVarDB snapshot plus code; pass if auPRC exceeds SpliceAI and Pangolin recomputed in the same run by >= 0.05 absolute on exonic variants while not losing more than 0.01 on the intronic subset.

## Why no lab is needed

All labels come from already published splicing assays collated in SpliceVarDB; only compute is needed.

## Notes

SpliceVarDB downloads are CC BY-NC for academic research; diagnostic and commercial use need separate licences, so a public benchmark artefact must link rather than redistribute. Exclude the low-frequency / indeterminate tier from labels or report it separately.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
