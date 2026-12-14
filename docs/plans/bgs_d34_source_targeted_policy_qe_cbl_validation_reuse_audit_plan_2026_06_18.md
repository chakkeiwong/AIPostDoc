# BGS D34 Source-Targeted Policy/QE/CBL Validation Reuse Audit Plan

Date: 2026-06-18

Master-program row: `0.859DV`

## Objective

Use the existing D21-D24 runtime tables to decide which source-targeted
policy/QE/CBL checks are already covered by local diagnostic evidence and which
checks remain blocked before any new runtime is launched.

This is a debugging-reuse audit, not a final validation run.

## Scientific / Engineering Question

Can the existing D21-D24 evidence validly support any of the next BGS debugging
claims?

1. ZLB/OBC adapter clamp and binding-transition behavior under covered
   diagnostic shocks.
2. Direct exogenous QE observable movement and orthogonality under `e_qe_b` and
   `e_qe_k` shocks.
3. Direct CBL observable movement, QE orthogonality, and predeclared internal
   financial-channel proxy signs under `e_cbl` shocks.
4. Benchmark zero-feedback status for endogenous QE rules when
   `phi_qeb = phi_qek = 0`.

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/
```

Required artifacts:

```text
source_targeted_reuse_audit.md
d21_qe_cbl_sign_orthogonality_table.tsv
d23_d24_zlb_adapter_reuse_table.tsv
zero_feedback_blocker_note.md
reuse_verdict_vocabulary.md
cbl_financial_channel_proxy_contract.md
d34_local_check_record.md
d34_close_record.md
senior_pi_readout.md
```

Optional review artifacts:

```text
reviews/claude_review_prompt.md
reviews/claude_review_result.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which D21-D24 runtime evidence can be reused for source-targeted local policy/QE/CBL debugging checks, and which targets remain blocked? |
| exact baseline/comparator | BGS source anchors, stored BGS YAML, D21 mechanism-shock diagnostics, D23-D24 policy-binding diagnostics, and the D33 validation contract. |
| primary criterion | Every reused check must have a source target, extracted variables, predeclared expected sign/orthogonality, and one of the D33 verdict meanings. |
| veto diagnostics | Generic validation claims by proxy; ignoring zero `phi_qeb/phi_qek`; pruning candidates; claiming final BGS model, branch truth, pydsge validation, posterior replication, empirical replication, or headline QE disinflation replication. |
| explanatory diagnostics | D21 `e_qe_b`, `e_qe_k`, and `e_cbl` rows; D23 binding-transition/clamp summary; D24 D23-reference comparison; YAML QE rules and observables. |
| not concluded | no final BGS model, no branch truth, no candidate pruning, no endogenous QE feedback validation, no pydsge validation, no posterior/counterfactual replication, no headline QE result. |
| preserving artifact | D34 package files and master-program row update. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D34 starts from D33 and D32 finite-family status, not a singleton model. |
| proxy metric risk | CONTROLLED: D21-D24 are reused only for source-targeted local checks with explicit non-claims. |
| missing stop condition | CONTROLLED: stop if extracted variables are absent, if the target requires activated feedback, pydsge, posterior/counterfactual evidence, or if a claim would prune candidates. |
| unfair comparison risk | CONTROLLED: the D21 table covers all eight finite candidates for QE/CBL shocks; D23 covers selected branch-axis comparators and D24 covers reserve combined corners. |
| hidden assumption risk | CONTROLLED: CBL proxy signs are predeclared before scoring; `phi_qeb = phi_qek = 0` is treated as a blocker for endogenous feedback. |
| stale context risk | CONTROLLED: D33 already anchored the source/YAML lines; D34 reads the existing local corpus tables. |
| artifact-answer mismatch | PASS: the planned artifacts answer reuse eligibility, not final BGS correctness. |

Execution may proceed after this audit.

## Required Verdict Vocabulary

```text
COVERED_LOCAL_SIGN_MEASUREMENT_CHECK_PASSES
SOURCE_INCONSISTENT_ON_COVERED_LOCAL_CHECK
BLOCKED_BY_BENCHMARK_DEFAULT
UNRESOLVED_FROM_EXISTING_RUNTIME_EXTRACTION
OUT_OF_SCOPE_REQUIRES_POSTERIOR_OR_PYDSGE
```

## Forbidden Actions And Claims

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_POLICY_IRF_VALIDATION_BY_PROXY
NO_QE_TRANSMISSION_VALIDATION_BY_PROXY
NO_CBL_POLICY_VALIDATION_BY_PROXY
NO_ENDOGENOUS_QE_FEEDBACK_VALIDATION_BY_ZERO_FEEDBACK_RUNS
NO_PYDSGE_VALIDATION
NO_POSTERIOR_COUNTERFACTUAL_REPLICATION_CLAIM
NO_HEADLINE_QE_DISINFLATION_CLAIM
```
