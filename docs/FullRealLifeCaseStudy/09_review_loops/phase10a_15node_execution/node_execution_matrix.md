# Phase 10a Fifteen-Node Research Queue Execution Matrix

Date: 2026-05-17
Target class: `chapter_package_candidate` and `partial_thesis_candidate_input`
Scope: documentation/research artifacts only; no pydsge, no external runtime, no source-code edits,
no production Dynare, no production likelihood, no TFP implementation.

## Evidence Contract

Question: after the earlier ten accepted narrow packages and the accepted frontier-monograph audit,
can the fifteen-node Phase 10a queue add enough organized research substance to justify a Phase 10
candidate synthesis?

Baseline: `frontier_monograph_candidate_v0` and the ten accepted narrow Phase 10a Trial-2 packages.

Primary criterion: each queue node must add or consolidate thesis-useful substance: source
witnesses, derivation logic, hypothesis-world ranking, diagnostic gate design, or tool-design
requirements.

Veto diagnostics:

- a node promotes a paper/code/YAML witness to truth without derivation or support status;
- a node claims corrected BGS model, production Dynare readiness, likelihood/filter readiness, TFP
  readiness, or definitive paper error without gates;
- a node is merely a log bundle or copyedit;
- a node leaves a blocker as terminal when safe hypothesis-world work remains.

What is not concluded: the BGS model is not corrected; no `.mod` file is production-ready; no
real-data likelihood/filter or TFP readiness is admitted; no paper typo is final.

Artifact: this matrix, the node packets below, the Claude review record, and the Phase 10 handoff.

## Source Packets Used

The fifteen-node pass uses the durable case-study fixture and accepted Trial-2 packages:

- `docs/FullRealLifeCaseStudy/00_sources/qe_bgs.pdf`
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`
- `docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv`
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_*`
- `docs/AIpostdoc/reviews/bgs_ai_postdoc_full_execution/phase_10a_*`
- `docs/FullRealLifeCaseStudy/10_final_latex/frontier_monograph_candidate_v0.md`

## Node Status Summary

| Node | Queue target | Executed artifact class | Status for Phase 10 | Key limit |
| --- | --- | --- | --- | --- |
| RQ-ATLAS-01 | original-model atlas | atlas synthesis from accepted model-atlas package | `admitted_partial_input` | not singleton corrected model |
| RQ-NOTE-01 | notation/timing/measurement dictionary | unified typed dictionary and ambiguity map | `admitted_partial_input` | not final notation truth |
| RQ-HH-01 | household primitive derivation | local primitive derivations plus blocked full FOC map | `admitted_local_subclaims` | full C.52-C.57 remains blocked |
| RQ-HH-02 | C.57 world adjudication | non-equivalence proof and surviving worlds | `admitted_local_subclaims` | final typo claim blocked |
| RQ-BANK-01 | C.75 settlement/sign | sign/settlement world ranking | `admitted_partial_input` | final paper-sign adjudication blocked |
| RQ-BANK-02 | C.77 entry law | bank-held/aggregate/shortcut/source worlds | `admitted_partial_input` | no final bug/shortcut claim |
| RQ-REAL-01 | investment coefficient | adjustment-cost coefficient world map | `admitted_partial_input` | full coefficient proof incomplete |
| RQ-REAL-02 | Calvo coefficients | standard-Calvo template world map | `admitted_partial_input` | no final C.67/C.68 coefficient proof |
| RQ-OBC-01 | typed OBC fixture | max/complementarity/product/placeholder contract | `admitted_local_subclaims` | runtime validation blocked |
| RQ-DATA-01 | raw-source parity | CSV/script source-parity docket | `admitted_partial_input` | raw-source parity not proved |
| RQ-DATA-02 | covariance/missingness | observable/covariance/missingness contract | `admitted_partial_input` | likelihood readiness blocked |
| RQ-DYN-01 | Dynare branch promotion | branch-promotion matrix | `admitted_partial_input` | no implementation-ready branch |
| RQ-TFP-01 | likelihood readiness | state-space/likelihood readiness ladder | `admitted_partial_input` | no TFP readiness |
| RQ-SYN-01 | source/synthesis/writing | source-to-claim and dependency map | `admitted_partial_input` | thesis-grade chapters not admitted |
| RQ-TOOL-01 | controller/review protocol | AI-postdoc controller requirements | `admitted_tool_design_input` | not implemented tooling |

## Node Packets

### RQ-ATLAS-01: Original-Model Atlas

Research question: how can the original BGS model be reconstructed as a self-contained equation
atlas for readers?

Actions executed:

- consolidated the accepted branch-conditioned model-atlas package;
- mapped major equation families to economic roles;
- separated paper/YAML/diagnostic/source witnesses from primitive truth;
- preserved a branch-portfolio interpretation rather than a singleton model.

Admitted partial substance:

- the model has household, real-side, banking, policy/OBC, shocks, measurement, data, Dynare
  candidate, and TFP-readiness fronts;
- the accepted atlas package proves that a durable branch-conditioned evidence object exists;
- accepted narrow packages supply local theorem fragments, not a full model.

Rejected worlds:

- `ATLAS-W3-SINGLETON-CORRECTED-MODEL`: rejected for now because unresolved forks remain across
  household, banking, OBC, data, and implementation gates;
- `ATLAS-W5-DYNARE-READY-MODEL`: blocked by missing steady-state, determinacy, OBC runtime, and
  data gates.

Contribution to Phase 10: supports a partial thesis chapter explaining the current model frontier
and why a portfolio of candidate worlds is the correct research object.

### RQ-NOTE-01: Unified Notation, Timing, Units, And Measurement Dictionary

Research question: what typed dictionary spans household, real side, banking, OBC, data, Dynare,
and TFP?

Actions executed:

- merged local dictionaries from the household, banking, real-side, policy/OBC, data, Dynare, and
  TFP packages;
- marked every important symbol as economic object, timing object, data object, diagnostic object,
  or implementation-gate object;
- converted ambiguous notation into hypothesis-world nodes.

Typed dictionary core:

| Symbol | Object | Current status |
| --- | --- | --- |
| `gamma` | gross deterministic growth trend | `proved_local` role in habit normalization and capital-share identities |
| `h` | external habit parameter | `cited_witness`; C.57 coefficient remains branch-dependent |
| `c_t` | consumption object | `review_debt` for global normalization, local current-trend identity admitted |
| `q_t`, `q_t^b` | capital and bond price deviations | `cited_witness` and diagnostic branch variables |
| `K_b`, `B_b` | bank-held capital and bond positions | `cited_witness`; C.77 branch depends on bank-held vs aggregate interpretation |
| `N`, `D`, `L^q` | bank net worth, deposits, central-bank liquidity | `proved_local` in C.76 substitution; CBL scaling remains data/scale review debt |
| `r`, `rn`, `x_bar` | constrained rate, shadow/notional rate, lower bound | `proved_local` max/complementarity semantics; runtime OBC blocked |
| final CSV columns | observables and auxiliary series | `proved_by_artifact_check`; raw-source parity blocked |
| branch `.mod` files | diagnostic test instruments | `diagnostic`; not implementation-ready |
| `x_t`, `y_t`, `H`, `R` | state-space and measurement objects | `blocked_contract_fields` until solved branch and covariance policy exist |

Contribution to Phase 10: supports a notation chapter that explains why many apparent typos are
really timing/normalization/world-selection questions.

### RQ-HH-01: Household Primitive Derivation

Research question: can the household block be derived from explicit utility, budget, SDF, habit,
portfolio, and RANK/H2M aggregation primitives?

Actions executed:

- reused the accepted household package for habit-growth and portfolio local propositions;
- made the full primitive gap explicit rather than treating it as terminal;
- separated local subclaims from the full household C.52-C.57 chapter.

Admitted local propositions:

1. If normalized consumption is `c_t^n=C_t/A_t` and `A_t=gamma A_{t-1}`, then lagged habit in
   current units is `(h/gamma)c_{t-1}^n`.
2. Quadratic household portfolio adjustment costs generate marginal wedges proportional to
   household asset-position deviations, supporting the structure of C.55-C.56.

Blocked parent claims:

- full consumption Euler equation and stochastic discount factor;
- full RANK/H2M aggregation mapping;
- final C.57 paper typo claim;
- implementation-ready household block.

Contribution to Phase 10: supports a partial household chapter with local derivations and exact
remaining primitive obligations.

### RQ-HH-02: C.57 Witness And World Adjudication

Research question: which C.57 world survives source, normalization, and equation tests?

Actions executed:

- compared the visible paper witness, YAML, and diagnostic branch readings;
- used the household hand derivation to test equivalence under the same normalized variable;
- ran MathDevMCP as a diagnostic equality attempt for the two fractions. MathDevMCP returned
  `unverified`, so the certificate is not used as proof.

Admitted result:

Under the same normalized consumption variable, `h gamma` and `h/gamma` C.57 coefficients are not
generically equivalent. Equality requires special cases such as zero habit or unit trend growth.

Surviving worlds:

| World | Status |
| --- | --- |
| `C57-TYPO-HGAMMA` | strong candidate, not final author-error claim |
| `C57-HIDDEN-NORMALIZATION` | review debt |
| `C57-SOURCE-LAYER` | review debt |
| `C57-GAMMA-ONE-SPECIAL` | rejected as a general solution |

Contribution to Phase 10: supports a proposition/proof section while preserving the final typo
claim as review debt.

### RQ-BANK-01: Banking C.75 Settlement And Sign Proof

Research question: which C.75 sign/settlement world is internally consistent?

Actions executed:

- reused the accepted banking package and sign-world tree;
- ranked paper-positive, YAML-negative, timing-shift, sign-convention, and source-layer worlds;
- kept final paper-sign adjudication blocked pending settlement convention or source TeX.

Admitted partial result:

The primitive banker stochastic-discount-factor route favors the YAML negative-sign world, but this
is not enough to call the paper sign definitively wrong because settlement and source-layer worlds
survive.

Contribution to Phase 10: supports a banking chapter subsection explaining why C.75 is a ranked
hypothesis family, not a terminal blocker.

### RQ-BANK-02: Banking C.77 Entry-Law Worlds

Research question: which C.77 entry asset-base world is defensible?

Actions executed:

- used the banking package to distinguish bank-held, aggregate, market-clearing alias,
  implementation shortcut, source-generation artifact, and code-bug worlds;
- kept code-bug and paper-error interpretations as conclusions only after alternatives fail.

Admitted partial result:

Paper bank-held lagged assets and YAML aggregate asset variables are not generically equivalent
unless an additional market-clearing, aggregation, or source-generation assumption is imposed.

Surviving worlds:

- bank-held entry law;
- aggregate alias under market-clearing restriction;
- implementation shortcut/source-generation world;
- code/model bug world as a last-resort hypothesis.

Contribution to Phase 10: supports a candidate-world table and next tests for the banking/QE
mechanism.

### RQ-REAL-01: Investment Coefficient Derivation

Research question: which investment adjustment-cost coefficient world matches BGS notation?

Actions executed:

- used the accepted real-side package as the source of the investment lag/lead/q structure;
- separated recognizable standard form from coefficient-level admission;
- ranked coefficient worlds involving `betabar`, `betabar*gamma`, `gamma^2`, and `phiss`.

Admitted partial result:

C.58 has the standard investment-adjustment lag, lead, and Tobin's-q structure. The exact BGS
coefficient world remains blocked until the adjustment-cost primitive and normalized timing
convention are written in one notation.

Candidate worlds:

| World | Meaning | Status |
| --- | --- | --- |
| `INV-W1-PAPER-BETABAR` | paper coefficient grouping is literal | review debt |
| `INV-W2-YAML-BETABAR-GAMMA` | YAML effective-forward coefficient is intended | strong diagnostic survivor |
| `INV-W3-GAMMA-NORMALIZED` | paper/YAML differ by normalized time convention | plausible hypothesis |
| `INV-W4-SOURCE-LAYER` | generated source differs from displayed appendix | review debt |

Contribution to Phase 10: supports a real-side chapter subsection and forbids promoting C.58 from
recognizable form to admitted coefficient proof.

### RQ-REAL-02: Calvo Price/Wage Coefficient Derivation

Research question: which price and wage Phillips-curve coefficient worlds survive derivation?

Actions executed:

- used the accepted real-side package to identify C.67/C.68 as standard Calvo objects;
- separated source/literature recognizability from coefficient proof;
- created a coefficient-proof debt list for the next research pass.

Admitted partial result:

C.67/C.68 can be discussed as standard New-Keynesian price/wage Phillips-curve candidates, but
their BGS-specific slopes, indexation terms, and normalization constants are not thesis-admitted.

Candidate worlds:

- paper-literal Calvo coefficients;
- YAML-literal Calvo coefficients;
- standard Smets-Wouters style indexation;
- source-layer/generated-equation world;
- special normalization world.

Contribution to Phase 10: supports a real-side frontier chapter with explicit proof debt.

### RQ-OBC-01: Typed OBC Runtime Fixture Contract

Research question: what typed OBC runtime fixture is needed before C.80 can support implementation
or likelihood claims?

Actions executed:

- used the accepted OBC package and iter09 OBC branches;
- admitted the max/complementarity theorem and product-only counterexample;
- separated mathematical semantics from runtime validation.

Admitted local results:

- `r=max(x_bar,rn)` is equivalent to the typed complementarity system with inequalities;
- product-zero arithmetic alone is not equivalent;
- YAML `r=rn` is best treated as an OBC runtime placeholder world, not an unconstrained Taylor rule;
- DynareMCP literal-max failure is a fail-closed tool limitation, not model evidence.

Contribution to Phase 10: supports a policy/OBC chapter and a future runtime-fixture requirement.

### RQ-DATA-01: Raw-Source Data Parity Docket

Research question: what raw-source parity evidence is missing before final CSV can support
production data claims?

Actions executed:

- parsed the final CSV as semicolon-delimited data;
- verified hash, row/column count, date endpoints, and no literal blanks;
- inspected the static MATLAB script for transform, fill/drop, retime, and write operations.

Observed facts:

```text
sha256 bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows_including_header 188
columns 17
first_data 1-apr-73
last_data 01-Oct-2019
blank_counts all zero
```

Admitted partial result:

The final CSV is a stable final-data witness. It does not prove `T(raw, policy)=final_csv` because
raw sources, vintages, frequency conversion, scaling, missingness, and row drops are not replayed.

Contribution to Phase 10: supports a data chapter that is useful without overclaiming production
data readiness.

### RQ-DATA-02: Measurement Covariance And Missingness Contract

Research question: what measurement covariance, missingness, observable order, and exclusion policy
is needed?

Actions executed:

- compared final CSV columns with YAML observables;
- recorded script operations `fillmissing`, `rmmissing`, `retime`, and date/transform logic;
- separated final observed columns from model observables and likelihood objects.

Admitted partial result:

YAML maps a subset of the final CSV. Final no-blank status does not prove no missing-data policy
because the script includes fill/drop operations before writing the final table. Measurement
covariance and zero-error policy remain undefined.

Contribution to Phase 10: supports an empirical-readiness chapter with a precise blocked
measurement contract.

### RQ-DYN-01: Dynare Branch-Promotion Test Matrix

Research question: what diagnostics could promote or prune each `.mod` branch?

Actions executed:

- counted 17 branch reports and 14 diagnostic `.mod` files;
- used the candidate portfolio and scorecards to classify branch families;
- converted "no `.mod` is possible" into "many diagnostic `.mod` candidates exist, none is
  implementation-ready."

Branch-promotion ladder:

| Gate | Current status |
| --- | --- |
| branch report exists | admitted |
| diagnostic `.mod` exists | admitted for 14 branches |
| source parse/count/timing smokes | admitted for selected branches |
| steady state | blocked |
| determinacy/solution | blocked |
| OBC runtime semantics | blocked |
| data contract | blocked |
| likelihood readiness | blocked |

Contribution to Phase 10: supports a Dynare candidate-portfolio chapter with pros, cons, and next
tests.

### RQ-TFP-01: TFP/Likelihood Readiness Gate Packet

Research question: what state-space contract is required before TFP work?

Actions executed:

- reused accepted TFP/likelihood contract package;
- connected it to accepted measurement and Dynare packages;
- preserved posterior/HMC and production TFP as forbidden until fixed-parameter likelihood parity.

Admitted partial result:

Contract-only TFP planning is useful. Production TFP, posterior/HMC, and real-data likelihood are
blocked because there is no admitted transition system, observation map, covariance policy,
parameter vector, missingness policy, or reference likelihood.

Contribution to Phase 10: supports a readiness chapter and exact next-phase hypotheses.

### RQ-SYN-01: Cross-Package Source, Synthesis, And Writing Scaffold

Research question: how should local packages be integrated without overpromoting them?

Actions executed:

- used the accepted cross-package package and the chapter-depth audit matrix;
- mapped local accepted packages to support statuses and downstream blocked gates;
- created the candidate-thesis label decision: thesis-grade is not justified, but a partial
  thesis candidate is justified.

Label decision:

| Label | Decision | Reason |
| --- | --- | --- |
| `thesis_grade_candidate` | rejected for now | many chapter gates and implementation/data gates remain blocked |
| `partial_thesis_candidate` | selected | coherent local propositions, source witnesses, candidate worlds, and diagnostic portfolio exist |
| `frontier_monograph_candidate` | superseded by partial candidate | frontier v0 plus 15-node pass gives enough scholarly substance for a partial candidate |
| `blocked_dossier` | rejected as too conservative | accepted local packages and candidate worlds can teach a reader |

Contribution to Phase 10: directly authorizes best-current partial candidate assembly, not final
thesis.

### RQ-TOOL-01: AI-Postdoc Controller And Review Protocol

Research question: what controller and review templates are needed to prevent local optimization?

Actions executed:

- reused accepted tool-design closeout package;
- added the candidate-thesis ladder to the controller behavior;
- preserved stop-certificate and stale-acceptance requirements.

Controller rule:

```text
while budget_remaining and safe_frontier_nodes_exist:
    execute_next_research_node()
after budget_exhaustion:
    select strongest honest output label
    assemble candidate if coherent substance exists
    obtain critic review
```

Contribution to Phase 10: supports the tool-design chapter and prevents the old failure where
failed thesis gates suppressed partial synthesis.

## Phase 10a Fifteen-Node Closeout

The fifteen-node budget has been executed as a documentation/research integration pass. The result
is not thesis grade, but it is stronger than a frontier critique target. The correct handoff is:

```text
phase10a_15node_budget: exhausted
safe_scope_respected: yes
corrected_bgs_model: not_admitted
production_dynare: not_admitted
likelihood_filter_readiness: not_admitted
tfp_readiness: not_admitted
phase10_label_recommendation: partial_thesis_candidate
```

