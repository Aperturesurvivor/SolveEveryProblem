---
id: sum-of-three-cubes-114
title: "Sum of three cubes for 114 and the other open n < 1000"
field: math
subfield: "Diophantine equations"
kind: construction
checker: "pinned verifier script (big-integer arithmetic); Lean norm_num also works"
status: unvetted
review: pending
difficulty: 3
agent_progress: low
source: curated
citation: "Wikipedia: Sums of three cubes; Epoch AI FrontierMath Open Problems 'Sum of Three Cubes' (unsolved, Jul 2026); Booker-Sutherland 2021"
source_url: https://en.wikipedia.org/wiki/Sums_of_three_cubes
source_urls: "https://en.wikipedia.org/wiki/Sums_of_three_cubes ; https://epoch.ai/frontiermath/open-problems/sum-of-three-cubes"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Sum of three cubes for 114 and the other open n < 1000

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find integers x, y, z with x^3 + y^3 + z^3 = n for n = 114 (and 390, 627, 633, 732, 921, 975).

## Why it is open

Wikipedia lists these seven as unsolved below 1000; Epoch's page marks 114 unsolved. Last finds were 33 and 42 (2019).

Source: Wikipedia: Sums of three cubes; Epoch AI FrontierMath Open Problems 'Sum of Three Cubes' (unsolved, Jul 2026); Booker-Sutherland 2021 (https://en.wikipedia.org/wiki/Sums_of_three_cubes ; https://epoch.ai/frontiermath/open-problems/sum-of-three-cubes)

## Checker

Kind: `construction`. pinned verifier script (big-integer arithmetic); Lean norm_num also works

## Success test

Explicit integers x, y, z with x^3+y^3+z^3 equal to one of the listed n.

## Why no lab is needed

Pure search; Booker-Sutherland's algorithm is public.

## Notes

Earlier solves needed about a million core-hours, so this mostly rewards better algorithms. A fourth representation of 3 is a related target. FC states the general mod-9 conjecture.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
