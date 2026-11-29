---
id: openproblems-perturbation-prediction-task
title: "Top the Open Problems perturbation prediction leaderboard"
field: bio-med
subfield: "single-cell benchmarking"
kind: prediction
checker: "pinned verifier script: the task's Viash/Nextflow component at a fixed commit, run on the task's standardised datasets and metrics"
status: unvetted
review: pending
difficulty: 3
agent_progress: high
source: curated
citation: "Open Problems in Single-Cell Analysis, Benchmarks index (14 tasks; Perturbation Prediction listed with 6 methods, 1 release); published in Nature Biotechnology 2025"
source_url: https://openproblems.bio/benchmarks
source_urls: "https://openproblems.bio/benchmarks"
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# Top the Open Problems perturbation prediction leaderboard

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Open Problems' perturbation prediction task has only six benchmarked methods and a live leaderboard with no settled winner.

## Why it is open

Opened openproblems.bio and its benchmarks index in Nov 2026: 14 tasks are listed with per-task method counts, perturbation prediction has only 6 methods and 1 release, and the project states methods are re-run automatically as the field evolves. No task page claims a solved state; the site shows no top-method names or run dates, so the leaderboard must be read at submission time.

Source: Open Problems in Single-Cell Analysis, Benchmarks index (14 tasks; Perturbation Prediction listed with 6 methods, 1 release); published in Nature Biotechnology 2025 (https://openproblems.bio/benchmarks)

## Checker

Kind: `prediction`. pinned verifier script: the task's Viash/Nextflow component at a fixed commit, run on the task's standardised datasets and metrics

## Success test

Submit a method as a pull request to the task repository that passes the task's component tests, and rank first on at least half the task's metrics in the next automatic leaderboard run; the method must run end to end from the submitted container.

## Why no lab is needed

All datasets are public and bundled with the task; the contract is input/output only.

## Notes

The input/output contract and containerised runner make this unusually agent-friendly: the checker is the project's own CI. Per-dataset licences vary; check the task's dataset manifest.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
