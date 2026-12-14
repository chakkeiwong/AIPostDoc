# Resource, Output-Gap, And Observable Contract

Date: 2026-06-07

Scope:

```text
SW macro resource spine
BGS flexible-output gap
BGS policy and QE observable extensions
```

## Contract Table

| contract_id | object | source anchors | BGS/YAML target anchors | provisional convention | smallest diagnostic | non-claim |
| --- | --- | --- | --- | --- | --- | --- |
| `IFRSC-001` | aggregate resource constraint | SW `.mod` resource row lines 274-275; `SWMOD-SEQ-020` | YAML line 37 sticky resource row; line 100 flex resource row | resource constraint inherits the SW macro absorption row: consumption, investment, government spending, and utilization cost | compare SW resource row to BGS line 37 after notation changes | no welfare or resource-cost completeness claim |
| `IFRSC-002` | bank/QE balance-sheet objects | canonical authority: GK2013 bank/QE rows `SEQ-GK2013-007` to `SEQ-GK2013-028` and BGS target rows `SEQ-BGS-003`, `SEQ-BGS-006`; support: `GKGRAFT-003` to `GKGRAFT-013` | YAML lines 56, 66, 72, 76, 77, 131-136 | bank/QE quantities live in balance sheets, market clearing, policy processes, and observables unless a BGS source row puts them in the resource constraint | verify no bank/QE variable is silently inserted into resource row line 37 | no claim that all central-bank costs are modeled |
| `IFRSC-003` | flexible output | SW flex block lines 228-251 and Taylor rule lines 290-293; `SWMOD-SEQ-014` and `SWMOD-SEQ-024` | YAML flex block lines 79-107 | `yf` is the flexible-price/wage output counterpart used for the model-consistent output gap | check flex block mirrors sticky macro families with BGS split-household deltas | no claim that GK bank frictions are removed consistently in flex block |
| `IFRSC-004` | output gap | SW Taylor rule uses `y-yf`; BGS macro alignment `SWBGS-MACRO-015` | YAML line 107 `y_gap=y-yf`; line 139 policy rule | BGS `y_gap` inherits the SW output-gap concept but feeds a policy rule with spread and OBC/QE extensions | verify policy line 139 uses `y_gap`, not raw output alone | no ZLB solution claim |
| `IFRSC-005` | seven SW macro observables | SW `.mod` measurement equations lines 315-329 and `varobs` line 402; `SWMOD-SEQ-033` | YAML lines 147-153 | GDP, consumption, investment, labor, inflation, wage, and policy observables inherit the SW-style observation spine after renaming | compare observed growth-rate rows 117-120 to observable rows 147-153 | no data or likelihood replication |
| `IFRSC-006` | BGS QE/spread observables | BGS target extension rows C.84-C.96 and QE rows; graft delta `GK-BGS-DELTA-007` | YAML lines 154-157 | `CB_Bonds_10Y`, `CBL`, `CB_Loans`, and `GZSpread` are BGS extensions, not SW observables | map each added observable to a structural or policy process row before any empirical claim | no posterior or counterfactual validation |
| `IFRSC-007` | policy and method layer boundary | SW Taylor rule row; method sources GI/Boehl/pydsge recorded as no-run/method layer | YAML lines 139-144 and QE policy lines 140-141 | monetary-policy economics and OBC/ZLB solution method must stay separate until a runtime plan is approved | check candidate package does not use OBC parser behavior as structural evidence | no pydsge/Dynare runtime validation |

## Binding Rules

Resource and output-gap conventions:

```text
y      = sticky/output level
yf     = flexible counterpart
y_gap  = y - yf
line37 = SW-style resource row
bank/QE balance-sheet quantities remain outside line37 unless source-authorized
```

Observable conventions:

```text
SW spine: GDP, Cons, Inv, Lab, Infl, Wage, FFR
BGS extensions: CB_Bonds_10Y, CBL, CB_Loans, GZSpread
```

The BGS extension observables are useful target witnesses, but they do not validate the structural
candidate or the empirical replication.

## Candidate-Search Implication

Later candidates must keep three ledgers separate:

```text
engineering/code alignment
structural model reconstruction
empirical/observable mapping
```

Passing an observable mapping cannot repair an unresolved structural interface, and passing a static
structural mapping cannot certify the data or posterior layer.

## Contract Verdict

```text
RESOURCE_OUTPUT_GAP_OBSERVABLE_INTERFACE_RECORDED
SW_RESOURCE_AND_OUTPUT_GAP_SPINE_PRESERVED
BGS_QE_SPREAD_OBSERVABLES_SEPARATED_AS_EXTENSIONS
METHOD_LAYER_RUNTIME_STILL_DEFERRED
NO_EMPIRICAL_OR_THESIS_PROGRESS
```
