# OccBin To Boehl Method Map

Date: 2026-06-15

| method layer | OccBin | Boehl efficient OBC |
| --- | --- | --- |
| regime object | guessed reference/alternative path | candidate spell pair `(l,k)` |
| terminal object | reference-regime linear solution | unconstrained terminal condition |
| computation | backward recursion over guessed regime path | closed-form expected trajectory for candidate spell |
| verification | simulate and check binding/slack conditions | evaluate preprocessed affine inequality conditions |
| BGS use | conceptual baseline for lower-bound switching | tractable medium-scale ZLB transition for filtering/estimation |

Verdict: OccBin must precede Boehl in the derivation chapter, and it does.
