---
id: labs-optimality-n67
title: "Prove the optimal low-autocorrelation binary sequence energy for N=67"
field: physics-chem
subfield: "statistical physics / Bernasconi model"
kind: proof
checker: "pinned verifier script for the claimed sequence's energy; optimality via a partitioned branch-and-bound whose subproblem list and per-subproblem results are released so an independent rerun can check any subset"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: "Packebusch and Mertens, Low Autocorrelation Binary Sequences, J. Phys. A (2016), arXiv:1512.02475; arXiv:2504.00987 (2 Apr 2025), GPU memetic tabu search"
source_url: https://arxiv.org/abs/1512.02475 ; https://arxiv.org/html/2504.00987v2
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Prove the optimal low-autocorrelation binary sequence energy for N=67

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Determine and certify the minimum sidelobe energy E=sum_k C_k^2 over all +-1 sequences of length 67 (the Bernasconi model ground state).

## Why it is open

Optimality is proven only for N<=66 (all-sequences) and N<=119 (skew-symmetric). arXiv:2504.00987 (Apr 2025) restates N<=66 as the proven range and notes N=66 took about 55 days on 248 cores. A search for 2025-2026 exhaustive results at N=67 or 68 found none.

Source: Packebusch and Mertens, Low Autocorrelation Binary Sequences, J. Phys. A (2016), arXiv:1512.02475; arXiv:2504.00987 (2 Apr 2025), GPU memetic tabu search (https://arxiv.org/abs/1512.02475 ; https://arxiv.org/html/2504.00987v2)

## Checker

Kind: `proof`. pinned verifier script for the claimed sequence's energy; optimality via a partitioned branch-and-bound whose subproblem list and per-subproblem results are released so an independent rerun can check any subset

## Success test

Hand in a length-67 sequence with energy E* (checked by a pinned script) and a released exhaustive branch-and-bound run (code, prefix partition, per-partition minimum). Pass if an independent rerun of a random 5% sample of partitions reproduces their results and the code is reviewed; full pass when a second group reproduces all partitions.

## Why no lab is needed

Exhaustive combinatorial search; compute only.

## Notes

Cost: runtime scales as about N*1.73^N, so N=67 needs roughly 1.8 times the N=66 effort, i.e. hundreds of thousands of core-hours. This costs money, so get the owner's go-ahead before spending. Better bounding (tighter lower bounds, GPU) is itself progress.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
