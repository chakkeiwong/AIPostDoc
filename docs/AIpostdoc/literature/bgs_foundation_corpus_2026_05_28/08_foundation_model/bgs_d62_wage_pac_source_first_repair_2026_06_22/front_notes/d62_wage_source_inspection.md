# D62 Wage-Block Source Inspection

Date: 2026-06-22

## Question

Can the D61 `LEV` and `lamb_cbl` failures that migrated to full `zeta_w`
Hessian rows be addressed by a source/predecessor-supported wage-stickiness
restriction before further runtime?

## Source Findings

| source | finding | implication |
| --- | --- | --- |
| BGS YAML line 43 | wage Phillips curve uses `kappa_w*(wh-w)` plus indexation and wage markup shock | `zeta_w` affects runtime through the slope composite, not as a standalone accounting parameter |
| BGS YAML line 185 | `kappa_w=(1-zeta_w)*(1-betabar*gamma*zeta_w)/((1+betabar*gamma)*zeta_w)*...` | near-unit `zeta_w` can make wage slope small and hard to identify |
| BGS YAML line 253 | calibration sets `zeta_w=0.7` | source calibration is materially different from D61 failing modes near `0.953` |
| BGS YAML line 325 | prior is beta with mean `0.5` and standard deviation `0.1` | estimation prior center differs from source calibration |
| SW study-copy `SWMOD-SEQ-023` | BGS wage row maps to SW2007 wage Phillips curve | predecessor confirms this is the inherited macro wage block |
| SW notation row `SWPAR-012` | `cprobw` maps to BGS `zeta_w` | `zeta_w` is the Calvo wage-stickiness probability analogue |

## Decision

Create a source-backed runtime node that fixes `zeta_w=0.7` and removes
`zeta_w` from `estimated_params` in package-local D61 failing variants. This is
not a final default claim. It is a discriminator for whether the D61 wage-row
failure is an over-flexible estimation-support issue.

## Nonclaims

No posterior, convergence, final BGS model, or true wage-stickiness estimate is
claimed. A pass only says the source-calibrated wage restriction repairs the
tested finite/PD gate.

