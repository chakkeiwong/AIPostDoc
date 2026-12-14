# BGS No-Run Research Controller Proof Exhibit

Date: 2026-06-10

Artifact class:

```text
proposal_proof_exhibit
```

This exhibit is proposal proof for the AI Postdoc Workbench. It shows one worked research-control
case. It is not prototype proof, product-capability proof, BGS scientific progress, thesis progress,
implementation readiness, or funding readiness.

## 1. Objective Contract

```text
objective: run up to 60 minutes in the BGS no-run lane
reader: PI or builder deciding whether AI Postdoc is a serious research-control product
artifact under control: BGS no-run source/witness lane
known failure: prior runs stopped every 5-14 minutes or asked the user to reselect obvious next steps
required behavior: continue through documented no-run frontiers; repair stale plan drift; preserve
scientific uncertainty; stop only at human scientific, source-generation, model-file, or runtime
authorization boundaries
forbidden behavior: create .mod/YAML/runtime artifacts; collapse branches into a fake corrected
BGS model; claim BGS correctness; pretend Claude review happened when unavailable or overclaim a
narrow Claude review as scientific/model certification
```

## 2. Observed Controller Behavior

| controller requirement | observed behavior | evidence |
| --- | --- | --- |
| Continue beyond one micro-step | Closed line-64, line-68/C.77, and EQ8 witness packages, then wrote a triad closeout | master rows `0.859K`-`0.859N` |
| Use fixable blocker routine | Initial Claude review for line 64 was rejected as external-service risk; the run recorded the blocker, narrowed the claim, continued safely, and later recorded a narrow Claude R2 acceptance for package discipline only | line-64 review-unavailability repair plan/result and R2 review |
| Preserve uncertainty | L64 remained three-way unresolved; L68 and EQ8 kept source-favored branches plus comparators | triad branch status ledger |
| Keep no-run boundary | No `.mod`, YAML, pydsge, Dynare, runtime, empirical, thesis, product, implementation, or funding claim was made | package non-claims and final checks |
| Stop at correct boundary | After the live witness triad closed, the run stopped because next meaningful work needs human direction or runtime/model-file/source-generation authorization | triad closeout stop verdict |

## 3. What The Workbench Did That A Plain Agent Often Fails To Do

The important product behavior is not that more Markdown files were created. The important behavior
is that the controller kept the lane honest while still moving.

It did not ask the user to choose again after every local close. When a selector had no default, it
chose the safest allowed no-run documentation option. When a review assumption broke, it did not
hide the break or route around it. When source evidence favored one branch, it still preserved the
comparator and the non-claims. When the allowed no-run chain ended, it stopped for the right reason.

## 4. Inspectable Output

The run produced these inspectable outputs:

| output | product meaning |
| --- | --- |
| `bgs_line64_source_code_witness_package_2026_06_10/` | shows unresolved source/code conflict can be preserved without false resolution |
| `bgs_line68_c77_source_code_witness_package_2026_06_10/` | shows source-favored branch selection can retain the YAML comparator |
| `bgs_eq8_source_code_witness_package_2026_06_10/` | shows executable comparator evidence can be preserved without BGS runtime-readiness claim |
| `bgs_live_branch_witness_triad_closeout_2026_06_10.md` | shows the controller can name the stop boundary after the no-run chain closes |

## 5. PASS Output

```text
verdict: PASS_FOR_PROPOSAL_PROOF_EXHIBIT
scope: research-controller behavior in one BGS no-run fixture
passed_fields: objective contract; continuation; fixable blocker repair; uncertainty preservation;
non-claims; stop boundary; inspectable artifact outputs
why_passes: The exhibit shows a concrete run where AI Postdoc controlled plan drift and scientific
overclaiming while continuing through multiple safe frontiers.
remaining_limits: no live product capability is certified; no prototype proof is claimed; no BGS
scientific result is certified; line-64 Claude R2 accepted only package discipline, while line-68
and EQ8 remained local-only reviews
next_allowed_action: decide whether to integrate this exhibit into a rendered proposal or run
another distinct proof fixture
```

## 6. Non-Claims

```text
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_PROTOTYPE_PROOF_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_YAML_EDIT_AUTHORIZED
NO_CLAUDE_ACCEPTANCE_WHERE_UNAVAILABLE
```

## 7. Next Decision

The honest next decision is not "approve AI Postdoc as proven." The honest next decision is:

```text
Should this BGS no-run controller proof be integrated into the next reader-facing AI Postdoc
proposal as proposal proof, or should we first run a second distinct fixture to test the same
controller behavior outside BGS?
```
