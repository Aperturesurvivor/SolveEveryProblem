---
id: gdp-nowcast-beat-gdpnow
title: "A real-time US GDP nowcast more accurate than Atlanta Fed GDPNow"
field: other
subfield: "economics / macro forecasting"
kind: prediction
checker: "pinned verifier script scoring nowcasts against BEA advance estimates, with inputs restricted to ALFRED real-time vintages"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Federal Reserve Bank of Atlanta, GDPNow page and track record"
source_url: https://www.atlantafed.org/cqer/research/gdpnow
source_urls: "https://www.atlantafed.org/cqer/research/gdpnow"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# A real-time US GDP nowcast more accurate than Atlanta Fed GDPNow

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Build an automated nowcast of US real GDP growth that uses only data available in real time and beats GDPNow's final-nowcast error against BEA advance estimates.

## Why it is open

For 2011:Q3-2026:Q3 GDPNow's final nowcasts have RMSE 1.15 and mean absolute error 0.76 percentage points against BEA advance estimates (page as of 25 Nov 2026). The Atlanta Fed says this is not compelling evidence of beating professional forecasters, so the bar is beatable.

Source: Federal Reserve Bank of Atlanta, GDPNow page and track record (https://www.atlantafed.org/cqer/research/gdpnow)

## Checker

Kind: `prediction`. pinned verifier script scoring nowcasts against BEA advance estimates, with inputs restricted to ALFRED real-time vintages

## Success test

Tier 1: a backtest over 2011:Q3-2026:Q3 using only ALFRED vintages dated before each nowcast, with RMSE below 1.15. Tier 2: nowcasts time-stamped publicly the day before each advance release for at least four quarters from 2027:Q1, with RMSE below GDPNow's over the same quarters.

## Why no lab is needed

Public macro data and real-time vintages; compute only.

## Notes

The main pitfall is look-ahead leakage from revised data; vintage-pinned inputs are mandatory. Tier 2 needs about a year of live forecasts.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
