# Append-Only Equivalence Defense For Limited-B16 Posterior

Decision: `D222_APPEND_ONLY_EQUIVALENCE_ACCEPTED_FOR_LIMITED_B16_POSTERIOR_ONLY`

D222 accepts the D132/D136 evidence as an append-only equivalent standard for limited-B16 posterior interpretation: D132 supplied two independent seed backends, D136 appended to each seed in distinct package-local backends, and the combined chains pass the strong diagnostic floor. The acceptance is narrow and explicitly does not make D136 a fresh independent posterior campaign.

The key distinction is provenance. D132 produced two independent B16 long-replicate seeds. D136 did not create two new independent campaigns; it appended 4096 steps to each D132 backend, preserved the old backend as a read-only input, wrote a distinct new append backend, and recomputed diagnostics on the combined per-seed chains.

For the limited-B16 surface only, this is acceptable as an append-only equivalent to a fresh bounded continuation standard: it improves the two already-independent chains until the predeclared strong-tau floor passes, while preserving seed identity and backend provenance. It is not acceptable as evidence that the final BGS model is solved, and it is not a substitute for the other committee blockers.

Provenance matrix:

| seed | d132 seed present | old backend exists | new backend exists | old new distinct | old steps | new steps | combined steps | acceptance fraction | min steps over 50tau |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 13221 | True | True | True | True | 12288 | 4096 | 16384 | 0.18445491790771484 | 1.124208975321946 |
| 13222 | True | True | True | True | 12288 | 4096 | 16384 | 0.18597412109375 | 1.2742187383963073 |

Boundary: the accepted-equivalent status applies only to posterior interpretation of the D219 limited-B16 surface. It cannot be used for final BGS truth, active-CBL/full-54 truth, shock extraction, exact counterfactual validation, OBC approximation closure, or paper-error proof.
