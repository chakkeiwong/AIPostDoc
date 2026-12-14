# BGS D244 Active-CBL Shadow-Omission And Total-Coefficient Model-Design Plan

Date: 2026-06-30

## Objective

Resolve the next source-level active-CBL question after D242: whether the
paper's instruction that the shadow value of central-bank liquidity can be
omitted from later equilibrium dynamics implies a legitimate `NU_CBL=0`
paper-faithful branch, a total-CBL-coefficient reparameterization branch, or
only a robustness/no-CBL branch.

D244 is a derivation and model-design preflight. It must not edit source YAML,
run MCMC, or nominate active-CBL runtime unless the source algebra produces a
specific contract.

## Entry Conditions

- D242 validates the five-object CBL contract and leaves final BGS blocked.
- BGS paper text states that liquidity injections relax the bank incentive
  constraint, that `lambda_CBL=0` means no liquidity effect, that CBL is an
  absolute deviation because steady-state liquidity is zero, and that the
  shadow value of CBL can be omitted because it does not affect the rest of
  equilibrium dynamics.
- The source YAML defines an active `NU_CBL` recursion and uses
  `(lamb_cbl+NU_CBL)*cbl` in the incentive row.
- D131 algebra shows that the YAML total coefficient cannot be zeroed by a
  nonnegative `lamb_cbl` under the audited calibration.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | PASS: the baseline is the paper's bank/liquidity derivation plus source YAML, not posterior behavior. |
| proxy metric | PASS: candidate count or prose length cannot nominate runtime. |
| stale context | PASS: D244 inherits D242 and D131, and treats D243 as report refresh only. |
| hidden assumption | PASS: paper prose is not automatically truth and YAML is not automatically truth; the target is an explicit source/code tension. |
| artifact mismatch | PASS: output must be a source-tension ledger, derivation note, candidate decision table, validator, and optional read-only Claude review. |
| stop condition | PASS: stop if no candidate has all five-object treatment, source support, prior/support implication, and downstream gate list. |

Audit verdict: proceed. D244 can sharpen active-CBL repair options. It cannot
close final BGS or authorize runtime by itself.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which active-CBL model-design branch is most source-faithful after reconciling the paper's shadow-omission note with the YAML `NU_CBL` recursion? |
| baseline | BGS paper text around equations (3)--(7), (C.41), (C.71)--(C.75), Appendix J, source YAML rows 56/66/133/155/204/370, D131 algebra, D242 five-object contract. |
| primary criterion | Produce a decision table classifying paper-shadow-omission, total-coefficient reparameterization, boundary-aware prior, and no-CBL robustness branches with source support, five-object treatments, prior-support consequences, runtime admissibility, and nonclaims. |
| veto diagnostics | branch lacks five-object treatment; branch treats `lamb_cbl=0` as no effect while YAML `NU_CBL` remains active; branch changes Section 5 target without labeling it; branch nominates runtime without downstream gate list. |
| explanatory diagnostics | source-text quote anchors, YAML anchors, D131 total-zero algebra, D242 hypothesis classifications, Claude read-only review if available. |
| nonclaims | no active-CBL repair, no source YAML/data/model edit, no runtime, no posterior validity, no final BGS code, no publication-grade synthetic validation. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d244_active_cbl_shadow_omission_and_total_coefficient_model_design_2026_06_30/` |

## Planned Actions

1. Write source-tension anchors from the BGS paper and source YAML.
2. Write the derivation note comparing:
   - paper-shadow-omission branch;
   - YAML-recursive-`NU_CBL` branch;
   - total-coefficient reparameterization branch;
   - boundary-aware prior branch;
   - no-CBL robustness branch.
3. Write a candidate decision table with all five CBL objects and runtime
   admissibility.
4. Run a validator over the decision table and source anchors.
5. Ask Claude for read-only skeptical review if the local artifacts pass.
6. Write phase result and update the master program.

## Closure Rule

D244 closes as one of:

- `D244_ACTIVE_CBL_MODEL_DESIGN_DECISION_PACKAGE_BUILT_NO_RUNTIME_YET`;
- `D244_ACTIVE_CBL_RUNTIME_NOMINATION_READY_FOR_SEPARATE_AUTHORIZED_PLAN`;
- `D244_ACTIVE_CBL_MODEL_DESIGN_BLOCKED_PENDING_SOURCE_DECISION`.
