# Third-party content

## formal-conjectures

`problems/fc/` holds statements and descriptions imported from [google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures) at commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53`, by `tools/import/formal_conjectures.py`.

Copyright 2025-2026 The Formal Conjectures Authors. Licensed under the Apache License, Version 2.0 (the same licence as this repo; see `LICENSE`). The Lean statements, and the descriptions outside the two collections below, are copied unchanged; each problem file adds a header, a success test and a vetting checklist written for this repo, and links to the exact source line.

Two collections are copied only in part. In `problems/fc/oeis/` the source descriptions quote OEIS entries word for word, with their authors' bylines, and OEIS text is CC BY-SA 4.0 (share-alike), so only the Lean statement is copied and the description is linked. `problems/fc/wikipedia/` and `problems/fc/mathoverflow/` are handled the same way, because their descriptions may quote Wikipedia or MathOverflow, which are also CC BY-SA. OEIS problems are titled by their A-number, not by the OEIS sequence name.

## Curated lists

`sources/curated/*.tsv` and the problem files made from them (`problems/<field>/`) were written for this repo. Each row cites the public source that shows the problem is open; those sources keep their own terms, and nothing is copied from them beyond short factual statements of the problem.

## Sources we link to but do not copy

These have no licence that allows copying here, or one that is incompatible with Apache-2.0, so problems from them are linked, not imported:

| Source | Why not copied |
|---|---|
| Left to Solve (`lefttosolve2/open-math-agents`) | no licence file |
| erdosproblems.com | no stated licence (many of its problems are already in formal-conjectures) |
| OEIS | CC BY-SA 4.0, share-alike (the formal-conjectures OEIS problems link to it; see above) |
| Wikipedia | CC BY-SA 4.0, share-alike |
| MathOverflow | CC BY-SA, share-alike |
| Open Problem Garden | licence to be checked |
