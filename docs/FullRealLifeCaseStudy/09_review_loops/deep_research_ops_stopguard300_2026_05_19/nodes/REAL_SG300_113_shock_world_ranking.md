# REAL-SG300-113: Investment Shock World Ranking

Date: 2026-05-20
Operation id: `OP-113`
Selected node: `REAL-CAPITAL-PRODUCER-SHOCK-NORMALIZATION-04`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `node_execution`

## Ranked Worlds

| World | Status | Evidence |
| --- | --- | --- |
| `VI-SHOCK-JOINT-C58-C59` | dominant diagnostic world | YAML places `eps_i` in both investment Euler and capital accumulation. |
| `VI-SHOCK-C59-ONLY` | rejected as YAML world | YAML C.58 includes `+ eps_i`. |
| `VI-SHOCK-C58-ONLY` | rejected as YAML world | YAML C.59 includes shock coefficient. |
| `VI-SHOCK-PRIMITIVE-DERIVED` | blocked | requires full nonlinear linearization of `v_i,t` in C.11 FOC. |

## Claim Delta

The local candidate is a joint-shock world. It still lacks primitive derivation.
