---
id: gw-new-candidates-o4-open-data
title: "Find significant new binary-merger candidates in public LIGO-Virgo O4 data"
field: physics-chem
subfield: "astrophysics / gravitational waves"
kind: measurement
checker: "pinned public pipeline (e.g. PyCBC or GstLAL with released configuration and background estimate) rerun on GWOSC data"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "LVK, GWTC-5.0 (arXiv:2605.27225v3, Jun 2026); GRAWITA 2026 talk with GWOSC release schedule"
source_url: https://arxiv.org/pdf/2605.27225
source_urls: "https://arxiv.org/pdf/2605.27225 ; https://indico.ict.inaf.it/event/3478/contributions/25499/attachments/11548/23851/Barbara-GRAWITA2026-short.pdf"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Find significant new binary-merger candidates in public LIGO-Virgo O4 data

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Run an open search of public O4a or O4b strain data and find compact-binary merger candidates that are significant but absent from the LVK catalogs GWTC-4.1 and GWTC-5.0.

## Why it is open

GWTC-5.0 (Jun 2026) lists 161 O4b candidates with p_astro >= 0.5 and 229 for the reanalysed O4a (GWTC-4.1). O4a data is public, O4b was scheduled for 26 May 2026, and O4c for 16 Dec 2026. For O3, independent groups found events the LVK missed, but I did not open those papers.

Source: LVK, GWTC-5.0 (arXiv:2605.27225v3, Jun 2026); GRAWITA 2026 talk with GWOSC release schedule (https://arxiv.org/pdf/2605.27225 ; https://indico.ict.inaf.it/event/3478/contributions/25499/attachments/11548/23851/Barbara-GRAWITA2026-short.pdf)

## Checker

Kind: `measurement`. pinned public pipeline (e.g. PyCBC or GstLAL with released configuration and background estimate) rerun on GWOSC data

## Success test

Hand in the candidate's GPS time, template parameters, and the full pipeline configuration and background. Pass if an independent rerun on GWOSC strain gives FAR < 1 per year and p_astro >= 0.5, and the event is not in GWTC-4.1, GWTC-5.0 or their released candidate lists.

## Why no lab is needed

All data and pipelines are public; compute only.

## Notes

Hard: the LVK searches are thorough, and new events come mainly from wider template banks (precession, higher modes, eccentricity) or better glitch handling. O4c (Dec 2026) is a fresh target.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
