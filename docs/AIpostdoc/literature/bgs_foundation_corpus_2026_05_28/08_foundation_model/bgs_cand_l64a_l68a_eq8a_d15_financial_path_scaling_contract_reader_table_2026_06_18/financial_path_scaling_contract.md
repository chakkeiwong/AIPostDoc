# D15 Financial Path Scaling Contract

Date: 2026-06-18

Candidate: `cand_l64a_l68a_eq8a`

## Purpose

D15 converts the D13/D14 financial-normalization evidence into a reusable
reader contract for dynamic-path diagnostics. The contract is required before
any future interpretation of D12-style financial paths, because the raw
financial variables are source-normalized log-linear or shadow-value objects
under large diagnostic monetary-policy shocks.

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | LOW: D15 uses D12 dynamic paths plus D13/D14 extraction evidence, not a new model baseline. |
| proxy metric risk | CONTROLLED: raw `mu`, `n`, and `lev` magnitudes are diagnostics only, not promotion criteria for BGS correctness. |
| missing stop condition | CONTROLLED: stop if D15 would require source/YAML edits, new runtime, candidate pruning, or policy/QE/BGS claims. |
| unfair comparison risk | LOW: D15 compares each path to its own shock size and binding state; it does not compare branches. |
| hidden assumption risk | RECORDED: `sig_r=0.3` is taken from the existing BGS YAML and used only as a shock-size scale. |
| stale context risk | CONTROLLED: D15 cites saved D12-D14 artifacts produced on 2026-06-18. |
| artifact-answer mismatch | PASS: the required artifacts directly answer whether D12 can be reread through a scaling contract. |

Execution may proceed because the plan is a no-new-runtime documentation and
diagnostic-interpretation step whose artifacts answer the stated question.

## Contract

Every future path table for this candidate family must report:

| required field | reason |
| --- | --- |
| shock value | distinguishes diagnostic shock ladder entries. |
| shock multiple relative to `sig_r=0.3` | prevents a 4-6 sigma diagnostic shock from being read as a small policy IRF. |
| binding count | identifies whether OccBin lower-bound regime switching affects the path. |
| first binding period when available | separates impact, delayed, and persistent lower-bound episodes. |
| actual policy rate `r` and notional rate `rn` distinction | avoids confusing clamped actual rates with unconstrained policy-rule rates. |
| raw `max_abs(mu)`, `max_abs(n)`, and `max_abs(lev)` | preserves the D12 financial magnitude diagnostic. |
| per-absolute-shock ratios | separates scale from shape or branch defects. |
| diagnostic/non-IRF label | prevents policy, QE, or BGS correctness overclaims. |

## Variable Interpretation

The financial variables in the D12-D14 ladder are not reader-ready economic
IRFs.

- `mu` is the bank incentive multiplier object tied to NRP-011 and is nearly a
  one-for-one copy of `nu_k` under the `e_r`-only paths because `lamb_k=0` and
  `LAMB_K/(LAMB_K-NU_K)=1.01213202621913`.
- `nu_k` is source-normalized by the small steady-state excess-return object
  `NU_K=0.0110799381576251`, which creates large raw coefficients after
  division.
- `n` is bank net worth in the linearized financial block. Its impact response
  in D12 mostly comes through the aggregate/surviving-bank net-worth law, not
  entrant net worth.
- `lev` is a financial diagnostic variable. Its raw scale should be read with
  the same caution as `mu` and `n`.

## Reader Rules

1. A nonbinding path with a large `mu` response is not automatically a source
   defect if the per-shock ratio matches the D10/D11 ladder.
2. A binding path should be checked for smooth ratio taper caused by the lower
   bound clamping the actual rate.
3. A path table using only `e_r` does not test the capital-divertibility shock
   channel because `lamb_k` remains zero in the saved D12-D14 evidence.
4. No L64/L68 branch should be pruned from a magnitude table alone.
5. No table under this contract validates policy IRFs, QE transmission, pydsge,
   branch truth, final BGS correctness, estimation, likelihood, or posterior
   behavior.

## Required Non-Claims

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_NEW_RUNTIME
NO_CANDIDATE_FAMILY_PRUNING
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
