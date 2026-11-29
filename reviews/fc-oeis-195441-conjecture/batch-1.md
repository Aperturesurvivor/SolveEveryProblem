# fc-oeis-195441-conjecture: vetting batch 1

| Item | vet-1 | vet-2 | vet-3 |
|---|---|---|---|
| 1 Still open | PASS (tracker only) | PASS | PASS (provisional) |
| 2 Formal checker (Lean) | PASS | PASS | PASS |
| 3 Success test | PASS | PASS | PASS |
| 4 No lab or paid compute | PASS | PASS | PASS |

- Item 1: the OEIS entry still marks the claim as a conjecture, and formal-conjectures tags it `research open`. No reviewer could run a literature search, so promotion waits on one, recorded with its date.
- Item 3: each reviewer re-implemented the Lean definition of `a` (the lcm of the denominators of C(n+1,k)·B_{n+1-k}, k = 1..n+1) independently and found that the solutions of a(n-1) = rad(n+1) are exactly {3, 5, 8, 9, 11, 27, 29, 35, 59} below 90, 400 and 500 respectively. So the formal statement matches the description and is not false at small n. This is a sanity check, not a proof.
- The statement is a closed proposition, so the `answer` loophole does not apply; a tenth solution would be a valid refutation.
