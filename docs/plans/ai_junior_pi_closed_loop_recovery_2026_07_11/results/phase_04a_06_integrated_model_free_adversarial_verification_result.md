# Phase 4A-6 Result: Integrated Model-Free Adversarial Verification

Date: 2026-07-12

Status: `ACCEPTED_LOCAL_MODEL_FREE_AFTER_BOUNDED_RESULT_AND_P4A7_PLAN_REVIEW`

## Outcome

The exact combined P4A implementation passed the integrated model-free gate.
All 28 predeclared exploit/positive cases matched their frozen expected
outcome, the complete trusted seven-file AI Junior PI suite passed without
exclusions, two sealed G1 builds were byte-identical across every promotion-
bearing artifact, the deliberate Phase 3 mission-control pin remained
unchanged, and every live Phase 4 path remained absent.

This is local engineering acceptance evidence only. It is not G2, a live
provider/model run, authorization, product readiness, hostile-host security,
benchmark victory, funding readiness, or scientific correctness.

## Pre-Run Contract

The final evidentiary run was bound before execution to
`phase4/phase_04a_06_frozen_input_inventory.json`, SHA-256
`75ed6e30c566d77e753388c70fab32beba86d5f6b968de86741394a60029be38`.

The inventory contains 28 unique case IDs, resolvable positive controls, exact
fixture/source/test hashes, normalized expected outcomes, exact commands, the
seven-file test universe, credential-stripped CPU-only environment, and the
only four allowed sandbox deselections. It contains no retrospective actual-
outcome fields.

The inventory was revised once before the final evidentiary run because the
delayed-segment case's declared focused command omitted its direct node. The
node was added, the earlier diagnostic runs were not counted as final evidence,
and the complete matrix was rerun from the revised inventory hash.

## Direct Evidence

| Artifact | SHA-256 | Role |
| --- | --- | --- |
| frozen input inventory | `75ed6e30c566d77e753388c70fab32beba86d5f6b968de86741394a60029be38` | pre-run cases, commands, hashes, expectations |
| command results | `f8e07a9c06d68f358761e0e52e58e17f476f952961a93d10ad962d4672fa4b48` | exact execution contexts and outcomes |
| deterministic build comparison | `531509824a4c556042def40ad4889faf88334ec5c58e6f4fad4b7b764d931902` | two-build byte equality |
| path/control-plane record | `cbd24d69e298f23194cfee032551449e057e7e267a5d1a9d35afc0436d3c0ed8` | Phase 3 pin and live-path absence |
| integrated replay record | `aa3b6f92fc1de16840be0db4acc1d758669657f2f5caa831c9881f53d64fd59f` | 28 actual outcomes bound to pre-run rows |

The replay validator confirmed all 28 expected and actual ID sets are equal,
all normalized outcomes match, all positive controls pass, and every
supporting artifact hash resolves.

## Verification Matrix

| Check | Final outcome |
| --- | --- |
| focused immutable exploit/positive matrix | `34 passed in 1.39s` |
| sandbox Phase 4/G1 non-socket suite | `289 passed, 4 deselected in 14.48s`; exactly the four frozen socket nodes |
| trusted exact Unix-socket slice | `4 passed in 0.03s` |
| trusted complete seven-file suite | `517 passed in 23.33s`; zero deselection, skip, xfail, or collection error |
| Python compilation | PASS |
| in-scope `git diff --check` | PASS |
| sealed G1 two-build comparison | archive, manifest, candidate, stdout, and stderr all byte-identical |
| mission-control validator | accepted before and after, Phase 3 pin unchanged |
| milestone snapshot | accepted before and after, Phase 3 stage unchanged |
| canonical live paths | all absent |

Aggregate counts are explanatory. The primary evidence is the 28-row replay
whose exact fixtures, expected reasons, positive controls, and actual outcomes
are bound independently.

## Repair Found During P4A-6

The pre-run audit found the original P4A-2 nested-reasoning function-call
fixture (`2d8126...`) was preserved in the normative contract and red baseline
but not in the executable immutable-fixture parameterization. A single
test-only row was added. It now fails closed with
`added_reasoning_not_empty`; the focused six-fixture SSE matrix passed and the
same independent reviewer agreed the supplement closed coverage without
weakening any assertion or changing production source.

No production implementation change occurred during P4A-6.

## Boundary Check

- provider/model contacted: no;
- Claude/Codex worker launched for execution: no;
- packet freezer invoked: no;
- historical packet/request refreshed: no;
- canonical authorization written: no;
- attempt record written: no;
- capture/current-core written: no;
- Phase 4 result written: no;
- accepted live-shaped G2 fixture created: no;
- P4B executed: no.

The historical packet remains at SHA-256 `fc257f09...` and is still stale,
structurally invalid, and non-authorizing.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| nominate P4A-6 for bounded result/next-plan review | 28/28 cases match, all scoped positives pass, exact full suite passes, deterministic G1 reproduces, synthetic evidence remains nonpromotable, live paths absent | no execution veto remains | closeout transition and final packet-bound artifact set still require review | review this result and the P4A-7 closeout subplan; repair any material finding before mission-control edits | G2, provider/model behavior, authorization, hostile-host security, readiness |

## Ledger Separation

| Ledger | Verdict |
| --- | --- |
| engineering correctness | PASS for the integrated local model-free P4A target under the trusted single-Linux-supervisor boundary |
| numerical/scientific validity | not applicable; no numerical or scientific experiment occurred |
| operational product evidence | not tested; no model worker supplied a live action |
| comparative evidence | not tested |

## Post-Run Red Team

The strongest alternative explanation is that these tests and deterministic
artifacts establish a carefully bounded local implementation, not provider
compatibility or hostile-host attestation. A privileged kernel, debugger, or
compromised supervisor remains outside the claim. The conclusion would be
overturned by any preserved exploit passing, a missing case binding, a source
hash drift, a nonidentical deterministic artifact, synthetic publication,
live-path creation, or a trusted-suite exclusion.

## Handoff

The independent bounded reviewer returned `VERDICT: AGREE` for this result,
the integrated record, and the revised P4A-7 closeout/control-plane transition
plan. P4A-7 may create the final
P4A result, final implementation-review bundle, and truthful P4B authorization
frontier. It may not create authorization, attempt, capture, current-core, or
Phase 4 result artifacts and may not execute P4B.
