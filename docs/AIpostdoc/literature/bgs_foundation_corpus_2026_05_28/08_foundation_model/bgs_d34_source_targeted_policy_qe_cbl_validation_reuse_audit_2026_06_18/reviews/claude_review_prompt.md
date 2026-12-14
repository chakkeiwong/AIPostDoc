# Claude Review Prompt: D34 Source-Targeted Reuse Audit

You are a read-only skeptical reviewer. Do not edit files. Review the D34
package for scientific overclaim risk, evidence-contract mismatch, and whether
the proposed D35 next frontier is justified.

Relevant files:

- `docs/plans/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_plan_2026_06_18.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/source_targeted_reuse_audit.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/d21_qe_cbl_sign_orthogonality_table.tsv`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/d23_d24_zlb_adapter_reuse_table.tsv`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/zero_feedback_blocker_note.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/cbl_financial_channel_proxy_contract.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/d34_close_record.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d34_source_targeted_policy_qe_cbl_validation_reuse_audit_2026_06_18/senior_pi_readout.md`

Review questions:

1. Does D34 correctly limit D21-D24 reuse to local adapter/sign/measurement
   checks?
2. Does D34 avoid overclaiming final BGS model, branch truth, QE transmission,
   CBL policy validation, pydsge validation, posterior/counterfactual
   validation, or headline QE disinflation replication?
3. Is the zero-feedback blocker stated correctly given `phi_qeb = phi_qek = 0`?
4. Is the CBL financial-channel proxy contract acceptable as internal local
   evidence only?
5. Is the proposed D35 frontier, activated endogenous QE feedback diagnostic or
   executable-semantics gate, the right next debugging step?

Return one of:

```text
ACCEPT_WITH_LIMITS
PATCH_REQUIRED
REJECT_OVERCLAIM
```

If patch required, list exact files/sections and concise changes.

