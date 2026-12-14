# BGS D18 L64 Source Timing And Financial Signature Explanation Plan

Date: 2026-06-18

Master-program row: `0.859DF`

## Objective

Explain the D17 L64 dynamic signature split by combining existing source timing
evidence for BGS line 64 with D17 lead-versus-L64B path evidence.

## Scientific / Engineering Question

Why does the L64-B printed-positive lagged-deposit-rate branch produce much
larger `mu` and lower `n` ratios than the L64-A planning-leading branch under
the same OccBin monetary-shock diagnostics, and what should the next debug
boundary be?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| L64 source timing derivation | `bgs_historical_predecessor_baseline_2026_06_07/bgs_controlled_candidate_worlds/break_l64_banker_sdf_timing_derivation/` |
| L64 dependency package | `bgs_l64a_sdf_dependency_propagation_2026_06_12/` |
| L64 source/code witness package | `bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_source_code_witness_package_2026_06_10/` |
| D17 comparator runtime | `bgs_d17_one_branch_away_occbin_comparator_preflight_tiny_runtime_2026_06_18/` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d18_l64_source_timing_financial_signature_explanation_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
l64_source_timing_evidence_summary.md
l64_d17_signature_explanation.md
l64_next_debug_decision.md
d18_local_check_record.md
d18_close_record.md
d18_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Explain the D17 L64 signature split and choose the next boundary. |
| baseline/comparator | L64-A planning-leading source/code/timing hypothesis versus L64-B printed-positive stress branch. |
| primary criterion | Produce a source-grounded explanation that maps L64 sign/timing to D17 `mu`, `n`, and related financial ratios without pruning branches. |
| veto diagnostics | source/YAML/model edit; runtime; candidate pruning; branch-truth or BGS-correctness claim. |
| explanatory diagnostics | C.24/C.34/C.37/C.75 timing, YAML line 64, NRP-012--NRP-016 propagation, D17 lead-relative deltas. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE transmission validation, no BGS correctness. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | LOW: D18 uses accepted L64 witness/derivation packets plus D17 runtime outputs. |
| proxy metric risk | CONTROLLED: D17 deltas explain branch pressure only; they cannot prune candidates. |
| missing stop condition | CONTROLLED: stop if explanation would require source/YAML edits, runtime, or truth claim. |
| unfair comparison risk | LOW: D17 compared lead and L64B under identical shocks/adapter/horizon. |
| hidden assumption risk | RECORDED: L64-A remains planning-leading, not source-certified; L64-B remains printed-source stress branch. |
| stale context risk | LOW: D17 evidence is dated 2026-06-18 and L64 witness packages are cited with dates. |
| artifact-answer mismatch | PASS: explanation artifacts directly answer the D18 question. |

Execution is allowed because D18 is no-new-runtime, source-grounded, and
preserves all branch boundaries.

## Forbidden Actions

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_NEW_RUNTIME
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
