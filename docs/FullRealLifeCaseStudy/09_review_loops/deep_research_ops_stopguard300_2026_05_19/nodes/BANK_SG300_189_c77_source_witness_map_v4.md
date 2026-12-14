# BANK-SG300-189: C.77 Source Witness Map V4

Date: 2026-05-20
Operation id: `OP-189`
Selected node: `CH-BANK-C77-RUNTIME-SOURCE-GENERATION-03`
Primary node: `BANK-SG300-C77`
Operation type: `source_witness_operation`
Target chapter: Banking mechanism
Review target: `chapter_package`

## Research Question

Which concrete witnesses define the C.77 fork between bank-held and aggregate entry assets?

## Witness Map

| Witness | Equation form | Interpretation |
| --- | --- | --- |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2366-2375` | `N_n nn,t = omega/gamma * (K_b(q_{t-1}+kb_{t-1}) + Q_b B_b(qb_{t-1}+bb_{t-1}))` | rendered paper equation uses bank-held stocks |
| `bgs_rnk_exo.yaml:66-68` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+k(-1)) + QB*BB_Y*(qb(-1)+b(-1)))` in the YAML source | aggregate-stock implementation witness in projectlib YAML |
| `bgs_rnk_exo.yaml:76-77` | `k = KH/K*kh + KB/K*kb + eps_qe_k`; `b = BH/B*bh + BB/B*bb + eps_qe_b` | aggregate-to-sector clearing equations |
| `bgs-branch-iter07-b/diagnostic_candidate_mod.mod:218` | `nn*N_N = omega/gamma*(KB_Y*(q(-1)+kb(-1)) + QB*BB_Y*(qb(-1)+bb(-1)))` | current best diagnostic branch uses bank-held C.77 |

## Claim Delta

C.77 is not a single unresolved typo. It is a two-witness fork:

- paper/rendered and iter07-b diagnostic branch use bank-held entry assets;
- projectlib YAML uses aggregate stocks;
- market-clearing rows provide a possible restricted bridge but not a generic identity.

## Forbidden Claims

Do not call the YAML aggregate form a bug, source-generation artifact, or valid alias without runtime
or source-generation evidence.
