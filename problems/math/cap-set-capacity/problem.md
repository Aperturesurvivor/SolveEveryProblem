---
id: cap-set-capacity
title: "Cap set capacity lower bound"
field: math
subfield: "additive combinatorics"
kind: construction
checker: "pinned verifier script (checks no three distinct points sum to 0 in F_3^n; admissible-set constructions checked per Tyrrell's framework)"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: curated
citation: "Optimization Constants in Mathematics #4a; Romera-Paredes et al. 2023 (FunSearch); Zhai et al. 2025 (X-evolve)"
source_url: https://teorth.github.io/optimizationproblems/constants/4a.html
source_urls: "https://teorth.github.io/optimizationproblems/constants/4a.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Cap set capacity lower bound

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Improve the lower bound 2.2203 on lim r(n)^(1/n), where r(n) is the largest cap set in F_3^n.

## Why it is open

Page lists 2.2203 (2025) <= C <= 2.756 (Ellenberg-Gijswijt); no 2026 entry.

Source: Optimization Constants in Mathematics #4a; Romera-Paredes et al. 2023 (FunSearch); Zhai et al. 2025 (X-evolve) (https://teorth.github.io/optimizationproblems/constants/4a.html)

## Checker

Kind: `construction`. pinned verifier script (checks no three distinct points sum to 0 in F_3^n; admissible-set constructions checked per Tyrrell's framework)

## Success test

An explicit cap set (or admissible set feeding a known product construction) giving a capacity bound above 2.2203, verified by a pinned checker.

## Why no lab is needed

LLM-guided program search found the last two records.

## Notes

Also: largest cap in F_3^7 (known bounds 236 to 291) is a finite record target.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
