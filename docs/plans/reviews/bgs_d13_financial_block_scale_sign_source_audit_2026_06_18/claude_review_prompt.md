# Claude Review Prompt: BGS D13 Financial Block Scale/Sign/Source Audit

You are a read-only reviewer. Do not edit files or run commands.

Review the D13 package for BGS candidate `cand_l64a_l68a_eq8a`:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d13_financial_block_scale_sign_source_audit_plan_2026_06_18.md
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d13_financial_block_scale_sign_source_audit_2026_06_18/
```

Context:

- D12 blocked broad dynamic interpretation because `mu` and bank net worth were large.
- D13 claims the `mu` row itself is not a sign/denominator defect because
  `LAMB_K/(LAMB_K-NU_K)=1.01213202621913`.
- D13 claims the large `mu` is mostly large `nu_k`, with `lamb_k=0`, and that
  `nu_k` is amplified by division by `NU_K=0.0110799381576251`.
- D13 therefore recommends no immediate NRP-011/L64/L68 repair and instead
  recommends D14 financial-normalization/shock-size ladder.

Please answer in this format:

```text
VERDICT: PASS_WITH_LIMITS | BLOCK

MUST_FIX:
- ...

LIMITS:
- ...

CHECKS:
- Does the verdict follow from the extracted tables and source row map?
- Does it preserve branch uncertainty and non-claims?
- Is the D14 next boundary scientifically reasonable?
- Any arithmetic/source-mapping inconsistency?
```

Important boundaries:

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
