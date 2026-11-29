---
id: climatebench-emulator-sota
title: "Beat the best ClimateBench emulator scores for SSP2-4.5 at 2080-2100"
field: other
subfield: "climate science / emulation"
kind: measurement
checker: "pinned verifier script (ClimateBench evaluation code on the held-out ssp245 2080-2100 targets)"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Watson-Parris et al., ClimateBench v1.0 (GitHub repo with baseline leaderboard); Lütjens et al., The impact of internal variability on benchmarking deep learning climate emulators, arXiv:2408.05288v2 (31 Mar 2025)"
source_url: https://github.com/duncanwp/ClimateBench
source_urls: "https://github.com/duncanwp/ClimateBench ; https://arxiv.org/pdf/2408.05288"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Beat the best ClimateBench emulator scores for SSP2-4.5 at 2080-2100

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Train a climate-model emulator whose ClimateBench total NRMSE for surface temperature, diurnal temperature range, precipitation or 90th-percentile precipitation beats the best published value.

## Why it is open

The repo leaderboard lists only the original baselines (best NN tas total 0.327). arXiv:2408.05288v2 (Mar 2025) reports best totals: tas 0.284 (linear pattern scaling), dtr 10.7 (ClimaX), pr 3.10 (CNN-LSTM), pr90 4.03 (pattern scaling). It shows simple pattern scaling is hard to beat and that 3-member targets are noisy. No later improvement found.

Source: Watson-Parris et al., ClimateBench v1.0 (GitHub repo with baseline leaderboard); Lütjens et al., The impact of internal variability on benchmarking deep learning climate emulators, arXiv:2408.05288v2 (31 Mar 2025) (https://github.com/duncanwp/ClimateBench ; https://arxiv.org/pdf/2408.05288)

## Checker

Kind: `measurement`. pinned verifier script (ClimateBench evaluation code on the held-out ssp245 2080-2100 targets)

## Success test

Hand in emulator code trained only on ClimateBench training scenarios. Pass if the official metric gives a total NRMSE below the best value above for at least one variable, and the gain also holds on the 50-member Em-MPI ensemble-mean evaluation of arXiv:2408.05288.

## Why no lab is needed

Public CMIP6-derived data; compute only.

## Notes

Because of internal variability, require the gain on the ensemble-mean evaluation too, or small wins are noise.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
