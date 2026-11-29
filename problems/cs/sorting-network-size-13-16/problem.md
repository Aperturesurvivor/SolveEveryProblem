---
id: sorting-network-size-13-16
title: "Minimum size of sorting networks on 13 to 16 channels"
field: cs
subfield: "algorithms / sorting networks"
kind: construction
checker: "Pinned verifier script: 0-1 principle check over all 2^n binary inputs (trivial for n<=16); lower bounds need a SAT/UNSAT proof checked with DRAT-trim or cake_lpr"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Bert Dobbelaere, Smallest and fastest sorting networks (table)"
source_url: https://bertdobbelaere.github.io/sorting_networks.html
source_urls: "https://bertdobbelaere.github.io/sorting_networks.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Minimum size of sorting networks on 13 to 16 channels

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Close the gap between the best known size (45, 51, 56, 60) and the proven lower bound (43, 47, 51, 55) for comparator sorting networks on n = 13, 14, 15, 16 inputs.

## Why it is open

Dobbelaere table (read Nov 2026): optimal size proven only up to n=12 (35, 39; Harder 2019); n=13 has 45 upper vs 43 lower. No 2025-2026 size improvement found; searched Dobbelaere's pages and arXiv sorting-network papers.

Source: Bert Dobbelaere, Smallest and fastest sorting networks (table) (https://bertdobbelaere.github.io/sorting_networks.html)

## Checker

Kind: `construction`. Pinned verifier script: 0-1 principle check over all 2^n binary inputs (trivial for n<=16); lower bounds need a SAT/UNSAT proof checked with DRAT-trim or cake_lpr

## Success test

Either a comparator list of size below the current record that sorts all 2^n 0-1 inputs, or a DRAT-certified UNSAT proof that no network of size s exists, raising the lower bound.

## Why no lab is needed

Exhaustive search and SAT solving only.

## Notes

Tiers: (1) raise any lower bound by 1 with a certified proof; (2) a smaller network for any n in 13..32; (3) settle n=13.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
