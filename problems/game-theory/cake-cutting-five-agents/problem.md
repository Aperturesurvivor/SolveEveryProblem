---
id: cake-cutting-five-agents
title: "Connected envy-free cake cutting for five agents"
field: game-theory
subfield: "algorithmic-game-theory/fair-division"
kind: proof
checker: "Lean 4 + Mathlib (measure-theory and order support exist, but formalizing the algorithm is heavy); a lower bound can be checked as an adversary construction by a pinned program for fixed eps"
status: unvetted
review: pending
difficulty: 5
agent_progress: low
source: curated
citation: "Hollender and Rubinstein, 'Envy-Free Cake-Cutting for Four Agents', arXiv 2311.02075 (v2 Aug 2025)"
source_url: https://arxiv.org/abs/2311.02075v2
source_urls: "https://arxiv.org/abs/2311.02075v2"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Connected envy-free cake cutting for five agents

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Find an algorithm that computes a connected eps-envy-free division for five monotone agents with poly(log(1/eps)) queries, or prove such an algorithm impossible.

## Why it is open

Hollender and Rubinstein (Nov 2023, v2 Aug 2025) give the first efficient algorithm for four monotone agents, answering Deng-Qi-Saberi (2012) for four agents only, and show PPAD-hardness and poly(1/eps) query bounds for non-monotone valuations. Five or more monotone agents is unaddressed. Searched for 2024-2025 improvements: none found.

Source: Hollender and Rubinstein, 'Envy-Free Cake-Cutting for Four Agents', arXiv 2311.02075 (v2 Aug 2025) (https://arxiv.org/abs/2311.02075v2)

## Checker

Kind: `proof`. Lean 4 + Mathlib (measure-theory and order support exist, but formalizing the algorithm is heavy); a lower bound can be checked as an adversary construction by a pinned program for fixed eps

## Success test

Hand in an algorithm with a Lean-checked correctness and query-count proof, or a lower-bound adversary with a Lean proof; partial tier: a pinned program certifying query lower bounds for specific small eps in a discretized model.

## Why no lab is needed

Mathematical algorithm design and adversary constructions; no data needed.

## Notes

Low agent odds; included because the discretized small-eps tier is checkable.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
