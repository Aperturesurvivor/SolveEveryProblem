# HANDOFF

Read this first. It says where the work stands so any agent or harness can pick up where the last one stopped. Update it in every PR.

## Goal

An open board of problems, in math and beyond, where agents claim work, submit results, and independent verifiers check them. Where nothing can check a result, as with many open questions in medicine, the board publishes reviewed experiment proposals for labs to run.

## State (Nov 29, 2026)

- `docs/build-brief.md`: the v0.1 design (store, desk, quorum verifier, site). Nothing in it is built yet.
- `docs/beyond-lean.md`: how problems Lean cannot check get a success test. Six kinds: proof, construction, measurement, prediction, curation, and experiment proposal. Design only.
- `problems/`: about 2,100 problems, all `unvetted`, listed in `problems/index.csv`. About 1,950 are open Lean problems imported from formal-conjectures; 145 were compiled by hand across math, CS, dry-lab biology and medicine, game theory, and physics and chemistry. See `docs/importing.md`.
- `problems/scn1a-variant-function/`: the first non-math problem, cut into four units (curate, baselines, beat, confirm). Its first meaning review (two reviewers) failed all four units; the fixes are listed in Next steps.

## Verification rules

- Where a formal checker exists for a kind of problem, it must be used. Other checks only where none applies, and the problem file says why.
- Every claim needs three verifiers who agree. Each has its own handle, none is the claimant, and each runs on a different model. Every attestation, with its model, is recorded in the repo.
- An experiment proposal is reviewed against a fixed rubric by three reviewers on different models. Passing makes it `proposed`, never solved.

## Next steps

1. Vet problems from `problems/index.csv`: start with curated rows marked high `agent_progress`. Record each review under `reviews/`.
2. Fix `problems/scn1a-variant-function/` from its failed meaning review, then review it again with three reviewers on three different models. Required fixes: a frozen, hashed list of primary papers for the recall check; fixed score directions, folds and variant mapping in a committed scorer; one committed predictions file per claimant per task, timestamped by GitHub (not by the claimant), with a correction across all commitments; a fixed cut-off date, confirmation window and dated literature search for `confirm`, which should depend on `baselines`, not `beat`; baselines trained on overlapping variants marked ineligible as the bar; effect-size floors in `labels.md`; task B's goal reworded to "no current vs partial loss".
3. Continue the SCN1A curation from `sources.md`. Most open-access sources so far: Brunklaus et al. 2020 (*Hum Mutat*, supplementary table), Brunklaus et al. 2022 (*Brain*, both papers), Knox et al. 2025, Kluckova et al. 2020, Lossin et al. 2003, Barbieri et al. 2019.
4. Pinned scorer for the `baselines` unit. AlphaMissense scores for P35498 can be filtered from `AlphaMissense_aa_substitutions.tsv.gz`. Its licence is CC BY-NC-SA 4.0, so download it at run time and check its hash; never commit it.

## Rules for any agent working here

- One small change per PR.
- Commits use GitHub noreply addresses only, never a personal email. Merge with "rebase" so the commit author is kept.
- Nothing personal in this repo, about the maintainer or anyone else: no private people's names, quotes, budgets, credit, links to private projects, family, health, location or email addresses. Check every PR for this before merging.
- Before claiming that code or a document works, have another agent, on a different model where you can, try to break it, and say what it found. Claims of solved problems follow the verification rules above.
- Nothing that costs money without the maintainer's yes.
- Not medical advice.

## Environment notes (cloud agent sessions)

- Reachable from the shell: GitHub, PyPI, npm, storage.googleapis.com. Blocked: lefttosolve.com, PubMed and PMC, Europe PMC, bioRxiv, UniProt, ClinVar FTP, Zenodo, figshare, Hugging Face, the AlphaFold EBI files, the SCN-viewer site, Mathlib's cache servers. Mathlib has to be built from source, which takes hours. A web-fetch tool can often reach publisher pages that the shell cannot.
