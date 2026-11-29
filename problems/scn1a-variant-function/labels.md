# Label rules for `scn1a-variant-function`

Fixed before extraction starts. A row may use only these classes. Changing a rule makes a new problem version.

## What counts as a row

- One row per (variant, source, assay condition). Two cell types, or with and without β subunits, are two rows.
- Included: whole-cell patch clamp (manual or automated) in mammalian cells, and two-electrode voltage clamp in *Xenopus* oocytes. The cell type goes in `assay`.
- Missense variants only. Nonsense, frameshift, splice and in-frame insertion or deletion variants are not entered.
- A row needs a source that reports statistical tests against wild type, unless it is `no_current`.
- Excluded: recordings from neurons (including stem-cell-derived neurons), modelling-only results, and any variant tested only together with a second variant.

## Peak current

`peak_current_pct_wt` is the variant's mean peak current density (amplitude, for oocytes) as a percentage of wild type in the same source and condition. Use a percentage stated in the text or a table, or compute it from the variant's and wild type's means stated in a table or the text, rounded to one decimal place. Never read a value off a plot. If the source states neither, leave it blank.

## Classes

Apply the rules in this order. The first that fits is the class.

1. **`no_current`:** the source states that no measurable sodium current was recorded, or `peak_current_pct_wt` is below 10.0.
2. **`mixed`:** the source reports at least one gain-type change and at least one loss-type change (lists below).
3. **`gain`:** at least one gain-type change and no loss-type change.
4. **`partial_loss`:** at least one loss-type change and no gain-type change, and rule 1 did not apply.
5. **`wt_like`:** no statistically significant difference from wild type in any property the source tested.

The authors' own overall call is not used to pick the class. It is copied into `author_overall` as one of `gain`, `loss`, `mixed` or `none stated`, from the abstract or conclusion.

A change counts only when the source reports it as statistically significant.

**Gain-type changes:** peak current density above wild type; larger persistent or resurgent current; activation shifted to more negative voltages; steady-state inactivation shifted to more positive voltages; slower fast inactivation; faster recovery from inactivation; larger ramp or window current; less slow (or long-term) inactivation.

**Loss-type changes:** peak current density below wild type; activation shifted to more positive voltages; steady-state inactivation shifted to more negative voltages; faster fast inactivation; slower recovery from inactivation; more slow (or long-term) inactivation; more use-dependent loss of current.

If none of the five rules fits, the row is not entered, and the variant goes in the `notes` of the curation PR.

## One label per variant per task

For each task, collect every row for the variant, then:

- **Task A (altered vs `wt_like`):** `altered` if every row is `no_current`, `partial_loss`, `mixed` or `gain`; `wt_like` if every row is `wt_like`. Anything else is a conflict.
- **Task B (`no_current` vs `partial_loss`):** drop `mixed`, `gain` and `wt_like` rows. `no_current` if every remaining row is `no_current`, `partial_loss` if every remaining row is `partial_loss`. Any other mixture is a conflict. A variant with no remaining rows is not in task B.
- **Task C (`gain` vs loss):** drop `wt_like` rows. A `mixed` row counts as `gain` if its `author_overall` is `gain`, as loss if it is `loss`, and is dropped otherwise. Most published gain-of-function SCN1A variants also show some loss-type change, so without this step task C would hold almost no gain variants. `gain` if every remaining row is `gain`, `loss` if every remaining row is `no_current` or `partial_loss`. Any other mixture is a conflict. A variant with no remaining rows is not in task C.

Conflicting variants are excluded from that task's scoring and listed in the scorer's output.

## What the labels mean

They describe what the variant does to the channel in the assay. They are not clinical severity and say nothing about any patient.
