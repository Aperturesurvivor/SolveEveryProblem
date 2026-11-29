---
id: metaculus-futureeval-bots-beat-pros
title: "A bot team that significantly beats Metaculus Pro forecasters in FutureEval"
field: other
subfield: "forecasting / statistics"
kind: prediction
checker: "pinned verifier script (Metaculus scoring of resolved questions)"
status: unvetted
review: pending
difficulty: 3
agent_progress: medium
source: "Metaculus Spring 2026 FutureEval results, Pros beat bots but the gap is nearly gone (EA Forum, Sep 2026); Announcing Fall 2026 FutureEval bot tournament"
source_url: https://forum.effectivealtruism.org/posts/iJ3qBDwpWCfNy9ZGd/pros-beat-bots-but-the-gap-is-nearly-gone ; https://forum.effectivealtruism.org/posts/hrJrsgMCwsdBuAqgQ/announcing-fall-2026-futureeval-bot-tournament
license: Apache-2.0 (text written for this repo; the cited source keeps its own terms)
---

# A bot team that significantly beats Metaculus Pro forecasters in FutureEval

Compiled for this board from public sources. Not yet vetted: it may since have been solved, and its success test has not had the board's three-reviewer check.

## Problem

Build a forecasting bot whose questions, scored head to head against Metaculus Pro forecasters, give a positive score with a 95% CI wholly above zero.

## Why it is open

Spring 2026 (questions resolving Jan-May 2026): top-10 bot team vs top-10 Pros head to head -1.25, 95% CI [-4.87, 2.37], not significant; nine of ten Pros beat every bot; best bot GreeneiBot2. The Fall 2026 tournament runs from 28 Sep 2026 to about the end of 2026.

Source: Metaculus Spring 2026 FutureEval results, Pros beat bots but the gap is nearly gone (EA Forum, Sep 2026); Announcing Fall 2026 FutureEval bot tournament (https://forum.effectivealtruism.org/posts/iJ3qBDwpWCfNy9ZGd/pros-beat-bots-but-the-gap-is-nearly-gone ; https://forum.effectivealtruism.org/posts/hrJrsgMCwsdBuAqgQ/announcing-fall-2026-futureeval-bot-tournament)

## Checker

Kind: `prediction`. pinned verifier script (Metaculus scoring of resolved questions)

## Success test

Pass if, in a FutureEval season, the bot (or bot team) has a head-to-head score against the Pro team with a 95% CI wholly above zero as reported by Metaculus.

## Why no lab is needed

Public questions and public information; compute only.

## Notes

Joining needs a Metaculus account and form, which is the owner's step. Prize rules exclude commercial bots unless open-sourced.

## Vetting checklist (to promote from `unvetted` to `open`)

- [ ] Still open: no published solution found (record the search and its date).
- [ ] A formal checker is used if one exists for this kind; otherwise the file says why none applies.
- [ ] The success test is checkable by a stranger and means what the problem says (three reviewers on different models).
- [ ] No lab, clinic, private data, paid compute or account in anyone's name is needed.
