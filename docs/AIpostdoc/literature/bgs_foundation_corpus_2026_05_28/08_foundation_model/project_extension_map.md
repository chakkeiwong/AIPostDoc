# BGS Project Extension Map From The Accepted GK2013 Foundation

Date: 2026-06-01
Micro-step: `MS09_PROJECT_EXTENSION_MAP_FROM_ACCEPTED_FOUNDATION_EXPOSITION`

## Authority Boundary

```text
Certification scope: local MS09 project-extension map only.
Primary foundation: GK2013 two-asset LSAP constrained-bank QE model.
Blocked downstream targets: thesis synthesis, Snapshot 08 authorization, executable validation,
posterior/likelihood/MCMC/HMC claims, benchmark completion, and AI-PostDoc product capability.
```

This map explains how BGS should be read after the accepted GK2013 foundation exposition. It is
not a thesis chapter and not empirical validation. Its job is narrower: it tells a future writer or
junior PI which BGS claims are extensions of the accepted foundation, which are SW macro-backbone
imports, which are method/no-run boundaries, and which need later evidence before synthesis.

## Common-Sense Map

The accepted foundation says why QE can matter in a constrained-bank economy: banks have scarce
net worth, an incentive constraint limits their balance sheets, risky asset returns carry spreads
when the constraint binds, and central-bank purchases can relax the private intermediation
constraint.

BGS does not replace that mechanism. BGS builds a larger empirical model around it:

```text
GK2013 constrained-bank QE mechanism
-> SW-style medium-scale macro block
-> BGS bank, QE, liquidity, observable, and shock extensions
-> ZLB/OBC solution and nonlinear Bayesian estimation machinery
```

The scholarly rule is therefore simple. A BGS claim may enter later synthesis only if it is mapped
to one of these layers and does not pretend to be another layer. A financial-mechanism claim should
anchor to GK2013. A macro propagation claim should anchor to SW/BGS macro rows. A ZLB or posterior
claim should be named as method/no-run unless a later authorized executable plan clears it.

## Extension Family Map

| extension_id | BGS claim or block | foundation anchor | source/equation evidence | derivation/linkage evidence | static code/no-run evidence | synthesis status |
| --- | --- | --- | --- | --- | --- | --- |
| `EXTMAP-BGS-001` | BGS combines an SW macro block with a GK financial accelerator/QE mechanism. | Accepted MS08 foundation; primary foundation remains GK2013. | `SEQ-BGS-001`; `SEQ-BGS-002`; BGS reading note lines 208-233 and Appendix C lines 2235-2240. | `DER-DU-001`; `DER-DU-002`; `selected_primary_foundation.md`. | `ALIGN-001`; YAML declaration and variable/model witness. | Ready as framing sentence only; not a model derivation by itself. |
| `EXTMAP-BGS-002` | BGS bank block is the target model's linearized/empirical version of a GK-style constrained-bank mechanism. | MS08 bank balance sheet, incentive constraint, bank SDF/Omega, spread FOCs, leverage, net worth. | `SEQ-BGS-003`; `SEQ-BGS-006`; GK anchors `SEQ-GK2013-007` to `SEQ-GK2013-019`. | `DER-DU-057`; `DER-DU-060`; GK obligations `DER-DU-009` to `DER-DU-021`; MS07 reconstruction. | `ALIGN-002` to `ALIGN-010`; YAML bank block lines 50-68 and leverage/spread definitions. | Ready for later foundation-to-BGS explanation; no executable validation. |
| `EXTMAP-BGS-003` | BGS turns the sparse GK macro closure into an SW-style medium-scale macro backbone. | MS08 minimal DSGE closure and GK capital accumulation; extension source is SW2007. | `SEQ-SW2007-001` to `SEQ-SW2007-009`; `SEQ-BGS-005`; GK closure `SEQ-GK2013-029` to `SEQ-GK2013-043`. | `DER-DU-046` to `DER-DU-054`; `DER-DU-059`; GK closure obligations `DER-DU-031` to `DER-DU-045`. | `ALIGN-008`; `ALIGN-014` to `ALIGN-021`; YAML nonfinancial, price, wage, investment, resource blocks. | Ready as extension/backbone map; cannot displace GK2013 as foundation. |
| `EXTMAP-BGS-004` | BGS policy block adds a ZLB-constrained notional rate and QE policy processes. | MS08 LSAP balance sheet and purchase-effect inequality; policy-rate closure. | `SEQ-BGS-004`; `SEQ-BGS-007`; GK anchors `SEQ-GK2013-020` to `SEQ-GK2013-025`; `SEQ-GK2013-037` to `SEQ-GK2013-039`. | `DER-DU-058`; `DER-DU-061`; GK obligations `DER-DU-022` to `DER-DU-027`; `DER-DU-039` to `DER-DU-041`. | `ALIGN-012`; `ALIGN-019`; `ALIGN-024`; YAML QE rules and constrained-rate hook. | Ready as static extension map; OBC/ZLB solving remains no-run. |
| `EXTMAP-BGS-005` | BGS adds central-bank liquidity injections beyond GK2013's private-security and government-bond purchases. | MS08 central-bank balance sheet and bank net-worth/shadow-value channel. | `SEQ-BGS-004`; BGS C.39-C.43; liquidity reading-note fields. | `DER-DU-058`; notation `NOT-BGS-087`; mapped as project extension, not GK2013 primitive. | `ALIGN-023`; YAML `cbl` equations and calibration witnesses. | Extension gap for derivation: explain later whether liquidity relaxes bank constraint like net-worth support or is only an empirical wedge. |
| `EXTMAP-BGS-006` | BGS adds Fed balance-sheet observables and QE-to-GDP scaling. | MS08 LSAP balance sheet and market-clearing equations. | `SEQ-BGS-008`; GK anchors `SEQ-GK2013-020` to `SEQ-GK2013-023`. | `DER-DU-062`; GK obligations `DER-DU-022` to `DER-DU-025`; notation `NOT-BGS-091`. | `ALIGN-012`; `ALIGN-022`; YAML observables `CB_Bonds_10Y`, `CBL`, `CB_Loans`. | Ready as measurement-map input; not evidence that the empirical model fits. |
| `EXTMAP-BGS-007` | BGS shock processes include macro shocks, bank-divertibility/liquidity shocks, QE shocks, and policy shocks. | GK/SW closure plus BGS policy/financial extensions. | `SEQ-BGS-009`; SW and BGS reading notes. | `DER-DU-063`; notation `NOT-BGS-092`. | `ALIGN-025`; YAML shock processes and covariance/calibration blocks. | Ready as model-content map; posterior importance of shocks remains unchecked. |
| `EXTMAP-BGS-008` | BGS uses OBC/ZLB solution machinery, with OccBin/Boehl method lineage. | Boundary to the economic foundation; not a foundation equation. | `SEQ-GI2015-001`; `SEQ-BS2020-001`; `SEQ-BOEHL2021-001`; BGS method reading note. | `DER-DU-064`; `DER-DU-065`; `DER-DU-067`. | `ALIGN-026`; `ALIGN-027`; Dynare OccBin example and pydsge/static projectlib records. | Method/no-run boundary; cannot certify ZLB solution or simulation without later authorized run. |
| `EXTMAP-BGS-009` | BGS likelihood/filtering/posterior machinery uses EnKF and MCMC-style posterior sampling. | Boundary to empirical inference, not foundation mechanism. | `SEQ-BS2020-002`; `SEQ-CODE-001`; BGS estimation-script witness. | `DER-DU-066`; `DER-DU-068`. | `ALIGN-028`; `ALIGN-029`; `NO_RUN_BGS_MS02_2026_05_30`; `NO_RUN_BGS_STEP0_2026_05_29`. | Hard no-run boundary; no posterior, likelihood, HMC/MCMC, or empirical-validation claim. |
| `EXTMAP-BGS-010` | BGS's headline empirical claim that QE may reduce inflation through investment and marginal-cost channels. | Needs combined GK constraint channel plus SW/BGS production, investment, price-setting, and observable layers. | BGS reading note claim; relevant source rows `SEQ-BGS-003` to `SEQ-BGS-009`; GK/SW anchor rows listed above. | Composite of `DER-DU-057` to `DER-DU-063` plus GK/SW obligations; not a single primary-foundation derivation. | Static YAML alignment only; posterior and counterfactual code paths blocked by `ALIGN-029`. | Proposal-worthy research claim, but empirical magnitude and sign remain unchecked until executable/inference authorization. |

## Gap And Boundary Ledger

| gap_id | gap or boundary | current evidence | why it matters | next non-forbidden action |
| --- | --- | --- | --- | --- |
| `GAP-MS09-001` | No direct local GK2013 executable `.mod` or code baseline. | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY`; accepted code registry. | Later executable benchmark claims cannot rest on the BGS YAML alone. | Either find/cite authorized canonical code later or keep precise no-run certificate. |
| `GAP-MS09-002` | BGS liquidity injection is project-specific and not a primitive in the accepted GK2013 foundation exposition. | `SEQ-BGS-004`; `ALIGN-023`; notation `NOT-BGS-087`. | The proposal must explain liquidity separately instead of smuggling it into GK2013 LSAP equations. | Write a later extension derivation note distinguishing liquidity, private-asset QE, and bond QE. |
| `GAP-MS09-003` | OBC/ZLB solution is statically witnessed but not run. | `ALIGN-024`; `ALIGN-026`; `ALIGN-027`; no-run certificates. | ZLB dynamics cannot be claimed from the foundation map alone. | Future authorized executable plan with small smoke test before any likelihood/posterior run. |
| `GAP-MS09-004` | Posterior, likelihood, shock decomposition, and counterfactual evidence are not validated. | `ALIGN-028`; `ALIGN-029`; BGS estimation script read but not executed. | The BGS headline empirical claims remain proposed readings of the paper, not replicated results. | Later PI-authorized replication plan, if desired; not part of MS09. |
| `GAP-MS09-005` | SW/BGS macro block is mapped but not rederived as a full 100-200 unit foundation chapter. | Accepted substrate and MS08 exposition cover GK2013 mechanism more fully than SW empirical frictions. | A later thesis chapter must not pretend that every SW/BGS equation has been derivationally taught. | Use the map to decide which SW/BGS blocks require reader-facing derivations before synthesis. |

## Later Synthesis Rules

A later thesis or proposal sentence about BGS should satisfy one of these forms:

```text
foundation claim -> cite MS08/GK2013 anchor;
macro-backbone claim -> cite SW/BGS extension row and say it extends the foundation;
method claim -> cite OBC/EnKF method row and preserve no-run status unless later execution passes;
empirical claim -> cite BGS as paper claim unless replication evidence is produced later.
```

Do not write:

```text
BGS proves the project result
the YAML validates the model
the posterior supports the claim
Snapshot 08 is authorized
MS09 completes the benchmark
```

## MS09 Verdict

```text
MS09_PROJECT_EXTENSION_MAP_READY_FOR_REVIEW
```

This verdict is local and pending review. It does not authorize thesis synthesis, Snapshot 08,
executable validation, benchmark-completion claims, or product-capability claims.
