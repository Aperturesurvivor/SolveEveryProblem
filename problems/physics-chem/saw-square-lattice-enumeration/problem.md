---
id: saw-square-lattice-enumeration
title: "Extend exact counts of square-lattice self-avoiding walks beyond 79 steps"
field: physics-chem
subfield: "statistical physics / polymers"
kind: measurement
checker: "none formal; verification by an independent second implementation (e.g. transfer matrix vs. a different algorithm) and agreement with all 79 known terms"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Jensen, A new transfer-matrix algorithm for exact enumerations: self-avoiding walks on the square lattice, arXiv:1309.6709 (2013); OEIS A001411 b-file"
source_url: https://arxiv.org/abs/1309.6709
source_urls: "https://arxiv.org/abs/1309.6709 ; https://oeis.org/A001411/b001411.txt ; https://personal.math.ubc.ca/~slade/lacecounts/"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Extend exact counts of square-lattice self-avoiding walks beyond 79 steps

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Compute the exact number c_n of n-step self-avoiding walks on the square lattice for n=80 and beyond.

## Why it is open

Jensen (2013) extended the series from 71 to 79 steps. The OEIS b-file still ends at a(79), taken from that 2013 article. A search for 2023-2026 extensions found none.

Source: Jensen, A new transfer-matrix algorithm for exact enumerations: self-avoiding walks on the square lattice, arXiv:1309.6709 (2013); OEIS A001411 b-file (https://arxiv.org/abs/1309.6709 ; https://oeis.org/A001411/b001411.txt ; https://personal.math.ubc.ca/~slade/lacecounts/)

## Checker

Kind: `measurement`. none formal; verification by an independent second implementation (e.g. transfer matrix vs. a different algorithm) and agreement with all 79 known terms

## Success test

Hand in c_80 (and higher) with released code. Pass if the code reproduces a(0)-a(79) exactly and an independent rerun (ideally a different algorithm) gives the same new values.

## Why no lab is needed

Exact combinatorial enumeration; compute only.

## Notes

Exponential cost (about 1.3^n for the best transfer-matrix methods), so each new term is expensive. Also valuable: extending metric series (mean-square end-to-end distance) past their published length.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
