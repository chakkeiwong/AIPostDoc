# Corenflos v2 Blind Gap Evaluation And Generic Repair Result

Date: 2026-07-22  
Plan: `docs/plans/audit_replicate_corenflos_v2_blind_gap_repair_program_2026_07_22.md`  
Decision: `engineering_pass_scientific_recall_still_incomplete_generic_repairs_applied`

## Blind Evaluation

The post-mechanism-repair Corenflos evaluation used a fresh absent run
directory and the unchanged 149-file source-only corpus. Workers did not see
the BayesFilter answer key, prior reviews, repository plans, or external
sources. Discovery and red-team were distinct fresh local Codex contexts; no
author code was executed.

| Artifact | SHA-256 |
| --- | --- |
| corpus inventory | `ecb30ce70a7212824b89709ac8372d5af17da65267c552acd15023ff610ee8b8` |
| discovery result | `e7289043807f5710c9a449179e80a8e5b288e7cb8b640234c8a240d439a57134` |
| red-team result | `8942dbc47f657e6eb6a094c4d7f256b3e505d5d7262034b1302854b54bef522b` |
| merged result | `e679c72d17193d9fdf0ad76fb754a215e91cf247a96c3f7301a9290bc9c6cc64` |
| reader report | `1b7fbcb73caa142ec16a4d0719dadaaede76455d9ab54e634d5f5be897547baa` |
| integrity manifest | `362469769d19acb1ffd6575ddbfe6a5b735d1250a88f44a4155b9de8b57fdb79` |

The first scorer response was rejected for scientific bookkeeping: it repeated
the old v11 family-status partition without independently mapping the new
`D001`-`D012` ledger to the explicit `R01`-`R17` family definitions. That copied
partition is not treated as a v2 score. A valid v2 recall score remains
`not_established`; the immutable result and the old reference are preserved for
a separately scoped scorer that performs the mapping from the actual v2 ledger.

Discovery inspected 38 unique corpus files, covered all 12 families and all 39
mechanisms, and produced 12 findings. The red-team independently inspected the
same source boundary, dispositioned all 12 findings, supported 11, rejected
`D005`, and added none. The merged ledger contains 11 findings.

`D005` was correctly rejected because the retained `train_vrnn.py` defines both
`resampling_method` and `resampling_neff`; this is a concrete improvement over
the earlier v11 false positive.

## Findings And Remaining Scientific Gaps

The accepted findings are source-review evidence, not runtime results:

| Finding | Result |
| --- | --- |
| `D001` additional-state transport | source-proven high issue; runtime impact unmeasured |
| `D002` particle-spread normalization | source-proven high candidate; finite/nonfinite runtime behavior unmeasured |
| `D003` theory/package scope | source-proven scope limitation |
| `D004` README random-state name | source-proven documentation defect |
| `D006` public-branch dependency closure | source-proven packaging gap |
| `D007` output/protocol/data binding | source-proven reproducibility gap |
| `D008` descriptive comparison and unequal particle budgets | source-proven claim-scope limitation |
| `D009` public VRNN and failure-path tests | supplied-corpus gap; not checked at runtime |
| `D010` Sinkhorn stopping postconditions | source-proven validation omission; no numerical failure claimed |
| `D011` custom-gradient clipping | source-proven derivative mismatch candidate; finite-difference magnitude unmeasured |
| `D012` alternate VRNN interfaces | source-proven alignment uncertainty; no end-to-end execution |

The blind result still does not reliably recover the full 17-family historical
reference. The remaining answer-key-linked gaps include the paper/driver
`0.5 I2` versus `I2` mismatch, first-observation indexing, recurrent-state
transport's complete downstream consequence, Table 1 assembly, absent output
directory creation, finite-epsilon ELBO status, fragmented experiment branches,
and complete Section 5.1/bootstrap scope coverage. These are recorded as recall
gaps, not as permission to add Corenflos-specific detectors.

## Generic Repairs Applied

Three paper-neutral contract defects exposed during this run were repaired:

1. Flat mechanism rows and finding tags now accept and normalize either bare
   IDs or `family.mechanism` IDs.
2. Target/computed role anchors may be subranges covered by a broader declared
   source span; out-of-manifest and out-of-range anchors remain rejected.
3. `source_gap` findings may carry empty role-anchor arrays; `source_proven`
   findings still require nonempty target and computed partitions.

The worker also emitted two envelope defects: an omitted `request_sha256` and a
summary object instead of the required per-family `omission_search` rows. These
were repaired in the run artifact without changing scientific content. They
remain worker-contract adherence risks and should be addressed by future worker
prompt/adapter checks, not by weakening source-bound validation.

No Corenflos identifier, BayesFilter result, expected finding, or paper-specific
test entered production code or synthetic fixtures.

## Checks

## Repair Artifacts

| Artifact | SHA-256 |
| --- | --- |
| `src/dynaremcp/audit/blind_review.py` | `f3d90fe31889b1f157f7429262b56ad4bc8b0105607765e39dc752dc58d1d7d7` |
| `tests/test_audit_blind_review.py` | `7a5297c51bbf4ed9e8ff991537d1249430137469a02b1a516b37576b74e01bb9` |
| plan | `5dd62f30b4fb0df98fbc3dd91fdac5e54ec430e80955617253605dd2690fb6f7` |

| Check | Result |
| --- | --- |
| focused blind-review tests | `32 passed` |
| repeated merged-result validation | accepted twice |
| Python compilation | passed |
| `git diff --check` | passed |
| Audit-Replicate mission validator | accepted |
| author-code execution | none |
| corpus mutation | none |

## Decision And Limits

The generic engineering path is accepted with limits: v2 enforces mechanism
accounting, source receipts, red-team dispositions, and deterministic merge, and
it rejected one prior false-positive finding. Scientific completeness and
universal audit capability remain unestablished because the blind result still
misses or only partially covers several reference mechanisms. No runtime,
gradient magnitude, empirical ranking, exact replication, author-runtime
identity, or BayesFilter equivalence is claimed.

The strict high/critical support condition also requires review: `D002` and
`D006` are high-severity, source-proven-class findings whose stored verdict is
`unsupported`. There are no retained critical findings. This is a result
classification problem to preserve and review, not evidence for a
paper-specific patch.

The correct next action is a new generic omission-recall repair plan, ideally
with paper-neutral synthetic counterexamples for the missed classes and a new
predeclared unseen-paper evaluation. A Corenflos-specific production patch is
forbidden.
