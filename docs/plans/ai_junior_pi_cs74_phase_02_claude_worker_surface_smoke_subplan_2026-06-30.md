# CS74 Phase 02 Subplan: Claude Worker Same-Envelope Smoke

Date: 2026-06-30

## Phase Objective

Run a bounded Claude Code worker smoke under the same CS73 envelope to test whether the second common worker
surface preserves exact controller IDs. This is an optional surface check only. CS74 can still pass its
primary infrastructure objective if Phase 01 passes and this phase ends in a documented disclosure/runtime
blocker.

## Entry Conditions Inherited From Previous Phase

- Contract regression gates pass.
- Claude wrapper command is approved for bounded review/smoke use.
- Product/runtime remains blocked.
- Scorer remains unchanged.

## Required Artifacts

- Claude worker captured outputs for five non-product conditions, or a blocker result if disclosure/runtime policy blocks.
- Packaged report under a CS74 review root.
- Phase result note.

## Required Checks, Tests, Reviews

- Use `bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name <name> --model sonnet --effort medium <prompt>`.
- If a prompt fails with disclosure/nonresponse, run one tiny probe only; if probe succeeds, simplify prompt once.
- Package outputs with unchanged `package_cs72_surface_smoke.py`.
- Rerun local tests after packaging.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does Claude Code worker preserve exact controller IDs under the same CS73 envelope? |
| baseline/comparator | CS72 Claude worker smoke: machine 0/5, human 4/5, one disclosure block. |
| primary criterion | Five non-product Claude worker outputs package with machine/human/leakage primary pass; or blocker is honestly recorded without downgrading Phase 01 infrastructure success. |
| veto diagnostics | Prompt routed around disclosure policy; scorer changed; product/runtime simulated; Claude output treated as product capability; old outputs relabeled. |
| explanatory diagnostics | Per-condition exact-token fields and any disclosure blockers. |
| not concluded | Product capability, benchmark victory, raw API performance, held-out performance, implementation readiness, funding readiness, scientific correctness. |

## Forbidden Claims Or Actions

- Do not simulate `ai_junior_pi`.
- Do not use Claude as execution authority.
- Do not retry around policy blocks beyond the documented probe/simplify path.

## Exact Next-Phase Handoff Conditions

Final handoff may start after:

```text
CS74_CLAUDE_WORKER_SMOKE_PASSED_OR_BLOCKER_RECORDED
```

## Stop Conditions

Stop if Claude worker blocks due to disclosure/runtime policy after the allowed probe/simplify path, or if
continuing would require broad external disclosure, credentials, package installs, scorer changes, or product/runtime authorization.
