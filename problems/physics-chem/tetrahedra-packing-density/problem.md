---
id: tetrahedra-packing-density
title: "Denser packing of regular tetrahedra than 4000/4671"
field: physics-chem
subfield: "soft matter / packing"
kind: construction
checker: "pinned verifier script (exact rational separating-axis overlap test over the periodic cell)"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Chen, Engel, Glotzer, Dense crystalline dimer packings of regular tetrahedra, arXiv:1001.0586 (2010)"
source_url: https://arxiv.org/pdf/1001.0586
source_urls: "https://arxiv.org/pdf/1001.0586"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Denser packing of regular tetrahedra than 4000/4671

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find a packing of congruent regular tetrahedra in 3D space with density above 4000/4671 (about 0.856347), or prove that density optimal.

## Why it is open

The 2010 packing at 4000/4671 is the densest known. The authors show it is maximal within a three-parameter dimer family and only conjecture optimality for small cells (up to 16 tetrahedra). My 2025-2026 search found no denser packing and no proof.

Source: Chen, Engel, Glotzer, Dense crystalline dimer packings of regular tetrahedra, arXiv:1001.0586 (2010) (https://arxiv.org/pdf/1001.0586)

## Checker

Kind: `construction`. pinned verifier script (exact rational separating-axis overlap test over the periodic cell)

## Success test

Hand in a periodic packing: lattice vectors and tetrahedron vertices in exact rational arithmetic. Pass if the pinned checker finds no interior overlaps and the computed density is strictly above 4000/4671.

## Why no lab is needed

Geometric optimisation; compute only.

## Notes

Decades of searches suggest any gain would need cells larger than 16 particles. A proof of optimality is far harder (difficulty 5).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
