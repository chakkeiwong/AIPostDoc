# QE Observable Entry Measurement Check

Date: 2026-06-12

## Measurement Boundary

QE and observable rows remain measurement-facing. They do not establish empirical replication,
likelihood validity, posterior validity, policy-counterfactual readiness, or model correctness.

## Observable List

The future candidate-authoring request must treat these as measurement or reporting objects until a
separate data/runtime plan exists:

| observable family | entry status |
| --- | --- |
| macro observables inherited from SW/BGS measurement spine | measurement-facing |
| policy-rate / FFR observable | measurement-facing and OBC/ZLB-method sensitive |
| QE government-bond quantity observable | measurement-facing |
| QE private-loan or private-security quantity observable | measurement-facing |
| CBL liquidity observable | measurement-facing with CBL convention flag where relevant |
| spread observable such as credit/spread row | measurement-facing |

## Data Boundary

```text
NO_DATA_USED_IN_THIS_GATE
NO_LIKELIHOOD_OR_POSTERIOR_CLAIM
NO_POLICY_COUNTERFACTUAL_CLAIM
```

## Diagnostic Later

A later plan must define:

```text
QEOBS-DIAG-001: source/model observable name and data series name, if data are later used
QEOBS-DIAG-002: whether each observable is identity, transform, reporting convention, or runtime output
QEOBS-DIAG-003: units and scaling, especially for GDP-scaled QE and CBL quantities
QEOBS-DIAG-004: veto rule for measurement mismatch before empirical claims
```

## Entry Verdict

```text
FEG-005_PASS_WITH_MEASUREMENT_GUARD
QE_OBSERVABLE_MEASUREMENT_FLAG_RETAINS_FORCE
NO_EMPIRICAL_REPLICATION
```

