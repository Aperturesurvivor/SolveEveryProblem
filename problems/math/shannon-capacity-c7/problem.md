---
id: shannon-capacity-c7
title: "Shannon capacity of the 7-cycle"
field: math
subfield: "information theory / graph theory"
kind: construction
checker: "pinned verifier script (independence check in the strong power C7^n); Lean 4 formalizations exist for some entries"
status: unvetted
review: pending
difficulty: 2
agent_progress: high
source: curated
citation: "Optimization Constants in Mathematics #9; Polak-Schrijver 2018; five 2026 improvements (Itty et al., Gao, Buys-Polak-Zuiddam, Tandon, Tang)"
source_url: https://teorth.github.io/optimizationproblems/constants/9a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/9a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Shannon capacity of the 7-cycle

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve the lower bound 3.258838705 (or the Lovász upper bound 3.3177) on the Shannon capacity of C7.

## Why it is open

Lower bound improved five times Jul-Oct 2026 (latest Tang, 30 Oct 2026, unrefereed); upper bound unchanged since 1979.

Source: Optimization Constants in Mathematics #9; Polak-Schrijver 2018; five 2026 improvements (Itty et al., Gao, Buys-Polak-Zuiddam, Tandon, Tang) (https://teorth.github.io/optimizationproblems/constants/9a.html)

## Checker

Kind: `construction`. pinned verifier script (independence check in the strong power C7^n); Lean 4 formalizations exist for some entries

## Success test

An explicit independent set of size M in the n-th strong power of C7 with M^(1/n) above the current record, checked exhaustively by a pinned verifier.

## Why no lab is needed

Independent-set search in graph products is pure compute.

## Notes

Lowering the upper bound below Lovász theta would be a major result (difficulty 5).

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
