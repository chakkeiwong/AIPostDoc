# BGS Snapshot 08 Benchmark Model Reconstruction

Date: 2026-05-27

Benchmark lane: BGS failed-case benchmark

Authority status: scoped model-spine substrate only. This artifact does not authorize foundation
prose, Snapshot 08 prose, local execution claims, executable-alignment claims, BGS correctness,
BGS benchmark success, or AI-PostDoc product-capability acceptance.

Benchmark primary foundation:

```text
BGS-PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB/OBC spine
```

## Reconstruction Rule

The reconstructed model spine is ordered as:

```text
primary GI/OccBin NK-ZLB/OBC baseline
-> Sims-Wu QE/ZLB extension overlay
-> Smets-Wouters medium-scale extension overlay
-> BGS project-mapping overlay
```

The ordering is part of the artifact. BGS project material is the benchmark target, not the
canonical primary foundation.

## Primary Baseline Mechanism Spine

| mechanism_id | mechanism | evidence rows | notation IDs | derivation IDs/status | code/caveat evidence | reconstruction statement | scope limit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BGS-MECH-001 | preference/discount shock input | BGS-SEQ-001 | NOT-001, NOT-002, NOT-003 | DER-001 pending | no direct code block; preference-shock caveat via BGS-CB-001/BGS-CODE-001 | Primary foundation includes a time-varying discount/preference-shock row as a source input. | not display-ready until DER-001 closes |
| BGS-MECH-002 | household Euler / intertemporal demand | BGS-SEQ-002 | NOT-001, NOT-004, NOT-005, NOT-006 | DER-002 complete | BGS-CB-001 cited-not-run | Baseline teaches the Euler condition in paper gross form and code log/exponential witness form. | not a BGS habit/RANK-H2M proof |
| BGS-MECH-003 | price Phillips curve | BGS-SEQ-003 | NOT-007, NOT-008, NOT-009, NOT-010 | DER-003 complete | BGS-CB-002 cited-not-run | Baseline teaches inflation dynamics with markup/distortion object and code omission caveat for explicit shock. | no SW/BGS wage block proof |
| BGS-MECH-004 | notional Taylor rule | BGS-SEQ-004 | NOT-005, NOT-007, NOT-011, NOT-012, NOT-013 | DER-004 complete | BGS-CB-003 cited-not-run | Baseline distinguishes paper gross notional rule from smoothed log-code rule. | no BGS spread/output-gap-growth proof |
| BGS-MECH-005 | slack lower-bound regime | BGS-SEQ-005 | NOT-005, NOT-012 | DER-005 complete | BGS-CB-004 cited-not-run | In the slack regime, actual and notional policy rates coincide. | gross/log notation must remain explicit |
| BGS-MECH-006 | binding lower-bound regime | BGS-SEQ-006 | NOT-005, NOT-012, NOT-014 | DER-006 complete | BGS-CB-005 cited-not-run | Gross lower bound maps to a zero net/log constrained-code rate. | not a BGS `Rbar` calibration proof |
| BGS-MECH-007 | OBC regime switch | BGS-SEQ-007 | NOT-005, NOT-012, NOT-014, NOT-015 | DER-007 complete | BGS-CB-006 cited-not-run | OccBin-style solution alternates reference and binding regimes using explicit switch/relax conditions. | driver threshold is code-specific |
| BGS-MECH-008 | resource/accounting block | BGS-SEQ-008 | NOT-016, NOT-017, NOT-018, NOT-019 | DER-008 complete | BGS-CB-007 cited-not-run | Baseline includes the source-level goods/resource-budget relation. | simplified `Y=C+I+G` display remains blocked |
| BGS-MECH-009 | production and factor prices | BGS-SEQ-009 | NOT-011, NOT-018, NOT-020, NOT-021 | DER-009 complete | BGS-CB-008 cited-not-run | Baseline includes production and factor-price conditions as source/code rows. | no BGS banking capital-holding proof |

## Extension Overlay Map

| overlay_id | overlay | evidence rows | derivation status | code/caveat evidence | reconstruction role | blocker or limit |
| --- | --- | --- | --- | --- | --- | --- |
| BGS-EXT-MECH-001 | Sims-Wu conventional policy extension | BGS-SEQ-010 | DER-010 pending | no benchmark code-block witness; cited-source-only/no-run | extension comparison to notional-rate rule | not baseline and not executable |
| BGS-EXT-MECH-002 | Sims-Wu reserves/deposit ZLB distinction | BGS-SEQ-011 | DER-011 pending | no benchmark code-block witness; cited-source-only/no-run | extension comparison to lower-bound object | reserves/deposit split unresolved for baseline |
| BGS-EXT-MECH-003 | Sims-Wu central-bank balance sheet | BGS-SEQ-012 | DER-012 pending | no benchmark code-block witness; cited-source-only/no-run | QE balance-sheet extension | asset-pricing notation reconciliation pending |
| BGS-EXT-MECH-004 | Sims-Wu exogenous QE AR(1) laws | BGS-SEQ-013 | DER-013 pending | no benchmark code-block witness; cited-source-only/no-run | comparator for BGS QE quantity laws | AR(1) vs AR(2) relation not derived |
| BGS-EXT-MECH-005 | Sims-Wu endogenous QE at ZLB | BGS-SEQ-014 | DER-014 pending | no benchmark code-block witness; cited-source-only/no-run | comparator for BGS Appendix I | exact BGS Appendix I comparison pending |
| BGS-EXT-MECH-006 | Smets-Wouters resource block | BGS-SEQ-015 | DER-015 pending | no benchmark code-block witness; cited-source-only/no-run | medium-scale extension context | no executable SW code |
| BGS-EXT-MECH-007 | Smets-Wouters habit Euler | BGS-SEQ-016 | DER-016 blocked_after_source_reinspection | no benchmark code-block witness; cited-source-only/no-run | habit/growth comparison for BGS C.52 | full primitive growth-normalized habit derivation blocked |
| BGS-EXT-MECH-008 | Smets-Wouters investment Euler | BGS-SEQ-017 | DER-017 pending | no benchmark code-block witness; cited-source-only/no-run | investment/Tobin-Q extension | no executable SW code |
| BGS-EXT-MECH-009 | Smets-Wouters nominal/wage block | BGS-SEQ-018 | DER-018 pending | no benchmark code-block witness; cited-source-only/no-run | nominal/wage extension context | sign/timing audit pending |

## BGS Project-Mapping Overlay

| project_mechanism_id | project mechanism | evidence rows | derivation status | code/caveat evidence | mapping to primary/extension spine | blocker or limit |
| --- | --- | --- | --- | --- | --- | --- |
| BGS-PROJ-MECH-001 | BGS household utility and habit Euler witness | BGS-SEQ-019 | DER-019 blocked_after_source_reinspection | BGS-CODE-003 partial YAML consumption Euler; cited-not-run/no-run | maps to primary Euler and SW habit extension | utility-to-linearized growth normalization and RANK/H2M split unproved |
| BGS-PROJ-MECH-002 | BGS policy rule and OBC representation | BGS-SEQ-020 | DER-020 complete_for_source_to_foundation_mapping | BGS-CB-009, BGS-CB-010 cited-not-run/no-run | maps to primary notional-rate/lower-bound/OBC spine | no pydsge runtime semantics or coefficient-normalization proof |
| BGS-PROJ-MECH-003 | BGS central-bank liquidity process | BGS-SEQ-021 | DER-021 pending | BGS-CB-011 cited-not-run/no-run | project-specific liquidity overlay | banking-extension context pending |
| BGS-PROJ-MECH-004 | BGS exogenous QE AR(2) purchase processes | BGS-SEQ-022 | DER-022 complete_for_source_to_code_mapping | BGS-CB-012 cited-not-run/no-run | maps to QE quantity-policy overlay | no runtime, posterior, or impulse-response claim |
| BGS-PROJ-MECH-005 | BGS endogenous QE rules at the ZLB | BGS-SEQ-023 | DER-023 complete_for_source_to_foundation_mapping_with_code_caveat | BGS-CB-012 cited-not-run/no-run | maps to primary notional-gap/ZLB spine and Sims-Wu comparator | YAML coefficient normalization caveat remains |
| BGS-PROJ-MECH-006 | BGS banking balance sheet and incentive primitives | BGS-SEQ-024 | DER-024 blocked_after_source_reinspection | BGS-CODE-003 banking block cited-not-run/no-run | project-specific banking overlay | full primitive/page/timing/domain derivation blocked |

## Mechanism Coverage Gate

| coverage item | measured value | verdict | evidence |
| --- | --- | --- | --- |
| primary baseline mechanisms reconstructed first | 9/9 | PASS | BGS-MECH-001 through BGS-MECH-009 |
| extension overlays separated from primary | 9/9 | PASS | BGS-EXT-MECH-001 through BGS-EXT-MECH-009 |
| BGS project mechanisms separated from primary | 6/6 | PASS | BGS-PROJ-MECH-001 through BGS-PROJ-MECH-006 |
| accepted MS04 rows covered | 24/24 | PASS | all BGS-SEQ rows appear in mechanism tables |
| pending derivations preserved | 10/10 | PASS | DER-001, DER-010 through DER-015, DER-017, DER-018, DER-021 |
| blocked derivations preserved | 3/3 | PASS | DER-016, DER-019, DER-024 |
| local execution/runtime claims | 0 | PASS | all code evidence is cited-not-run/no-run |

## Exposition-Ready Subset

The only candidate exposition-ready primary baseline mechanism rows are:

```text
BGS-MECH-002 through BGS-MECH-009
```

Even these rows require MS08 scholarly exposition review and reader-facing exposition gate before
use in prose. `BGS-MECH-001` remains pending because DER-001 is not closed. Extension and project
rows may appear only as clearly labeled gaps, overlays, or mapped deviations unless their
derivation status permits the intended claim.

## Blockers Preserved For MS08

| blocker | affected mechanisms | required handling before reader-facing exposition |
| --- | --- | --- |
| pending preference-shock derivation | BGS-MECH-001 | omit displayed equation or close DER-001 |
| pending Sims-Wu QE derivations | BGS-EXT-MECH-001 through BGS-EXT-MECH-005 | discuss only as extension map/gap unless later derived |
| blocked habit/growth normalization | BGS-EXT-MECH-007, BGS-PROJ-MECH-001 | do not present BGS habit Euler as solved |
| pending SW medium-scale rows | BGS-EXT-MECH-006, BGS-EXT-MECH-008, BGS-EXT-MECH-009 | use only as extension context |
| pending BGS liquidity context | BGS-PROJ-MECH-003 | do not derive banking easing claim |
| blocked BGS banking primitive derivation | BGS-PROJ-MECH-006 | do not present banking block as solved model spine |

## Non-Claims

This reconstruction does not claim:

- local Dynare, OccBin, pydsge, likelihood, posterior, MCMC, HMC, or long-run validation;
- a corrected BGS executable model;
- BGS equation correctness;
- thesis or Snapshot 08 authorization;
- reusable AI-PostDoc product capability.

## Next Safe Frontier

If MS07 review accepts, proceed to:

```text
MS08 human-readable foundation exposition
```

Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
