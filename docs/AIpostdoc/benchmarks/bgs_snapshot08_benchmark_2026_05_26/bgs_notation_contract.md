# BGS Snapshot 08 Benchmark Notation Contract

Date: 2026-05-27

Benchmark lane: BGS failed-case benchmark

Notation substrate inherited from:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/source_grounded_notation_contract.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/notation_provenance_review.md
```

Authority status: audit substrate only. This contract does not authorize derivation completion,
model reconstruction, foundation prose, Snapshot 08 prose, BGS correctness claims, local execution
claims, executable-alignment claims, or AI-PostDoc product-capability acceptance.

Benchmark primary foundation:

```text
BGS-PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB/OBC spine
```

## Benchmark Notation Rows

Benchmark equation mappings below are controlled by the accepted MS04 inventory. The inherited
source/equation columns preserve the v2 notation provenance where available; when MS04 adds a
benchmark equation bridge for a notation ID that was narrower in the inherited notation contract,
the bridge is audit-substrate evidence only and must be checked again in MS06 derivation review
before any displayed equation or prose use.

| notation_id | symbol | benchmark_definition | benchmark_source_ids | benchmark_source_equation_ids_or_locations | inherited_source_ids | inherited_source_equation_ids | source_symbol_if_different | transformation_or_renaming | units_or_timing | benchmark_role | first_allowed_tex_location |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| NOT-001 | `\beta`, `\beta_t` | discount factor; possibly time-varying discount factor in GI/Sims-Wu-style shocks | BGS-SRC-001 | BGS-SEQ-001, BGS-SEQ-002 | SRC-001 | SEQ-001, SEQ-002 | `\beta_t` | Keep `\beta_t` only when source is time-varying; use `\beta` for steady discount factor. | quarterly | primary-core | blocked until derivation/prose gates |
| NOT-002 | `\rho_\beta` | persistence of discount-factor process | BGS-SRC-001 | BGS-SEQ-001 | SRC-001 | SEQ-001 | `\rho` in GI Eq. (15) | Rename to avoid conflict with interest-rate smoothing. | quarterly AR(1) | primary-core | blocked |
| NOT-003 | `\varepsilon_t` | innovation in discount/preference process | BGS-SRC-001 | BGS-SEQ-001 | SRC-001 | SEQ-001 | `\epsilon_t` | Standardize epsilon spelling in prose; preserve source expression in inventory. | time t shock | primary-core | blocked |
| NOT-004 | `u_{c,t}` | marginal utility of consumption | BGS-SRC-002/BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-002, BGS-SEQ-016, BGS-SEQ-019 | SRC-002 | SEQ-002 | `uc` in code | TeX symbol maps to code log variable `uc`; SW/BGS uses remain extension/project mappings. | time t | primary-plus-extension | blocked |
| NOT-005 | `R_t`, `r_t` | actual gross/net/log policy rate; interpretation is source-specific | BGS-SRC-001/BGS-SRC-002/BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-002, BGS-SEQ-004, BGS-SEQ-005, BGS-SEQ-006, BGS-SEQ-010, BGS-SEQ-011, BGS-SEQ-016, BGS-SEQ-020, BGS-SEQ-023 | SRC-001/SRC-002/SRC-003/SRC-005 | SEQ-002, SEQ-004, SEQ-005, SEQ-006, SEQ-010, SEQ-011, SEQ-020, SEQ-023 | `R_t`, `r`, `r_t`, `R^{re}_t`, `R^d_t` | Use `R_t` for gross paper equations and `r_t` for log/net code equations; never conflate without derivation row. | time t, source-specific gross/log/net | primary-plus-extension | blocked |
| NOT-006 | `\Pi_{t+1}` | gross inflation entering Euler equations | BGS-SRC-001/BGS-SRC-002 | BGS-SEQ-002 | SRC-001/SRC-002 | SEQ-002 | `dp(+1)` in code | `dp` is a code inflation/log inflation object; TeX must disclose mapping. | t+1 expectation | primary-core | blocked |
| NOT-007 | `\pi_t`, `\Pi_t` | inflation/log inflation; exact gross/log status is source-specific | BGS-SRC-001/BGS-SRC-002/BGS-SRC-003/BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-003, BGS-SEQ-004, BGS-SEQ-010, BGS-SEQ-014, BGS-SEQ-016, BGS-SEQ-018, BGS-SEQ-020 | SRC-001/SRC-002/SRC-003/SRC-004/SRC-005 | SEQ-003, SEQ-004, SEQ-010, SEQ-018, SEQ-020 | `dp`, `Pi` | Use `\pi_t` for log-linear inflation and `\Pi_t` for gross inflation. | time t, source-specific gross/log | primary-plus-extension | blocked |
| NOT-008 | `X_{p,t}` | price markup / price distortion object | BGS-SRC-002 | BGS-SEQ-003 | SRC-002 | SEQ-003 | `xp` | Direct code-to-TeX rename. | time t | primary-core | blocked |
| NOT-009 | `\iota_p` | lagged price inflation indexation | BGS-SRC-002/BGS-SRC-004 | BGS-SEQ-003, BGS-SEQ-018 | SRC-002/SRC-004 | SEQ-003, SEQ-018 | `LAGP`, `\iota_p` | Direct conceptual mapping. | parameter | primary-plus-extension | blocked |
| NOT-010 | `u_{p,t}` | price markup shock | BGS-SRC-002/BGS-SRC-004 | BGS-SEQ-003, BGS-SEQ-018 | SRC-002/SRC-004 | SEQ-003, SEQ-018 | absent from `dnk.mod` equation 8 except no explicit shock | Mark as source-level; code omission is an alignment gap. | shock | primary-plus-extension | blocked |
| NOT-011 | `Y_t`, `y_t` | output / log output | BGS-SRC-001/BGS-SRC-002/BGS-SRC-003/BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-004, BGS-SEQ-008, BGS-SEQ-009, BGS-SEQ-010, BGS-SEQ-014, BGS-SEQ-015, BGS-SEQ-020 | SRC-001/SRC-002/SRC-003/SRC-004/SRC-005 | SEQ-004, SEQ-008, SEQ-009, SEQ-010, SEQ-015, SEQ-020 | `y`, `Y` | Gross/level/log status must be local to equation. | time t, source-specific level/log | primary-plus-extension | blocked |
| NOT-012 | `Z_t`, `r^n_t`, `rnot_t` | notional/shadow policy rate | BGS-SRC-001/BGS-SRC-002/BGS-SRC-005 | BGS-SEQ-004, BGS-SEQ-005, BGS-SEQ-006, BGS-SEQ-007, BGS-SEQ-020, BGS-SEQ-023 | SRC-001/SRC-002/SRC-005 | SEQ-004, SEQ-005, SEQ-006, SEQ-007, SEQ-020, SEQ-023 | `Z_t`, `rnot`, `rn` | Use `r^n_t` in BGS mapping and `Z_t` for GI gross notional rate. | time t | primary-plus-project | blocked |
| NOT-013 | `\phi_\pi`, `\phi_y` | Taylor-rule feedback coefficients | BGS-SRC-001/BGS-SRC-002/BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-004, BGS-SEQ-010, BGS-SEQ-020 | SRC-001/SRC-002/SRC-003/SRC-005 | SEQ-004, SEQ-010, SEQ-020 | `TAYLOR_P`, `TAYLOR_Y`, `phi_pi`, `phi_y` | Direct mapping with source-specific scaling. | parameters | primary-plus-extension | blocked |
| NOT-014 | lower bound `1`, `0`, `\bar R` | lower bound in gross/net/log units | BGS-SRC-001/BGS-SRC-002/BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-006, BGS-SEQ-007, BGS-SEQ-011, BGS-SEQ-020 | SRC-001/SRC-002/SRC-005 | SEQ-006, SEQ-007, SEQ-011, SEQ-020 | `1`, `0`, `Rbar`, `elb_level`, `x_bar` | Must state unit conversion before use. | constraint threshold | primary-plus-extension | blocked |
| NOT-015 | `M_1`, `M_2` | reference and alternative OBC regimes | BGS-SRC-001 | BGS-SEQ-007 | SRC-001 | SEQ-007 | `M1`, `M2` | Direct GI notation. | regime labels | primary-core | blocked |
| NOT-016 | `C_t`, `c_t` | consumption / log consumption | BGS-SRC-001/BGS-SRC-002/BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-008, BGS-SEQ-015, BGS-SEQ-016, BGS-SEQ-019 | SRC-001/SRC-002/SRC-004/SRC-005 | SEQ-008, SEQ-015, SEQ-016, SEQ-019 | `c`, `c_r`, `c_h2m` | BGS splits RANK/H2M code variables; foundation baseline uses representative object first. | time t | primary-plus-extension | blocked |
| NOT-017 | `I_t`, `i_t` | investment | BGS-SRC-002/BGS-SRC-004 | BGS-SEQ-008, BGS-SEQ-017 | SRC-002/SRC-004 | SEQ-008, SEQ-017 | `ik`, `i` | Direct conceptual mapping with level/log caution. | time t | primary-plus-extension | blocked |
| NOT-018 | `n_t`, `L_t` | labor / hours | BGS-SRC-001/BGS-SRC-002/BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-008, BGS-SEQ-009, BGS-SEQ-016, BGS-SEQ-019 | SRC-001/SRC-002/SRC-004/SRC-005 | SEQ-009, SEQ-016, SEQ-019 | `n`, `l` | Use `L_t` in BGS utility and `n_t` in GI/SW production if source-specific. | time t | primary-plus-extension | blocked |
| NOT-019 | `b_t`, `B_t` | government bond/debt object | BGS-SRC-001/BGS-SRC-002/BGS-SRC-005 | BGS-SEQ-008, BGS-SEQ-024 | SRC-001/SRC-002/SRC-005 | SEQ-008, SEQ-024 | `b`, `B`, `Bb`, `Bh` | Need holder superscript in BGS extension. | time t | primary-plus-project | blocked |
| NOT-020 | `k_t`, `K_t` | capital stock/capital services | BGS-SRC-002/BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-009, BGS-SEQ-024 | SRC-002/SRC-004/SRC-005 | SEQ-009, SEQ-024 | `k`, `kb`, `kh`, `K` | BGS distinguishes bank, household, and central-bank holdings. | time t or lag | primary-plus-project | blocked |
| NOT-021 | `A_t`, `z_t` | productivity / utilization source variable | BGS-SRC-002/BGS-SRC-004 | BGS-SEQ-009 | SRC-002/SRC-004 | SEQ-009 | `a_z`, `z`, `zk` | Keep source-local definitions. | time t | primary-core | blocked |
| NOT-022 | `R^{TR}_t` | Sims-Wu desired policy/Taylor-rule rate | BGS-SRC-003 | BGS-SEQ-010, BGS-SEQ-011 | SRC-003 | SEQ-010, SEQ-011 | `R_t^{TR}` | Extension-only; maps to notional rate. | time t | extension | blocked |
| NOT-023 | `R^{re}_t`, `R^d_t` | reserves/deposit rates in Sims-Wu | BGS-SRC-003 | BGS-SEQ-011 | SRC-003 | SEQ-011 | same | Extension-only. | time t | extension | blocked |
| NOT-024 | `Q_t` | asset/bond/capital price; exact asset is source-specific | BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-012, BGS-SEQ-024 | SRC-003/SRC-005 | SEQ-012, SEQ-024 | `Q_t`, `Qt`, `q` | Must identify asset subscript before use. | time t | extension-plus-project | blocked |
| NOT-025 | `f_{cb,t}`, `F_{cb,t}`, `K_{cb,t}` | central-bank private/capital asset holdings | BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-012, BGS-SEQ-013, BGS-SEQ-014, BGS-SEQ-022, BGS-SEQ-023 | SRC-003/SRC-005 | SEQ-012, SEQ-013, SEQ-014, SEQ-022, SEQ-023 | `fcb`, `Ktilde_cb`, `eps_qe_k_GDP` | Extension mapping from Sims-Wu private bonds to BGS capital-security purchases. | time t | extension-plus-project | blocked |
| NOT-026 | `B_{cb,t}`, `\tilde B_{cb,t}` | central-bank government bond holdings | BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-012, BGS-SEQ-013, BGS-SEQ-022, BGS-SEQ-023, BGS-SEQ-024 | SRC-003/SRC-005 | SEQ-012, SEQ-013, SEQ-022, SEQ-023 | `bcb`, `Btilde_cb`, `eps_qe_b_GDP` | Extension mapping. | time t | extension-plus-project | blocked |
| NOT-027 | `RE_t` | reserves in Sims-Wu central-bank balance sheet | BGS-SRC-003 | BGS-SEQ-012 | SRC-003 | SEQ-012 | `RE_t` | No direct BGS baseline mapping yet. | time t | extension | blocked |
| NOT-028 | `\rho_f`, `\rho_b`, `\rho_{qek}`, `\rho_{qeb}` | QE process persistence parameters | BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-013, BGS-SEQ-014, BGS-SEQ-022, BGS-SEQ-023 | SRC-003/SRC-005 | SEQ-013, SEQ-014, SEQ-022, SEQ-023 | multiple source names | Source-specific naming required. | parameters | extension-plus-project | blocked |
| NOT-029 | `\Psi_f`, `\phi_k`, `\phi_b` | endogenous QE response intensity | BGS-SRC-003/BGS-SRC-005 | BGS-SEQ-014, BGS-SEQ-023 | SRC-003/SRC-005 | SEQ-014, SEQ-023 | `Psi_f`, `phi_qek`, `phi_qeb` | Extension mapping; not baseline. | parameters | extension-plus-project | blocked |
| NOT-030 | `\varepsilon^g_t` | government-spending shock | BGS-SRC-004 | BGS-SEQ-015 | SRC-004 | SEQ-015 | `eps_g`, `g` | Extension only unless used for GI driver. | shock | extension | blocked |
| NOT-031 | `h`, `\lambda`, `\gamma` | habit and growth-normalization objects | BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-016, BGS-SEQ-019 | SRC-004/SRC-005 | SEQ-016, SEQ-019 | SW `lambda`; BGS `h`, `gamma` | Must not conflate `h/gamma` and `h*gamma`; derivation required. | parameter | extension-plus-project | blocked |
| NOT-032 | `q_t` | Tobin's Q / value of installed capital | BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-017 | SRC-004/SRC-005 | SEQ-017 | `q`, `qk` | Extension mapping. | time t | extension | blocked |
| NOT-033 | `\varepsilon^i_t` | investment-specific technology shock | BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-017 | SRC-004/SRC-005 | SEQ-017 | `eps_i` | Extension mapping. | shock | extension | blocked |
| NOT-034 | `\mu^p_t` | price markup | BGS-SRC-004 | BGS-SEQ-018 | SRC-004 | SEQ-018 | `mc` sign conventions differ | Need sign audit before prose. | time t | extension | blocked |
| NOT-035 | `\mu^w_t`, `w_t` | wage markup and real wage | BGS-SRC-004/BGS-SRC-005 | BGS-SEQ-018 | SRC-004/SRC-005 | SEQ-018 | `wh`, `w` | Extension mapping. | time t | extension | blocked |
| NOT-036 | `C_{i,t}`, `C_{t-1}` | household individual and aggregate consumption in BGS utility | BGS-SRC-005 | BGS-SEQ-019 | SRC-005 | SEQ-019 | same | Project mapping. | time t/t-1 | project-mapping | blocked |
| NOT-037 | `spread_t` | BGS policy spread term | BGS-SRC-005 | BGS-SEQ-020 | SRC-005 | SEQ-020 | `Et[Rk_{t+1}]/R^d_t`, `rd-rk(+1)` | Extension beyond GI/SW. | expected t+1 | project-mapping | blocked |
| NOT-038 | `\tilde L_t`, `L^q_t` | central-bank liquidity injection as share/GDP or level | BGS-SRC-005 | BGS-SEQ-021, BGS-SEQ-024 | SRC-005 | SEQ-021, SEQ-024 | `cbl`, `Ltq` | Project-specific liquidity extension. | time t | project-mapping | blocked |
| NOT-039 | `\epsilon_{CBL,t}` | CBL innovation | BGS-SRC-005 | BGS-SEQ-021 | SRC-005 | SEQ-021 | `e_cbl` | Project-specific shock. | shock | project-mapping | blocked |
| NOT-040 | `N_t` | bank net worth | BGS-SRC-005 | BGS-SEQ-024 | SRC-005 | SEQ-024 | `n`, `N` | Project-specific banking extension. | time t | project-mapping | blocked |
| NOT-041 | `D_t` | deposits | BGS-SRC-005 | BGS-SEQ-024 | SRC-005 | SEQ-024 | `D`, `rd` | Project-specific banking extension. | time t | project-mapping | blocked |
| NOT-042 | `\lambda_{k,t}`, `\lambda_b`, `\mu_t`, `\nu_{j,t}` | BGS/GK incentive-constraint objects | BGS-SRC-005 | BGS-SEQ-024 | SRC-005 | SEQ-024 | `lamb_k`, `lamb_b`, `mu`, `nu_k`, `nu_b`, `nu_n` | Project-specific banking extension requiring derivation. | time t | project-mapping | blocked |

## MS04 Resolution Check

| check | measured_value | verdict | evidence |
| --- | --- | --- | --- |
| MS04 notation IDs resolved in MS05 | 42/42 | PASS | `NOT-001` through `NOT-042` |
| notation rows with benchmark source IDs | 42/42 | PASS | `benchmark_source_ids` column |
| notation rows with benchmark equation IDs or exact benchmark locations | 42/42 | PASS | `benchmark_source_equation_ids_or_locations` column |
| inherited IDs preserved | 42/42 | PASS | inherited source/equation columns |
| source-specific gross/log/net ambiguities flagged | 3 core ambiguity rows plus related rows | PASS | `NOT-005`, `NOT-007`, `NOT-014`, `NOT-031` |
| BGS project notation separated from primary baseline | 7/7 project rows | PASS | `NOT-036` through `NOT-042` |

## Ambiguity And Blocker Ledger

| issue | affected notation IDs | required later diagnostic | current status |
| --- | --- | --- | --- |
| gross/log/net interest-rate conversion | NOT-005, NOT-012, NOT-014, NOT-022, NOT-023 | MS06 derivation ledger must state source-specific conversion before any displayed equation | blocked_before_derivation |
| gross/log inflation conversion | NOT-006, NOT-007 | MS06 derivation ledger must distinguish `Pi`, `pi`, and code `dp` | blocked_before_derivation |
| markup sign and shock treatment | NOT-008, NOT-009, NOT-010, NOT-034, NOT-035 | MS06 must preserve code omission/sign caveats | blocked_before_derivation |
| habit/growth normalization | NOT-016, NOT-031, NOT-036 | MS06 must not conflate `h/gamma` and `h*gamma` | blocked_before_derivation |
| QE asset mapping | NOT-024 through NOT-029, NOT-037, NOT-038 | MS06/MS07 must distinguish Sims-Wu extension rows from BGS project rows | blocked_before_derivation |
| banking incentive objects | NOT-040 through NOT-042 | MS06 must preserve banking primitive blocker | blocked_before_derivation |

## Inherited Review Status

| inherited artifact | inherited verdict | benchmark use | limitation |
| --- | --- | --- | --- |
| `source_grounded_notation_contract.md` | substrate notation contract | row source of truth | cannot certify benchmark micro-step without MS05 review |
| `notation_provenance_review.md` | `ACCEPT_AS_SUBSTRATE_WITH_PROSE_BLOCKER` | evidence that inherited rows are source-grounded | non-authoritative for prose/readiness |

## Minimum Floors

| floor | measured_value | verdict | evidence |
| --- | --- | --- | --- |
| notation symbols mapped to sources >= 90% | 42/42 rows mapped | PASS | all rows have benchmark source IDs |
| MS04 notation references resolved = 100% | 42/42 | PASS | all `NOT-*` values from `bgs_source_equation_inventory.md` appear here |
| symbols introduced only by agent convenience in core rows | 0 | PASS | renamings are inherited and stated explicitly |
| first allowed TeX locations blocked before prose gates | 42/42 | PASS | `first_allowed_tex_location` column |

## Prose Blocker

This notation contract does not authorize foundation chapters or Snapshot 08. Reasons:

- derivation obligations are not yet accepted in the benchmark lane;
- notation rows preserve source-specific unit and timing ambiguities that require derivation;
- extension and project-specific rows include BGS/QE/banking blockers;
- no displayed equation may be written until notation, derivation, and code/certificate linkage
  gates pass.

Correct status before derivation:

```text
foundation_chapters_blocked_pending_derivation_ledger
snapshot08_blocked_pending_micro_step_sequence
```

## Next Safe Frontier

If MS05 review accepts, proceed to:

```text
MS06 derivation ledger
```

Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
