---
id: polaris-adme-fang-regression
title: "Raise the Polaris ADME-Fang regression benchmarks"
field: bio-med
subfield: "ADMET prediction"
kind: prediction
checker: "pinned verifier script: Polaris client at a fixed version, benchmark.evaluate on the hosted split, repeated over 10 seeds with reported mean and standard deviation"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Polaris Hub dataset biogen/adme-fang-v1 (CC-BY-4.0, 3,521 datapoints, six in vitro ADME endpoints) and its associated benchmarks adme-fang-solu-reg-v1, adme-fang-rppb-reg-v1, adme-fang-hppb-reg-v1"
source_url: https://polaris-hub.vercel.app/datasets/biogen/adme-fang-v1
source_urls: "https://polaris-hub.vercel.app/datasets/biogen/adme-fang-v1"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Raise the Polaris ADME-Fang regression benchmarks

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

On the Biogen ADME-Fang Polaris benchmarks (microsomal clearance, plasma protein binding, MDR1-MDCK efflux, solubility), reported Pearson correlations remain modest and the hub publishes a single number per metric with no error bars.

## Why it is open

Opened the Polaris dataset page in Nov 2026: dataset is live at CC-BY-4.0 with named sibling benchmarks; a 2026 modelling paper notes Polaris reports only a single number per metric without error bars, so improvements remain unresolved and poorly characterised. No leaderboard saturation claim found.

Source: Polaris Hub dataset biogen/adme-fang-v1 (CC-BY-4.0, 3,521 datapoints, six in vitro ADME endpoints) and its associated benchmarks adme-fang-solu-reg-v1, adme-fang-rppb-reg-v1, adme-fang-hppb-reg-v1 (https://polaris-hub.vercel.app/datasets/biogen/adme-fang-v1)

## Checker

Kind: `prediction`. pinned verifier script: Polaris client at a fixed version, benchmark.evaluate on the hosted split, repeated over 10 seeds with reported mean and standard deviation

## Success test

Hand in predictions for the three named adme-fang regression benchmarks plus code; pass if Polaris-reported Pearson improves over the current top public score on at least two of the three by a margin larger than the submission's own 10-seed standard deviation, and the submission appears on the public leaderboard.

## Why no lab is needed

All assay values are published under CC-BY-4.0 with a hosted split; only compute is needed.

## Notes

The adjacent OpenADMET blind challenges (e.g. the ExpansionRx round that closed 19 Jan 2026 and the PXR activity round) are the prospective version of this task; watch for the next round rather than treating the closed ones as open.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
