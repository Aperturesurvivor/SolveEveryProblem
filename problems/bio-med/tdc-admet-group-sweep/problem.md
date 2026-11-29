---
id: tdc-admet-group-sweep
title: "Improve the state of the art across the 22-dataset TDC ADMET benchmark group"
field: bio-med
subfield: "ADMET prediction"
kind: prediction
checker: "pinned verifier script: tdc.benchmark_group.admet_group with a fixed PyTDC version, group.evaluate on the official test split, 5 random seeds reported with mean and standard deviation"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Therapeutics Data Commons, ADMET Benchmark Group overview (22 datasets, scaffold split with 20% test, AUROC/AUPRC for classification, MAE or Spearman for regression)"
source_url: https://tdc2-website-ara8agcycyfvapd0.eastus-01.azurewebsites.net/benchmark/admet_group/overview
source_urls: "https://tdc2-website-ara8agcycyfvapd0.eastus-01.azurewebsites.net/benchmark/admet_group/overview"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Improve the state of the art across the 22-dataset TDC ADMET benchmark group

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

No single method leads all 22 scaffold-split ADMET benchmarks in Therapeutics Data Commons, and small-data endpoints such as half-life and clearance remain weak.

## Why it is open

Opened the TDC ADMET group page in Nov 2026: the protocol (scaffold split, 20% test, per-dataset metric) is unchanged and submissions are still invited, including partial submissions; literature searches show descriptor-based gradient boosting still competitive with foundation models (e.g. 2026 reports of XGBoost ranking first on 11 of 22 tasks), i.e. no clean sweep exists.

Source: Therapeutics Data Commons, ADMET Benchmark Group overview (22 datasets, scaffold split with 20% test, AUROC/AUPRC for classification, MAE or Spearman for regression) (https://tdc2-website-ara8agcycyfvapd0.eastus-01.azurewebsites.net/benchmark/admet_group/overview)

## Checker

Kind: `prediction`. pinned verifier script: tdc.benchmark_group.admet_group with a fixed PyTDC version, group.evaluate on the official test split, 5 random seeds reported with mean and standard deviation

## Success test

Hand in predictions for all 22 benchmarks plus code and environment lock; pass if the official group.evaluate output is top-1 on >= 14 of 22 datasets against the live leaderboard at submission time, with 5-seed mean and standard deviation reported for each, and the run reproduces on a clean machine.

## Why no lab is needed

Every endpoint has fixed public measurements and a fixed split; the task is modelling.

## Notes

TDC code is open source; individual dataset licences vary by original source, so check each before redistribution. Half-life, CL-Hepa, CL-Micro and VDss use Spearman, not MAE.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
