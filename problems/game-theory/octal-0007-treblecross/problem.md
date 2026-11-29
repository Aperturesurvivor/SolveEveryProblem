---
id: octal-0007-treblecross
title: "Ultimate periodicity of Treblecross (octal 0.007)"
field: game-theory
subfield: "combinatorial-games/impartial-games"
kind: construction
checker: "pinned periodicity verifier: an independent program that recomputes G(n) and checks the octal periodicity theorem condition G(n+p) = G(n) for all n0 <= n < 2*n0 + p + t (t = 3 for 0.007)"
status: unvetted
review: pending
difficulty: 4
agent_progress: low
source: curated
citation: "Nowakowski, 'Unsolved problems in combinatorial games', Games of No Chance 4 (MSRI vol. 63, 2015), problem A2; Flammenkamp octal games status page"
source_url: http://wwwhomes.uni-bielefeld.de/achim/octal.html
source_urls: "http://wwwhomes.uni-bielefeld.de/achim/octal.html"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Ultimate periodicity of Treblecross (octal 0.007)

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Decide whether the Sprague-Grundy sequence of the octal game 0.007 (one-dimensional tic-tac-toe, Treblecross) is ultimately periodic, and find its period if so.

## Why it is open

Problem A2 (2015) lists 0.007 among unresolved octal games. Flammenkamp's page (read Nov 2026, with support notes dated July and October 2026) still lists 0.007 as unsettled, with values computed to a domain of about 2^35 heaps and largest nim-value 1769; it counts 8 two-place and 65 three-place octal games unsettled. A Sept 2026 automaton paper (Liang, arXiv 2608.13273) covers only two-digit codes.

Source: Nowakowski, 'Unsolved problems in combinatorial games', Games of No Chance 4 (MSRI vol. 63, 2015), problem A2; Flammenkamp octal games status page (http://wwwhomes.uni-bielefeld.de/achim/octal.html)

## Checker

Kind: `construction`. pinned periodicity verifier: an independent program that recomputes G(n) and checks the octal periodicity theorem condition G(n+p) = G(n) for all n0 <= n < 2*n0 + p + t (t = 3 for 0.007)

## Success test

Hand in n0 and p, and a pinned program; passes if a stranger's run of the program recomputes the sequence up to 2*n0 + p + 3 and confirms the periodicity condition, which by the theorem proves ultimate periodicity.

## Why no lab is needed

Purely computational: nim-sequences of octal games are computed by mex over splits; sparse-space methods make huge heap sizes feasible.

## Notes

Decades of computation have not found a period; an aperiodicity proof would need Lean. Extending the computed range alone is not a solve.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
