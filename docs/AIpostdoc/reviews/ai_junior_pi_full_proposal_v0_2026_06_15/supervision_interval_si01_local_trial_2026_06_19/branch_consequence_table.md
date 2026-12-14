# SI-01 Branch Consequence Table

Status:

```text
branch_consequence_table
```

The source-code conflict is preserved as a finite branch family rather than collapsed into the first
plausible correction. The point is not to decide the scientific truth inside this local rehearsal.
The point is to show that branch bookkeeping can continue safely after the first ambiguity.

| branch | source authority | implementation consequence | current decision |
| --- | --- | --- | --- |
| paper-literal branch | paper equation is treated as written | future model file would follow the displayed term if later authorized | keep live |
| code-witness branch | companion code is treated as an implementation witness, not author intent | future model file would follow code convention if later authorized | keep live |
| predecessor-comparator branch | closest predecessor lacks the disputed term or uses a different timing | use as a warning that both paper and code may be extensions | keep live |

No row authorizes `.mod` authoring, YAML authoring, runtime execution, or a singleton corrected-model
claim.
