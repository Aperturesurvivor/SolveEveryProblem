---
id: weatherbench2-probabilistic-sota
title: "Beat the best WeatherBench 2 probabilistic scores for the 2020 test year"
field: other
subfield: "earth science / weather forecasting"
kind: measurement
checker: "pinned verifier script (official weatherbench2 evaluation code against ERA5 for 2020)"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Rasp et al., WeatherBench 2 (arXiv:2308.15560); WeatherBench 2 site; U-Cast, arXiv:2604.09041v2 (ICML 2026), Table 1"
source_url: https://sites.research.google/weatherbench
source_urls: "https://sites.research.google/weatherbench ; https://arxiv.org/pdf/2604.09041"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Beat the best WeatherBench 2 probabilistic scores for the 2020 test year

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Build a medium-range global forecast model whose WeatherBench 2 scores for 2020 beat the best published entry on a headline variable such as Z500 CRPS.

## Why it is open

The WB2 site lists many models but its scorecards are images. The best Z500 CRPS I found for 2020 at 1.5 degrees: U-Cast (DE) 19.6 (1 day), 53.5 (3 days), 253 (10 days), against GenCast 20.2 / 54.3 / 254 and IFS ENS 22.4 / 58.3 / 262 (arXiv:2604.09041v2, 29 May 2026). FGN was not in that table.

Source: Rasp et al., WeatherBench 2 (arXiv:2308.15560); WeatherBench 2 site; U-Cast, arXiv:2604.09041v2 (ICML 2026), Table 1 (https://sites.research.google/weatherbench ; https://arxiv.org/pdf/2604.09041)

## Checker

Kind: `measurement`. pinned verifier script (official weatherbench2 evaluation code against ERA5 for 2020)

## Success test

Hand in forecast files for all 2020 initialisations in WB2 format plus training code. Pass if the official WB2 evaluation gives Z500 CRPS below 19.6, 53.5 and 253 at 1, 3 and 10 days, with no 2020 data used in training.

## Why no lab is needed

Public ERA5 reanalysis and open evaluation code; GPU compute only.

## Notes

I am unsure this is the current top entry, because the WB2 scorecards were not machine-readable. Check FGN and newer ensembles before claiming. The margin at 10 days is tiny.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
