---
id: thomson-problem-records
title: "Thomson problem: lower-energy configurations for specific N"
field: physics-chem
subfield: "statistical-physics / mathematical physics"
kind: construction
checker: "pinned verifier script (EinsteinArena public Python verifier for N=282; for other N a pinned float64 Coulomb-energy evaluator with mpmath recheck)"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Wales, Mackay, Altshuler, Phys. Rev. B 79, 224115 (2009), Cambridge Cluster Database Thomson table N=400-4352; arXiv:2610.08122 (2026), efficient searches for N in the thousands; EinsteinArena paper arXiv:2606.10402 (2026), Thomson N=282 as an active problem"
source_url: http://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson2/table.html
source_urls: "http://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson2/table.html ; https://arxiv.org/pdf/2610.08122 ; https://arxiv.org/pdf/2606.10402 ; http://www-wales.ch.cam.ac.uk/CCD.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Thomson problem: lower-energy configurations for specific N

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find configurations of N unit point charges on the unit sphere with lower Coulomb energy than the best published value for some N not proven optimal.

## Why it is open

Optimality is proven only for a handful of small N. The CCD table (dated 2009-07-21) lists putative minima for N=400-4352, e.g. N=470: 104822.8863243. arXiv:2610.08122 (Oct 2026) beat the Wales tables for essentially all N>=2000 and N=1382, says its own configurations could still be improved, and promises updates to the Cambridge database. EinsteinArena (arXiv:2606.10402, May 2026 snapshot) lists Thomson N=282 with best 37147.29442 and no agent improvement. Searched: CCD pages, arXiv 2025-2026, EinsteinArena.

Source: Wales, Mackay, Altshuler, Phys. Rev. B 79, 224115 (2009), Cambridge Cluster Database Thomson table N=400-4352; arXiv:2610.08122 (2026), efficient searches for N in the thousands; EinsteinArena paper arXiv:2606.10402 (2026), Thomson N=282 as an active problem (http://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson2/table.html ; https://arxiv.org/pdf/2610.08122 ; https://arxiv.org/pdf/2606.10402 ; http://www-wales.ch.cam.ac.uk/CCD.html)

## Checker

Kind: `construction`. pinned verifier script (EinsteinArena public Python verifier for N=282; for other N a pinned float64 Coulomb-energy evaluator with mpmath recheck)

## Success test

Hand in N points (x,y,z) for a stated N. The pinned evaluator normalises each point to the unit sphere and computes E=sum_{i<j}1/|xi-xj|. Pass if E is lower than the best value published for that N (CCD table, arXiv:2610.08122 tables, or the EinsteinArena leaderboard for N=282) by more than 1e-7 relative, confirmed in 50-digit arithmetic.

## Why no lab is needed

Pure global optimisation of a closed-form energy; compute only.

## Notes

Tiers: (a) beat any listed N in 400-1999, where the 2009 table may be weakest now that 2026 work improved N>=2000; (b) beat arXiv:2610.08122 for large N; (c) N=282 on EinsteinArena. Check the Cambridge Landscape Database for updates before claiming.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
