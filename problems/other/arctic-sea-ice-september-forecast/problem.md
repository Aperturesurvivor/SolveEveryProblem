---
id: arctic-sea-ice-september-forecast
title: "Beat the Sea Ice Outlook median forecast of September Arctic sea-ice extent"
field: other
subfield: "earth science / sea ice"
kind: prediction
checker: "pinned verifier script comparing forecasts with the NSIDC Sea Ice Index monthly September extent"
status: unvetted
review: pending
difficulty: 2
agent_progress: medium
source: curated
citation: "Met Office, Arctic and Antarctic end-of-season report, October 2026 (discusses 2026 SIPN predictions); SIPN Sea Ice Outlook post-season reports (ARCUS)"
source_url: https://www.metoffice.gov.uk/research/approach/monitoring/sea-ice/2026/arctic-and-antarctic-end-of-season-report---october-2026
source_urls: "https://www.metoffice.gov.uk/research/approach/monitoring/sea-ice/2026/arctic-and-antarctic-end-of-season-report---october-2026"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Beat the Sea Ice Outlook median forecast of September Arctic sea-ice extent

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Build a seasonal forecast of mean September Arctic sea-ice extent that is more accurate than the Sea Ice Prediction Network Sea Ice Outlook median, in hindcasts and on the 2027 season.

## Why it is open

September 2026 extent was 5.34 million sq km in the Met Office dataset (13th lowest in NSIDC). SIPN predictions clustered high, the outcome sat near the upper end of their range, and June-July uncertainty ranges barely covered it. Seasonal sea-ice prediction remains an open skill problem.

Source: Met Office, Arctic and Antarctic end-of-season report, October 2026 (discusses 2026 SIPN predictions); SIPN Sea Ice Outlook post-season reports (ARCUS) (https://www.metoffice.gov.uk/research/approach/monitoring/sea-ice/2026/arctic-and-antarctic-end-of-season-report---october-2026)

## Checker

Kind: `prediction`. pinned verifier script comparing forecasts with the NSIDC Sea Ice Index monthly September extent

## Success test

Tier 1: hindcasts for each year the SIO has run, using only data available by 1 June, July or August of that year, with lower mean absolute error than the SIO median for the same month. Tier 2: a forecast for September 2027 time-stamped publicly before 1 July 2027 whose absolute error beats the July 2027 SIO median.

## Why no lab is needed

Public satellite and reanalysis data; compute only.

## Notes

The 2027 label arrives in October 2027, about ten months away; Tier 1 can be checked now. I did not open the 2026 SIPN post-season page itself.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
