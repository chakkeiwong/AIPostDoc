# D444 Pass 4 Scientific Synthesis

Date: 2026-07-06 HKT

Verdict: `D444_PASS4_EXPANDS_I_L_NODES_GOAL_STILL_ACTIVE`

D443 blocked exact same-object public posterior/output routes. D444 pass 4
keeps the scientific reconstruction frontier open. The new result is that
several lanes now have candidate table-style or figure-style mechanics
outputs, while a smaller number of source-backed nodes remain live and should
be pursued next.

## Appendix I

The official appendix defines the endogenous-QE robustness model in equations
I.1--I.2, reports Tables I.2--I.3, and states that the benchmark model is nested
when the QE feedback coefficients are zero. The package-local Appendix I YAML
contains the QE shock covariances `e_qe_b`, `e_qe_k`, and `e_cbl`, the QE
observables, and the feedback-rule parameters.

The live tension is not that Appendix I is impossible. It is that the
package-local likelihood profile for `sig_qe_k` improves beyond the printed
Table I.3 95 percent endpoint. Current decision: `still_live_transform_scale_or_missing_posterior_node`.
The immediate scientific interpretation is:

Profile improves materially outside printed Table I.3 interval; inspect transformed-coordinate, shock-unit, posterior-draw, and table-reporting possibilities before treating as source inconsistency.

Pass 4 also confirms that D444 has deterministic small-shock IRF arrays for
the Appendix I candidate. These are useful mechanics figures, not posterior
bands and not Figures I.9--I.10.

## Appendix J

The official appendix says that the pre-crisis robustness exercise re-estimates
the model from 1983:I to 2008:III, removes the three Fed balance-sheet shock
processes and their observables from estimation, fixes the QE roots at values
close to the main-sample estimates, and then reports Figures J.11--J.12 as
purchase-shock impulse responses.

The strict package-local J YAMLs match the estimation-removal part: they set
`cbl = 0`, `qe_all = 0`, force the purchase processes to zero, and do not define
`e_qe_b` or `e_qe_k` in the covariance block. Therefore the strict J estimation
YAML is a defensible table-object reconstruction, but it cannot by itself be
the QE-shock IRF object. This is a concrete no-go for shocking `e_qe_k` or
`e_qe_b` inside strict J.

The live and scientifically reasonable new node is `J5`: construct/test a
package-local IRF-only object that uses the strict-J estimated parameters and
sample-window table object, but reintroduces the fixed-root QE purchase shock
processes only for the IRF experiment. That is an almost-replication conjecture,
not a same-object posterior claim.

## Appendix K

The official appendix describes the extended sample, 1983:I--2019:IV, reports
Tables K.6--K.7, and displays QE counterfactual and purchase-shock IRFs in
Figures K.13--K.15. D444 has a mechanics-functional screen from D370 and
deterministic K IRF arrays. Stable/moderate/unstable functional counts from the
screen are:

- stable: 19
- moderately stable: 18
- unstable or ridge-sensitive: 17

The right next move is not to claim posterior convergence. It is to build a
ridge-aware Appendix K candidate table that separates stable functionals from
ridge-sensitive functionals, and then test a no-QE counterfactual extraction
for Figure K.13.

## Appendix L

The official appendix adds borrowing households and private-loan bank assets,
reports Table L.8, and repeats the QE counterfactuals in Figures L.16--L.17.
D444 now ranks the finite contract variants and has 12 deterministic Appendix L
IRF smokes. Contract ranking counts:

- finite conjectural surfaces: 7
- setup no-go variants: 5

The best current L surface is conjectural rather than author-equivalent. The
next live node is a no-QE/counterfactual extraction from the best finite
contract, with the remaining model-contract differences stated explicitly.

## Node Status Table

| node | lane | status | next action |
| --- | --- | --- | --- |
| `I1_sig_qe_k_transform_constraint` | I | `still_live_transform_scale_or_missing_posterior_node` | Profile improves materially outside printed Table I.3 interval; inspect transformed-coordinate, shock-unit, posterior-draw, and table-reporting possibilities before treating as source inconsistency. |
| `I2_endogenous_qe_candidate_table` | I | `candidate_output_but_not_posterior_table` | Use D434/D444 table proxy as best source-root-projected candidate; keep sigma_qe_k tension visible. |
| `I3_author_template_irf_counterfactual_adaptation` | I | `candidate_irf_output` | 3 deterministic I IRF arrays exist; next node is scale-to-published-figure protocol or counterfactual extraction. |
| `J1_endpoint_dual_table_comparison` | J | `candidate_output_corrected` | 4 corrected endpoint proxy rows; 2008Q3 is covariance-frontier nominee, 2008Q2 remains table-label endpoint. |
| `J2_endpoint_irf_template_adaptation` | J | `partial_candidate_and_new_live_node` | 2 strict-J rate-shock IRF arrays exist, but strict J has no QE purchase shocks. Open J5: construct/test source-backed pre-crisis IRF object with fixed-root reintroduced QE purchase shocks. |
| `J5_precrisis_reintroduced_qe_irf_object` | J | `open_new_reasonable_node` | Paper says pre-crisis estimation removes Fed balance-sheet shock processes and observables, but Figures J.11-J.12 are QE purchase-shock IRFs with fixed roots. Test a package-local IRF-only object: strict J estimated parameters plus baseline purchase-shock equations/covariances with root1=0.95/root2=0.85 and no QE observables in likelihood. |
| `J3_endpoint_authority_delta` | J | `partial_candidate_output` | Official text says 1983:I to 2008:III, while table caption says 1983:I to 2008:II; keep both endpoints live until figure-route test distinguishes them. |
| `K1_K2_ridge_aware_functionals` | K | `candidate_output_ranked` | K mechanics screen: 19 stable, 18 moderately stable, 17 unstable/ridge-sensitive; map stable/moderate subset to Table K.6-K.7 language. |
| `K3_ridge_irf_counterfactual_protocol` | K | `candidate_irf_output_and_counterfactual_still_live` | 3 deterministic K purchase/liquidity IRFs exist; next node is ridge-aware counterfactual/no-QE extraction protocol for Figure K.13. |
| `L1_L2_contract_grid_and_table_candidate` | L | `candidate_output_ranked` | 7 finite conjectural L surfaces and 5 setup no-go variants; use scale_0050 as best finite candidate unless further contract evidence overturns it. |
| `L3_borrower_counterfactual_template_adaptation` | L | `candidate_irf_output_and_counterfactual_still_live` | 12 deterministic L IRF arrays exist; next node is no-QE/counterfactual extraction from best finite contract. |
| `J4_no_go_if_irf_requires_missing_sampler` | J | `concrete_no_go_for_strict_j_same_object_qe_shock_irf` | Do not try to shock e_qe_k/e_qe_b inside strict-J estimation YAML; pursue J5 reintroduced-QE IRF-only object instead. |


## Artifacts

- Source/YAML contracts: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d444_appendix_i_l_best_available_node_expansion_2026_07_06/run/d444_pass4_source_contracts.tsv`
- IRF array summaries: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d444_appendix_i_l_best_available_node_expansion_2026_07_06/run/d444_pass4_irf_array_summary.tsv`
- Node statuses: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d444_appendix_i_l_best_available_node_expansion_2026_07_06/run/d444_pass4_node_status.tsv`

## Nonclaims

- No exact same-object Appendix I--L replication is claimed.
- No posterior convergence is claimed for I--L.
- No published-paper error is claimed from these conjectural nodes.
- Deterministic IRF smokes are mechanics evidence, not posterior-band figures.
- The D444 goal remains active because J5, I1, K counterfactual extraction, and
  L counterfactual extraction remain scientifically reasonable live nodes.
