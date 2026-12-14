# D139B Claim Target Table

Date: 2026-06-28

Purpose: decide whether the current BGS evidence can challenge any exact
published result. This table uses D139A only as Goal 1 implementation-consistency
evidence for the B16 raw/mode surface.

## Claim Targets

| claim_id | published claim target | source anchor | evidence required to replicate or challenge | current evidence | status |
| --- | --- | --- | --- | --- | --- |
| `BGS-CLAIM-001` | QE/LSAPs lower inflation through a cost-channel mechanism. | Abstract lines 7-16; introduction lines 74-89; Section 5 target named in BGS reading note. | Source-faithful full BGS model; posterior parameter surface; shock/counterfactual extraction; inflation response comparison against the paper's counterfactual; active QE/CBL and ZLB machinery; data/observable/prior/sampler parity; independent implementation check for the same claim surface. | D138/D137 provide a strong-tau-with-limits B16 endpoint, and D139A provides B16 raw/mode likelihood consistency between pydsge and Dynare. No shock extraction, no counterfactual reproduction, no posterior economic interpretation, and no active-CBL/full Section 5 truth are certified. | `published_claim_unverified_under_current_reconstruction` |
| `BGS-CLAIM-002` | LSAPs reduce annual inflation by about 0.9 percent. | Introduction lines 80-83. | Numeric counterfactual reproduction of the paper's annualized inflation measure under the paper's data, posterior, shocks, and counterfactual construction; sensitivity to source/code ambiguities; independent code-path check. | No counterfactual runtime is authorized or completed. D139A is likelihood/objective accounting only and cannot test this magnitude. | `published_claim_unverified_under_current_reconstruction` |
| `BGS-CLAIM-003` | LSAPs increase investment by nearly 8 percent relative to a no-purchase counterfactual. | Introduction lines 83-87. | Same as `BGS-CLAIM-002`, with investment observable/state mapping and no-LSAP counterfactual path. | No shock/counterfactual path exists in accepted evidence. B16 remains a report candidate with limits, not a published counterfactual reproduction. | `published_claim_unverified_under_current_reconstruction` |
| `BGS-CLAIM-004` | QE crowds out consumption by about 1.2 percent at the ZLB through higher real rates. | Introduction lines 89-98. | Posterior/counterfactual reproduction of consumption and real-rate path; ZLB spell treatment; observable/state mapping; source-code parity. | D136/D137 explicitly do not claim posterior moments/economic interpretation, shock extraction, or counterfactual readiness. | `published_claim_unverified_under_current_reconstruction` |
| `BGS-CLAIM-005` | Nonlinear Bayesian estimation fully accounts for the binding ZLB on US data through 2019 and Fed balance-sheet observables. | Abstract lines 7-10; introduction lines 36-50 and 112-124; code registry `CODE-BGS-003`. | Reproduction or faithful audit of author/paper OBC/EnKF/DE-MCMC likelihood, data window, ELB adjustment, sampler, posterior files, and observables; comparison to author code or exact blocker. | Method papers and code witnesses are inspected; D139A uses bounded likelihood/objective replay, not full nonlinear Bayesian author replication. No unbounded posterior/MCMC, exact author-transform parity, or exact large-file replication is claimed. | `local_reconstruction_blocked_for_full_author_replication`; no paper challenge |
| `BGS-CLAIM-006` | The target model combines SW2007 and GK2013 with bank frictions, QE, liquidity injections, and ZLB policy. | BGS Appendix C lines 2235-2240, C.22-C.43, and source registry `SRC-BGS-004`. | Source-to-code mapping and derivation audit of model blocks; exact ambiguity ledger; executable cross-check for relevant blocks. | Foundation corpus, derivation work, YAML/code static inspection, and D139A support a strong local reconstruction of a B16 surface. They do not establish a unique full BGS truth because active `lamb_cbl`, full-54/full Section 5, and backend-best transformed surface remain outside accepted gates. | `partially_supported_local_reconstruction_with_nonclaims`; no paper challenge |
| `BGS-CLAIM-007` | Endogenous QE extension leaves core results intact and nests benchmark exogenous QE when feedback coefficients are zero. | Appendix I lines 3820-3862. | Reproduction of Appendix I posterior/counterfactual tables and nested-rule comparison; active surface bridge for endogenous QE coefficients. | Endogenous QE was source-inspected only. No accepted endogenous-QE runtime or counterfactual result exists. | `published_claim_unverified_under_current_reconstruction` |

## D139B Classification

No row meets the D139B promotion criterion for a published-result challenge.
D139A removes one local implementation-consistency objection for the B16
raw/mode surface, but every published headline target still requires evidence
outside the certified surface.

Current D139B classification:

```text
D139_PUBLISHED_CLAIM_UNVERIFIED_CURRENT_EVIDENCE_INSUFFICIENT_FOR_ACCUSATION
```
