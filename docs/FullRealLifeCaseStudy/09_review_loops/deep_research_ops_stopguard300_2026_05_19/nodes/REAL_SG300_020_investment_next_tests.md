# REAL-SG300-020: Investment FOC Next-Test Ladder

Date: 2026-05-19
Operation id: `OP-020`
Selected node: `CH-REAL-INVESTMENT-FOC-LADDER-COMPLETION-02`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `node_execution`

## Research Question

What concrete safe child work should follow the documented C.58 candidate?

## Next Tests

| Test id | Artifact to create | Acceptance condition |
| --- | --- | --- |
| `REAL-C58-PRIMITIVE-OBJ-01` | nonlinear investment adjustment-cost source packet | objective and adjustment-cost function are explicitly stated |
| `REAL-C58-FOC-DERIVE-01` | FOC derivation packet | Euler equation maps to rendered C.58 coefficients |
| `REAL-C59-SHOCK-COEFF-01` | C.59 shock coefficient proof packet | coefficient maps to YAML capital law |
| `REAL-C58-C59-JOINT-01` | joint candidate-model update | C.58 and C.59 share one primitive without contradiction |

## Backpropagation

The real-side chapter gains a documented local candidate plus a sharper primitive proof agenda.
