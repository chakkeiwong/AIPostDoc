# Phase 5A Result: Paired-Pilot Static Design And Authorization Boundary

Date: 2026-07-13

Status: `ACCEPTED_STATIC_F0_DESIGN_ONLY_PUBLIC_SEED_F1_NEXT`

## Outcome

Phase 5A froze and reviewed a static design for the proposal's future paired
evaluation. It specifies six universal conditions (`C0` through `C5`), a
family-specific relevant-tool condition (`CT`), the proposal-derived
`4 BR / 3 PP / 2 RP / 1 MX` allocation, all-or-nothing scoring, resource
parity, retry and chronology rules, blinded review inputs, result uncertainty,
and separate `F2` task-construction and `F6` execution boundaries.

The live controller is still PR-01-specific. `BR`, `RP`, and `MX` coverage is
blocked and `PP` is partial. The accepted next frontier is therefore local
public-seed controller and harness feasibility (`F1`), not held-out task
construction or condition execution.

Final freeze-record file SHA-256:

```text
31af55948962d79e46a8e1f00cce7a80497080fc90d7bd7adef9ea31bf4ec5cf
```

Final packet-manifest file SHA-256:

```text
f9f322fb889382058ab3e1815463dc8eee786538021254608c362034161c1475
```

The exact-hash packet validator reports `accepted=true` only for the
`static_F0_design_only` target and states that task construction and condition
execution are blocked.

## False-Pass Repair History

The first packet reviews did not converge. Round 2 reproduced four material
false passes: declared score booleans were treated as semantic truth; arbitrary
local bytes could stand in for execution authority; condition identity could
leak into blinded review bytes; and model, isolation, custody, or senior-human
classes could be promoted from self-attestation.

The repair:

- separated structural integrity from semantic task evaluation and made
  overall `accepted`, promotion eligibility, and scientific-claim eligibility
  permanently false;
- added separately expected pre-run evaluator-gate and exact `F6`
  authorization hashes;
- bound the reviewed evaluator to the bundle scorer;
- capped model identity, filesystem isolation, evaluator custody, and manual
  senior-human evidence at locally supportable classes;
- bound normalized review inputs and outputs and rejected condition labels;
- preserved human identity as supervisor-attested, not cryptographically
  authenticated.

Round 3 then found two remaining false-success paths. The command-line checker
returned process success for a narrow integrity pass despite `accepted=false`,
and separated condition-code variants (`C-5`, `C_5`, `C 5`) evaded the lexical
blinding check. Both were repaired with direct regression tests. Round 4
verified that repair and returned `AGREE`. A required post-transition check
then found that the freeze could not survive its own legitimate handoff because
the sole validation mode required mutable external control-plane inputs to
remain live-identical. Round 5 recorded `REVISE`; the final repair separated
strict candidate acceptance from post-close static packet preservation. Round
6 verified the final `31af5594...` freeze and returned `AGREE`.

## Evidence Contract Result

| Ledger | Verdict |
| --- | --- |
| static engineering design | PASS for exact final freeze and declared `F0` scope |
| validator integrity behavior | PASS for local file/schema/cross-record/arithmetic checks and declared-evaluator consistency only |
| task-semantic truth | NOT ESTABLISHED; evaluator booleans are declared records and are not independently replayed as truth |
| execution authority | NOT ESTABLISHED as authenticated human identity; exact bytes are supervisor-attested scope records only |
| evaluator/model isolation | NOT ESTABLISHED; shared filesystem and same-surface model metadata remain unattested |
| comparative evidence | NOT TESTED; no task or condition executed |
| scientific interpretation | NOT APPLICABLE/NOT TESTED |

## Checks

| Check | Result |
| --- | --- |
| Python compilation for packet validators and focused test | PASS |
| seven JSON Schema meta-validations | PASS |
| focused Phase 5A suite after final lifecycle repair | `39 passed` |
| exact final freeze packet validation | PASS, zero errors, 23 expected artifacts |
| final freeze binding review | 23 static artifacts and 13 external bindings verified |
| strict candidate and post-close preservation modes | PASS with zero drift on close bytes; external/static drift counterexamples pass |
| final fresh Codex lifecycle review | `AGREE` at static `F0` only |
| mission-control validation before close transition | PASS |
| focused mission-control/CLI transition tests | `15 passed` |
| broad AI Junior PI sandbox regression | `562 passed, 4 failed` only at the known restricted Unix-socket `EPERM` nodes |
| exact trusted Unix-socket rerun | `4 passed` |
| in-scope `git diff --check` | PASS |

No GPU was detected, initialized, or used. No network, provider, scientific
runtime, package install, task constructor, condition worker, or adjudicator
was launched.

## Run Manifest

- git commit: `f42a7efd313ef87cdad844c0b7b217cee39828f7`
- dirty worktree: `true`; this AI Junior PI lane is untracked/modified and an
  unrelated audit-replicate lane was preserved and ignored
- environment: `tfgpu`, Python `3.11.15`
- CPU/GPU: local CPU-only static validation; GPU not initialized
- data version: canonical proposal source SHA-256
  `abc4470794d69b2a697a3bab0dd5e3efcd5d0091895e306cfa52a8036f9c827c`
- random seeds: synthetic validator fixtures use frozen local seeds only; no
  research result was generated
- wall time: short local checks only; no timed research run
- plan: `subplans/phase_05a_paired_pilot_design_and_authorization.md`
- packet: `phase5/paired_pilot_design/`
- final review: `reviews/phase_05a_lifecycle_repair_fresh_codex_review_r6.md`

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept static `F0`; continue only to local public-seed `F1` | final exact packet validates and fresh review converges | no unresolved static-design veto; live family coverage remains blocked/partial | whether a fixture-neutral controller, neutral executor, strong thin wrapper, and fair six-condition harness are feasible across all four families | review then execute Phase 5B local public-seed engineering | task quality, held-out status, model behavior, comparison, G3/G4, product/funding/scientific readiness, longer supervision |

## Post-Run Red Team

The strongest alternative explanation is that Phase 5A built an unusually
careful administrative/evaluation shell without proving that the planned
evaluator can judge real task semantics or that the controller can support the
non-PR families. The result would be overturned by drift in any final freeze
binding, a shell caller treating an integrity subcheck as acceptance, condition
identity leakage, scorer substitution, self-authenticated authority, or a
future claim that same-surface/shared-filesystem evidence is isolated
same-model G4.

The weakest evidence is the future semantic evaluator and custody layer,
because neither exists as independently trusted task evidence. That weakness
is a mandatory non-claim and later gate, not a Phase 5A pass criterion.

## Next Frontier

Use `subplans/phase_05b_public_seed_controller_and_harness_feasibility.md` only
after its distinct plan review converges and mission control transitions. Phase
5B is local public-seed engineering. It must preserve the final Phase 5A freeze
unchanged and cannot create future tasks or anchors, launch any model action,
or authorize Phase 5C.

## Non-Claims

No task construction, held-out status, model execution, evaluator truth,
authenticated human authority, filesystem/evaluator isolation, exact model
identity, senior-human verification, G3, G4, comparative performance, product
or funding readiness, scientific correctness, general reliability, or longer
safe supervision interval.
