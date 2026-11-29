---
id: forecastbench-beat-superforecasters
title: "An automated AI forecaster that statistically beats the superforecaster median on ForecastBench"
field: other
subfield: "forecasting / statistics"
kind: prediction
checker: "pinned verifier script (ForecastBench's own scoring on questions that resolve after submission)"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: "Karger et al., ForecastBench (arXiv:2409.19839); FRI post, LLMs are closing the gap on human superforecasters (29 Jan 2026); Good Judgment, What ForecastBench doesn't measure (yet) (Apr 2026)"
source_url: https://www.forecastbench.org/leaderboards/ ; https://forecastingresearch.substack.com/p/llms-are-closing-the-gap-on-human ; https://goodjudgment.com/what-forecastbench-doesnt-measure/ ; https://epoch.ai/benchmarks/forecastbench
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# An automated AI forecaster that statistically beats the superforecaster median on ForecastBench

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Build a fully automated forecasting system whose overall difficulty-adjusted Brier Index on ForecastBench beats the superforecaster median with a confidence interval that excludes a tie.

## Why it is open

On 29 Jan 2026 FRI reported superforecasters at #1, ahead of the best LLMs by 0.017 Brier points, and projected parity in Nov 2026 (95% CI Jan 2026 to Nov 2027). On the preliminary board of 13 Apr 2026, one DeepMind model sat above the superforecaster median, but on market questions superforecasters led 80.3 to 75.8. I could not read live Nov 2026 rows.

Source: Karger et al., ForecastBench (arXiv:2409.19839); FRI post, LLMs are closing the gap on human superforecasters (29 Jan 2026); Good Judgment, What ForecastBench doesn't measure (yet) (Apr 2026) (https://www.forecastbench.org/leaderboards/ ; https://forecastingresearch.substack.com/p/llms-are-closing-the-gap-on-human ; https://goodjudgment.com/what-forecastbench-doesnt-measure/ ; https://epoch.ai/benchmarks/forecastbench)

## Checker

Kind: `prediction`. pinned verifier script (ForecastBench's own scoring on questions that resolve after submission)

## Success test

Enter the system on the ForecastBench tournament leaderboard. Pass if, once enough questions resolve, its overall Brier Index exceeds the superforecaster median and the leaderboard's 95% CI for the difference excludes zero.

## Why no lab is needed

Questions resolve on public data; needs only compute and public information.

## Notes

Unsure whether parity was already reached in Oct-Nov 2026; check the live tournament board first. If an AI already leads significantly, change the target to the market-question subset. Entering needs an account, which is the owner's step.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
