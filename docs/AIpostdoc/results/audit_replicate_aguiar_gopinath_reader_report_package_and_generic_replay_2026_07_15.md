# Aguiar-Gopinath Reader Package And Generic Replay Result

Date: 2026-07-15

Milestone: `arc_milestone_11_aguiar_gopinath_table5_runtime_authorization`

Verdict: `NUMERICALLY_VALID_FINITE_SIMULATION_RECONSTRUCTION_WITH_MIXED_COMPATIBILITY`

## Outcome

The Aguiar-Gopinath Table 5 lane now has a reader-facing four-page report,
machine-checkable 29-file package, rendered-artifact readback, and independent
read-only scientific review. The generic controller also accepted a fresh
reviewed-evidence replay of that package with one adapter receipt and five
controller-owned transitions. Neither package verification nor generic replay
executed a model.

The scientific result remains narrow. The accepted `full_v3` run is a
numerically valid finite-simulation reconstruction with paper-beta classifications
of 5 compatible and 5 Monte Carlo inconclusive, code-beta classifications of
6 compatible and 4 Monte Carlo inconclusive, and no discrepant row under the
frozen rule. It is not the paper's theoretical-moment object. The fitted
`sigma_y` and `sigma_c_over_sigma_y` rows remain calibration checks rather than
independent validation.

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Close milestone 11 with limits | Pass: every report number and classification is traceable to frozen source, runtime, uncertainty, and role evidence; the generic controller binds the reviewed package without model execution | Pass: package hashes and 20-process inventory match; JSON/CSV rows are identical; all runtime validations passed; fitted roles are correct; no exact-object language; review agreed | The local comparator estimates finite-sample HP-filtered simulated moments, while the paper reports theoretical moments | Scope and rank exact-same-object bridges, led by a source-faithful theoretical-moment implementation; stop before implementation or runtime authority | Exact theoretical-moment replication, paper correctness, GMM/data replication, author-runtime identity, parameter uncertainty, publication readiness, product capability, or product readiness |

## Package Evidence

The no-model verifier accepted with:

- 29 manifest files and no missing, extra, or hash-mismatched entry;
- 20 process records, 20 runtime payloads, and 20 runtime validations;
- maximum absolute static residual `2.498001805406602e-16`;
- exact JSON/CSV classification-row identity;
- paper beta: 5 compatible, 5 Monte Carlo inconclusive;
- code beta: 6 compatible, 4 Monte Carlo inconclusive;
- zero discrepant rows; and
- both fitted rows classified as calibration checks.

The report PDF has four pages and embedded fonts with Unicode maps. The build
had no LaTeX warnings, overfull or underfull boxes, undefined references, or
errors. Visual inspection and text readback passed after repairing the long
table's continuation header.

Package bindings:

| Artifact | SHA-256 |
| --- | --- |
| Package manifest | `77459bcd5caef6c7d8a96caa2df81bfaa72534721fbdddf685bd7aac91191b09` |
| Package validation | `1cca3c7b436c3e0d98af24034b3e0f981cf6f654e11f485ef541fdf7510782b6` |
| Report PDF | `48d61bb8ad69c7a8cc6ea2d1eec0d09fda736f4c99fe9d09271068752b3ddf8c` |
| Report TeX | `7cca5a6474119686a0d6506f9c3fb6dc0348ee6bf051011af39a68b73744708e` |
| Package verifier | `78b332c5b8fbf05194367c101b143ef324a5396e8c9f65ced03764fdca87c2f3` |
| Review record | `5f369b61d7e4cb52ca6cfd4fe362e6c1c99ac5caf3026e82e4e8b714186600bf` |

## Independent Review

Claude Opus at max effort completed the bounded read-only primary review; no
fallback was used. The gate returned:

```text
REVIEW_STATUS=agreed
VERDICT=AGREE
```

The reviewer found the theoretical-versus-simulated boundary, numerical
summaries, fitted-row roles, beta-sensitivity interpretation, three ledgers,
falsifiers, and nonclaims adequate. This is a review witness, not authority or
scientific proof.

## Generic Controller Replay

The first fresh replay, `v1`, failed closed because the package manifest and
validation did not use the generic adapter's exact `product_readiness`
nonclaim vocabulary. This was an integration-vocabulary defect, not a model,
numerical, or scientific failure. The package was repaired without changing
the implementation or scientific evidence: `product_readiness` was added to
the manifest nonclaims and the validation nonclaim was made explicit. Package
verification then passed again.

The second fresh replay, `v2`, accepted as
`REVIEWED_EVIDENCE_REPLAY_ACCEPTED_WITH_LIMITS` with:

- one non-authoritative adapter receipt;
- five controller-owned transitions;
- 29 controller-recomputed file hashes;
- `model_execution_performed: false`;
- controller scientific status `not_established_by_replay`; and
- product readiness `false`.

Fresh replay bindings:

| Artifact | SHA-256 |
| --- | --- |
| `run_manifest.json` | `a9e2df4b48d5d0b06d816c823f1de6a6f1156a7cdf109ea0c36c0e591a34af1e` |
| `controller_state.json` | `baffabe34217e7bfe5af20f82c4c1d5b1ada1598a91f6b75e1385d2962ee97f5` |
| Adapter receipts | `51be0e9f18a5f02be758212148f63009ea4f56326b9c6a0bef0d8a9d9bde5d48` |
| Transitions | `565e3b9eaa61d2cb22b0b4827cba69a15368110e854119206cefcc01fab15d1e` |
| Limited close | `f11ecdb0b69224a065a15002fdb0d6e61e8d25e65e9f3a28947b9a63b4d39088` |
| Close manifest | `896abd025c6a26b251595f431bf3f6a22e44d3574b28ca97c4db0d6c84ff98f3` |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit at package-manifest write | `e265fa43126d27cc1da1ac6075f36a6cb1a29d97` |
| Command | `CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate reviewed-evidence-replay --paper-id AGUIAR-GOPINATH-2007-TABLE5-REVIEWED-PACKAGE --title 'Aguiar-Gopinath 2007 Table 5 reviewed package replay' --evidence-root /home/chakwong/python/DynareMCP --package-manifest /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/10_report_and_code_package/package_manifest.json --package-validation /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/10_report_and_code_package/package_validation.json --out /tmp/dynaremcp_arc12_aguiar_gopinath_replay_20260715_v2` |
| Environment | Python repository source via `PYTHONPATH=src`; no install or network |
| CPU/GPU status | CPU-only check; GPU intentionally hidden with `CUDA_VISIBLE_DEVICES=-1` |
| Data version | Package manifest SHA-256 `77459bcd5caef6c7d8a96caa2df81bfaa72534721fbdddf685bd7aac91191b09` |
| Random seeds | N/A; deterministic package read and hash validation |
| Wall time | Not captured by the command wrapper; recorded as a manifest limitation |
| Output directory | `/tmp/dynaremcp_arc12_aguiar_gopinath_replay_20260715_v2` |
| Governing plan | `docs/plans/audit_replicate_aguiar_gopinath_reader_report_and_package_2026_07_14.md` |
| Result | `docs/AIpostdoc/results/audit_replicate_aguiar_gopinath_reader_report_package_and_generic_replay_2026_07_15.md` |

## Ledger Separation

- Engineering correctness: package verification, render/readback, review
  binding, and generic replay passed for the frozen reviewed evidence.
- Numerical validity: the preexisting `full_v3` finite-simulation comparator
  passed its stated residual, process, and classification vetoes. Replay added
  no numerical evidence.
- Scientific interpretation: mixed compatibility is defensible for the
  finite-simulation comparator only. Exact theoretical-moment and empirical
  replication remain open.

## Post-Run Red Team

Strongest alternative explanation: broad compatibility may arise because the
Monte Carlo intervals are wide and the simulated object differs from the
paper's theoretical moments, rather than because the local implementation has
recovered the paper's computation.

What would overturn the conclusion: a source-faithful theoretical-moment
implementation or recovered author runtime that produces materially different
moments, or a reproducible defect in the current source-to-code mapping.

Weakest evidence: nine of twenty branch-row classifications are inconclusive,
and the two fitted rows cannot validate the model independently. The generic
replay verifies integration over reviewed evidence, not the scientific result.

## Handoff

Milestone 11 closes `complete_with_limits`. The successor is
`arc_milestone_12_aguiar_gopinath_exact_same_object_bridge_scoping`, governed
by `docs/plans/audit_replicate_aguiar_gopinath_exact_same_object_bridge_scoping_2026_07_15.md`.
That frontier is scoping-only. It does not authorize model authoring, model
execution, another seed or branch, empirical-data work, publication,
promotion, install, network, GPU, or a fourth paper.

