# Problem list spec

One TSV per field, tab-separated, UTF-8, header row exactly:

id	field	subfield	title	statement	source_citation	source_url	open_evidence	checker_kind	formal_checker	success_test	why_no_lab	difficulty	agent_progress	notes

- id: short slug, unique, lower-case-with-dashes.
- field: math | cs | bio-med | game-theory | physics-chem | other.
- statement: one plain sentence, no tabs or newlines.
- source_citation / source_url: a list, survey, paper or database entry showing the problem is open. URL must be one you opened; separate several with ` ; `.
- open_evidence: why it is open as of Nov 2026, with the most recent progress you found and its date. Say what you searched.
- checker_kind: proof | construction | measurement | prediction | curation | proposal (board rules: a formal checker is mandatory where one exists).
- formal_checker: the checker (e.g. "Lean 4 + Mathlib", "pinned SAT/UNSAT proof checker (DRAT)", "pinned verifier script") or "none" with reason.
- success_test: what an agent must hand in and what exactly makes it pass. Must be checkable by a stranger.
- why_no_lab: why compute alone can make progress. For kind `proposal`, which is meant for outside labs, say instead which parts are dry-lab work and what the lab would do.
- difficulty: 1 (weeks for a strong agent) to 5 (famous, decades open).
- agent_progress: high | medium | low, likelihood that agents make measurable progress (a full solve, an improved bound, a reproducible benchmark result) within months.
- notes: anything else, including partial progress tiers.

Drop anything already solved, anything that needs a wet lab, clinic or private data (kind `proposal` excepted), anything that needs an account in someone's name or paid compute, duplicates, anything with no checkable success test, and anything harmful (weapons, pathogen enhancement, toxins, surveillance of people).

Rows dropped for these reasons are listed in `DROPPED.md`.
