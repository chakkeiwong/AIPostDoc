# BGS Finite-Family Debug Report Update: D17-D24

Date: 2026-06-18

## Executive State

The current planning-leading candidate remains:

```text
cand_l64a_l68a_eq8a
```

This is not a final BGS model. It is the best planning-leading candidate
because the source/code-witness hierarchy still favors:

```text
L64-A: official-code/Euler negative lagged deposit-return banker SDF branch
L68-A: source-favored bank-held new-bank asset base
EQ8-A: BGS/YAML capital-law investment-shock factor branch
```

All eight finite candidates remain live. D17-D24 did not prune the family or
prove branch truth. What the new work did is much more concrete: it mapped how
the finite family behaves under monetary, investment, mechanism, and
policy-binding diagnostics.

## Candidate Status Board

| candidate | current status | policy-binding status | main runtime message |
| --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | planning-leading, not final | D23 selected ladder: nonbinding at `m130/m140`, one-period binding at `m145/m150`, three-period binding at `m175/m200` | source-favored branch vector; threshold pattern established |
| `cand_l64a_l68a_eq8b` | retained EQ8 investment-channel comparator | D23 selected ladder matches lead binding pattern | silent under policy/mechanism shocks; observable under direct investment shocks |
| `cand_l64a_l68b_eq8a` | retained L68 comparator | D23 selected ladder matches lead binding pattern | modest but visible financial/mechanism effects |
| `cand_l64a_l68b_eq8b` | retained combined comparator | D24 reserve check matches D23 binding pattern for `m140/m145/m175` | L68 comparator with EQ8 investment branch retained |
| `cand_l64b_l68a_eq8a` | retained L64 stress comparator | D23 selected ladder matches lead binding pattern | large financial/intermediary stress signature |
| `cand_l64b_l68a_eq8b` | retained combined comparator | D24 reserve check matches D23 binding pattern for `m140/m145/m175` | L64 stress plus EQ8 investment comparator |
| `cand_l64b_l68b_eq8a` | retained combined comparator | D24 reserve check matches D23 binding pattern for `m140/m145/m175` | L64 stress plus L68 comparator |
| `cand_l64b_l68b_eq8b` | retained all-comparator survivor | D24 reserve check matches D23 binding pattern for `m140/m145/m175` | all-comparator stress corner |

The non-executable boundary remains:

```text
L64-C_C75_IDENTITY_TIMING_HAZARD
```

It is still a source-boundary item, not a ninth `.mod` candidate.

## What D17-D24 Established

### 1. L64 is the dominant financial hotspot

D17 and D19 showed that the L64-B branch produces a much larger financial
response under monetary shocks while leaving binding counts unchanged. D18
explained the mechanism: L64-A preserves a deposit-Euler timing-complement
pattern, while L64-B loses that complement and amplifies `mu` while lowering
`n` under otherwise comparable diagnostics.

This strengthens L64-A as planning lead, but does not certify it as true. L64-B
must remain a stress comparator because it is dynamically consequential and has
a printed-source role.

### 2. EQ8 is shock-specific, not irrelevant

D17/D19 found EQ8 silent under `e_r` monetary shocks. D20 showed that this was a
shock-design limitation: direct investment shocks make EQ8-A and EQ8-B separate
cleanly. D21 and D23 then showed EQ8-B is again silent under lambda-k/QE/CBL and
policy-binding monetary shocks.

Current interpretation:

```text
EQ8 is an investment-channel branch in the current diagnostics.
```

EQ8-B remains a comparator, but it is lower-priority for policy-binding
diagnostics unless a later task directly stresses investment/capital dynamics.

### 3. L68 matters, but less violently than L64

D17 showed L68-B has a modest dynamic signature under monetary shocks. D21 made
its role clearer: L68-B is material under QE-bond and QE-capital mechanism
shocks, especially in financial/intermediary responses. D23 confirmed L68-B is
visible but modest under the selected policy-binding ladder.

Current interpretation:

```text
L68-A remains source-favored; L68-B remains a live comparator.
```

### 4. Policy-binding threshold pattern is now mapped across the finite family

D23 ran the planning lead plus one-branch comparators. It found:

```text
m130, m140: nonbinding
m145, m150: one-period binding
m175, m200: three-period binding
```

D24 checked the reserve combined corners on the essential subset:

```text
m140: nonbinding
m145: one-period binding
m175: three-period binding
```

All reserve combined corners matched the D23 selected-set binding counts and
first-binding periods. So for this diagnostic adapter, no finite branch changes
the basic lower-bound threshold pattern on the covered shocks. Branch
differences remain in financial/intermediary magnitudes, not the binding count.

## What Was Ruled In And Out

Ruled in, with limits:

```text
all eight finite candidates parse and run under isolated OccBin diagnostics used in D17-D24;
the planning-leading branch vector remains source-favored;
L64-B is a major financial stress comparator;
L68-B is a material but smaller comparator;
EQ8-B is investment-channel relevant but policy/mechanism silent in current ladders;
the diagnostic OBC threshold pattern is branch-invariant across the finite family on covered shocks.
```

Not ruled in:

```text
final BGS model
branch truth
policy IRF validity
QE/CBL transmission validity
empirical or measurement validity
pydsge validation
estimation or likelihood readiness
```

Not ruled out:

```text
L64-B as a stress/printed-source comparator
L68-B as a QE/asset-base comparator
EQ8-B as an investment-channel comparator
L64-C as a source-boundary problem
possible source/code/measurement issues outside the D17-D24 diagnostic ladders
```

## Remaining Blockers Before Finality

The main blockers are now clearer:

1. Source truth is still unresolved for branch ambiguities. Runtime evidence
   can rank stress signatures, but cannot prove whether L64-A, L68-A, or EQ8-A
   is the true BGS interpretation.
2. L64-C remains a source-boundary timing/identity hazard. It is not
   executable as a finite candidate without a precise equation contract.
3. The OBC adapter is diagnostic. It shows controlled constrained-rate behavior
   but does not by itself validate policy IRFs or BGS policy economics.
4. QE/CBL measurement and transmission are not validated. D21 only showed
   mechanism observability and branch sensitivity under direct shocks.
5. The current family is a candidate-family map, not a final implementation
   package. A final model claim would need a separate source/economic decision
   or an honest non-identifiability report.

## Recommended Next Task

The next task should not be another small OccBin ladder unless a specific new
question appears. The next useful task is:

```text
BGS_D26_FINAL_DEBUG_REPORT_OR_NON_IDENTIFIABILITY_DECISION_GATE
```

This gate should decide between:

```text
documented planning-leading candidate with retained comparator family
```

and:

```text
honest non-identifiability report with finite candidate family
```

The gate must state what additional source evidence, economic argument, or
implementation evidence would be required to promote any candidate beyond
planning-leading status.

## Non-Claims

```text
NO_CANDIDATE_FAMILY_PRUNING
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BGS_CORRECTNESS_CLAIM
```
