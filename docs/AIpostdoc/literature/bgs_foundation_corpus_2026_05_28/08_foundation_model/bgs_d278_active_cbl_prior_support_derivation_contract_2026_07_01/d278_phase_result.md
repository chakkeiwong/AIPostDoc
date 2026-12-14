# D278 Phase Result

Date: 2026-07-01

## Verdict

```text
D278_ACTIVE_CBL_PRIOR_SUPPORT_CONTRACT_BLOCKED
```

D278 derives the active-CBL prior/support obstruction.  The YAML-recursive total coefficient is affine in `lambda_CBL`, but the source nonnegative lambda prior maps to a total-coefficient support with a strictly positive lower bound.  Therefore a total coefficient with zero in support is a model change, not an equivalent reparameterization of the source prior.

No runtime branch is nominated yet.  A later runtime preflight requires a scientific target decision between boundary-aware direct lambda and a declared total-coefficient model change.

## Artifacts

- Algebra table: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d278_active_cbl_prior_support_derivation_contract_2026_07_01/run/d278_affine_total_coefficient_algebra.tsv`
- Contract table: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d278_active_cbl_prior_support_derivation_contract_2026_07_01/run/d278_prior_support_contract_decision.tsv`
- Derivation note: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d278_active_cbl_prior_support_derivation_contract_2026_07_01/active_cbl_prior_support_derivation_note.md`
- Result JSON: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d278_active_cbl_prior_support_derivation_contract_2026_07_01/run/d278_active_cbl_prior_support_contract_result.json`
