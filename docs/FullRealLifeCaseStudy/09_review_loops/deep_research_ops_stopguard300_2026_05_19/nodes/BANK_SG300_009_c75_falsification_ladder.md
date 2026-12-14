# BANK-SG300-009: C.75 Falsification And Pruning Ladder

Date: 2026-05-19
Operation id: `OP-009`
Selected node: `CH-BANK-C75-SOURCE-TEX-WITNESS-02`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `node_execution`

## Research Question

What exact evidence would falsify, demote, or strengthen the documented C.75 YAML-minus candidate?

## Ladder

| Test | Strengthens YAML-minus if | Demotes YAML-minus if |
| --- | --- | --- |
| TeX/source witness | TeX contains minus or annotation identifies plus as typo | TeX/source contains plus with convention note |
| source-generation proof | C.23/C.74 derivation yields `-OM*rd(-1)` | derivation yields plus under declared paper notation |
| inverse-SDF convention test | no source line supports inverse ratio | C.75 source explicitly uses inverse ratio |
| deposit-return sign test | C.53/YAML and C.75 use same `rd` convention | C.75 uses opposite-signed deposit-return object |
| implementation consistency | banking branches using minus remain coherent under other gates | minus sign creates contradiction with admitted C.71/C.76/C.77/CBL worlds |

## Backpropagation

C.75 is now a documentable branch with a falsification ladder. It is not a terminal blocker and not
a final error claim.
