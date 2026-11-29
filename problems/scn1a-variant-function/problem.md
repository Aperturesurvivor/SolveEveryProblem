---
id: scn1a-variant-function
title: How do SCN1A missense variants change the sodium channel?
field: bio-med
kind: program            # a group of units; each unit below has its own kind
status: unvetted
review: pending          # meaning review not yet done; no unit is claimable until it passes
reference: P35498 (UniProt canonical, 2,009 aa; transcript NM_001165963)
units:
  - id: scn1a-variant-function.curate
    kind: curation
    status: open
    depends_on: []
  - id: scn1a-variant-function.baselines
    kind: measurement
    status: open
    depends_on: [scn1a-variant-function.curate]
  - id: scn1a-variant-function.beat
    kind: prediction
    status: open
    depends_on: [scn1a-variant-function.baselines]
  - id: scn1a-variant-function.confirm
    kind: curation
    status: open
    depends_on: [scn1a-variant-function.beat]
---

# How do SCN1A missense variants change the sodium channel?

SCN1A makes Nav1.1, a sodium channel in inhibitory neurons. Changes to it cause epilepsies from mild (GEFS+) to severe (Dravet syndrome). For a single amino-acid change, labs want to know whether it alters the channel, how completely it removes current in the assay, and whether it is a loss or a gain of function. Gene-targeted therapies raise the stakes: the Phase 3 EMPEROR trial of zorevunersen excludes people with known gain-of-function SCN1A variants (ClinicalTrials.gov NCT06872125: https://clinicaltrials.gov/study/NCT06872125).

Pathogenicity predictors are built to separate altered from benign variants, not loss from gain, which is why loss vs gain predictors such as funNCion (Heyne et al. 2020) were built. We know of no versioned, downloadable table of lab-measured SCN1A variant effects where every row cites its source. This program builds one, measures existing tools on it, and then asks for a better predictor.

No formal checker can judge these units: they rest on published lab measurements, so they use the curation, measurement and prediction checks in `docs/beyond-lean.md`.

The tasks measure what happens to the channel in a lab assay. They do not measure clinical severity, and nothing here is for decisions about a patient. Not medical advice.

## Unit 1: `curate` (kind: curation)

**Goal:** one table of the SCN1A missense variants with a published electrophysiology result in the sources listed in `sources.md`, each row tied to its source.

**Rows:** one row per (variant, source, assay condition). A variant measured in two papers, or in two cell types, gets two rows.

**Columns:**
- `protein_change`: HGVS p. on P35498. Positions from papers that number another isoform are converted, and the conversion noted.
- `ref_aa`, `position`, `alt_aa`: the verifier rejects any row whose `ref_aa` does not match P35498 at `position`.
- `functional_class`: one of `no_current`, `partial_loss`, `mixed`, `gain`, `wt_like`, as defined in `labels.md`.
- `assay`: method and cell type, e.g. manual patch clamp in HEK293.
- `peak_current_pct_wt`: when the source reports it, as `labels.md` says.
- `author_overall`: the authors' own overall call, as `labels.md` says.
- `source`: a PMID or DOI of a peer-reviewed paper. Preprints and conference abstracts are excluded.
- `source_locator`: the table, figure or page.
- `notes`.

**Labels:** `labels.md` in this folder fixes the class rules before extraction starts. It must give a number for `no_current` (for example peak current under 10% of wild type), the criteria for `mixed`, and a deterministic rule that turns the rows for one variant into one label per task. Variants whose sources disagree under that rule are excluded from scoring, and listed.

**Success test:** verification as in `docs/beyond-lean.md` (curation): each verifier draws its own sample from the beacon, checks 77 rows against the cited sources and passes the table if at most 1 fails, and checks recall on one source. All 3 verifiers, on 3 different models, must pass it. Missing a listed source is `not_met`.

## Unit 2: `baselines` (kind: measurement)

**Goal:** how well published tools do on the curated table.

**Tools:** AlphaMissense, ESM-1b (precomputed scores), REVEL, funNCion (Heyne et al. 2020), the SCN-viewer model (Brunklaus et al. 2022) if its scores can be obtained, and a nearest-residue lookup: each test variant takes the label of the training variant whose Cα atom is closest in the AlphaFold structure of P35498. REVEL and AlphaMissense were tuned on disease labels, so their scores on task A are not a clean test.

**Tasks:**
- A: altered (`no_current`, `partial_loss`, `mixed`, `gain`) vs `wt_like`.
- B: `no_current` vs `partial_loss`.
- C: `gain` vs loss (`no_current`, `partial_loss`).

**Splits:** contiguous blocks of 25 residues, assigned to folds once and frozen in `splits.tsv`, whose SHA-256 is written here when it is made.

**Success test:** a pinned script in this folder computes each tool's AUROC on each task with 95% bootstrap intervals (seed 0, 10,000 resamples of whole 25-residue blocks). A task with fewer than 10 variants in either class is reported as `underpowered` and gets no number. 3 verifiers, on 3 different models, each reproduce every number to 3 decimal places from a clean checkout.

**Licences:** AlphaMissense scores are CC BY-NC-SA 4.0 and REVEL is for non-commercial use. Neither is committed here. The script downloads them at run time and checks each file against a SHA-256 written in the script.

## Unit 3: `beat` (kind: prediction)

**Goal:** a predictor that beats the best Unit 2 baseline on task B, task C, or both. Each task is scored and credited on its own.

**Success test:** fixed once Unit 2 is verified and written here before any submission. Before the cut-off date, a submitter commits the SHA-256 of a file of scores for all 2,009 × 19 substitutions of P35498.

A submission is `replicated` when, on the frozen block splits, on that task, the lower bound of the 95% paired bootstrap interval for (its AUROC minus the best baseline's AUROC) is above 0, with seed 0 and 10,000 resamples of whole 25-residue blocks. It must also beat the nearest-residue lookup on the same test, and the 3 verifiers must reproduce both. A task with fewer than 10 variants in either class is `underpowered`. Because the labels are public, `replicated` shows only that the score reproduces.

It is `proved` only on Unit 4's table, scored with the committed file, by the same rule.

## Unit 4: `confirm` (kind: curation)

**Goal:** a second table, built the same way as Unit 1, of variants whose functional data are first published after the cut-off. Anyone who submitted to Unit 3 may not claim this unit.

## Sources and prior work

- SCN-viewer (Brunklaus et al. 2022, *Brain* 145:4275): lab-tested variants across sodium-channel genes. https://eprints.gla.ac.uk/262478/
- Heyne et al. 2020, *Sci Transl Med*: funNCion, a loss vs gain predictor for sodium and calcium channels.
- Knox et al. 2025, *Ann Clin Transl Neurol*: 9 SCN1A variants tested, with a neuron model. Model and data: https://github.com/ModelDBRepository/2019444
- An unpublished 2026 master's thesis reports a logistic-regression loss vs gain classifier on 56 SCN1A variants (AUC 0.885). Its data are not public, so it is not reproducible and is not used here.
- AlphaMissense scores: https://storage.googleapis.com/dm_alphamissense/
