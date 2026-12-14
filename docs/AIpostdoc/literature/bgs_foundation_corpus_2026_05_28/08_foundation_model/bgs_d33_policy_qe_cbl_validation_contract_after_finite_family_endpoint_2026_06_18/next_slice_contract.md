# D33 Next Slice Contract

Date: 2026-06-18

## Next Slice

```text
BGS_D34_SOURCE_TARGETED_POLICY_QE_CBL_VALIDATION_REUSE_AUDIT
```

## Objective

Use existing D21-D24 runtime tables to answer source-targeted local validation
questions before launching any new runtime:

1. Did the ZLB adapter clamp `r` when `rn` fell below the lower bound for the
   covered diagnostic shocks?
2. Did direct exogenous QE shocks move the intended QE observables with the
   intended sign and without CBL contamination?
3. Did direct CBL shocks move `cbl`/`qe_all` with the intended sign and without
   QE contamination?
4. Do the small-shock financial responses give source-consistent local
   mechanism evidence, while staying below the headline-claim boundary?
5. Does benchmark `phi_qeb = phi_qek = 0` explain why `e_r` policy-shock paths
   cannot test endogenous QE feedback?

## Entry Conditions

```text
D32 finite-family endpoint closed
D33 validation contract closed
all eight finite candidates retained
planning-leading candidate remains planning-leading only
```

## Required Outputs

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

## Required Verdict Vocabulary

D34 must separate the following outcomes:

```text
COVERED_LOCAL_SIGN_MEASUREMENT_CHECK_PASSES
SOURCE_INCONSISTENT_ON_COVERED_LOCAL_CHECK
BLOCKED_BY_BENCHMARK_DEFAULT
UNRESOLVED_FROM_EXISTING_RUNTIME_EXTRACTION
OUT_OF_SCOPE_REQUIRES_POSTERIOR_OR_PYDSGE
```

Do not use a generic `fail` label unless the row also states which of these
meanings applies.

## CBL Financial-Channel Proxy Contract

Before reading D21 values as CBL-channel evidence, D34 must predeclare the
minimal internal proxy set and sign expectations:

```text
cbl and qe_all must move one-for-one with the direct CBL shock sign;
eps_qe_b_GDP and eps_qe_k_GDP should remain numerically zero under direct CBL shocks;
mu, n, and lev are internal financial-channel proxies only;
the expected signs of mu, n, and lev must be stated before scoring;
if the existing D21 table cannot adjudicate those signs without new assumptions, mark the row UNRESOLVED_FROM_EXISTING_RUNTIME_EXTRACTION.
```

## Stop Conditions

Stop without new runtime if:

```text
the D21-D24 tables cannot resolve a target because required variables were not extracted
the target requires activating phi_qeb/phi_qek
the target requires pydsge/posterior/counterfactual evidence
any claim would prune candidates or assert branch truth
the CBL financial-channel direction cannot be adjudicated from predeclared variables and signs
```

## Forbidden Claims

```text
NO_FINAL_BGS_MODEL
NO_BRANCH_TRUTH
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_POSTERIOR_COUNTERFACTUAL_REPLICATION_CLAIM
NO_HEADLINE_QE_DISINFLATION_CLAIM
```
