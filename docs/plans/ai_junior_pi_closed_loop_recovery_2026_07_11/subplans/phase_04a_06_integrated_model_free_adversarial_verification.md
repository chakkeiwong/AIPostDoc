# Phase 4A-6 Subplan: Integrated Model-Free Adversarial Verification

Date: 2026-07-12

Status: `REVIEWED_ACCEPTED_FOR_LOCAL_MODEL_FREE_EXECUTION`

## Phase Objective

Verify the complete repaired P4A implementation as one model-free system rather
than as seven isolated fixes. Re-run every immutable exploit, positive fixture,
schema/lifecycle matrix, transport boundary, deterministic G1 build, execution-
identity binding, snapshot mutation, and publication-negative test against one
exact source snapshot. Produce an integrated verdict that can hand off to
P4A-7 closeout without creating any live-looking accepted G2 artifact.

## Entry Conditions Inherited From P4A-5

- P4A-0 stale-packet quarantine remains in force.
- P4A-1 through P4A-3 are locally accepted at their exact target classes.
- P4A-4's deterministic archive repair and P4A-5's causal runtime repair have
  one combined implementation-review verdict of `AGREE`.
- Both P4A-5 immutable red fixtures fail closed.
- The refreshed deterministic G1 archive, manifest, candidate, exact synthetic
  stdout, and empty stderr exist and validate.
- The P4A-5 result and green replay record are hash-bound.
- Mission control remains pinned to accepted Phase 3.
- No canonical authorization, attempt, capture, current-core, Phase 4 result,
  or P4B execution exists.

## Required Artifacts

- this reviewed subplan;
- pre-run frozen input inventory with exact source/test/plan/result/fixture
  hashes, interpreter, environment, test universe, command IDs, and expected
  case outcomes;
- post-run integrated immutable exploit replay matrix covering P4A-1 through
  P4A-5 and binding every actual outcome to the pre-run inventory;
- complete model-free test manifest with exact argv and trusted/sandbox context
  labels;
- two-build deterministic G1 comparison record;
- protected-path absence record;
- `phase4/phase_04a_06_integrated_adversarial_verification_record.json`;
- `results/phase_04a_06_integrated_model_free_adversarial_verification_result.md`;
- refreshed `subplans/phase_04a_07_closeout_control_plane_transition.md`;
- bounded P4A-6 result and P4A-7 plan review bundle.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the exact combined P4A source fail every reproduced exploit while preserving every declared positive path, deterministic dependency, nonpromotion boundary, and no-live-side-effect invariant? |
| Baseline | the seven immutable false-pass families recorded by P4A-0 through P4A-5 plus the accepted positive fixtures and deterministic G1 reconstruction |
| Primary criterion | every immutable exploit fails with its declared normalized reason; every scoped positive passes; the complete trusted AI Junior PI suite passes; two G1 archive/manifest/candidate builds are byte-identical; model-free synthetic execution cannot satisfy live schemas, G2, or publication; all protected live paths remain absent |
| Vetoes | any exploit passes; a positive fails for an unexplained reason; test selection omits a repair family; sandbox socket failure is reported as implementation failure or ignored without trusted rerun; runtime-only synthetic fields are called deterministic promotion evidence; a live-shaped accepted G2 fixture is created; any canonical live output appears |
| Explanatory only | aggregate test count, elapsed time, runtime PID/cwd/timestamps, file count |
| Not concluded | G2, live provider/model behavior, product readiness, benchmark victory, scientific correctness, funding readiness, hostile-host security, authorization |
| Artifact | pre-run frozen input inventory, post-run integrated replay record, result note, trusted test transcript summary, deterministic build comparison, protected-path absence record |

## Skeptical Plan Audit

- Wrong baseline: use the preserved exact exploit bytes and scoped positives,
  not generic malformed inputs or only current unit tests.
- Proxy promotion: test counts and synthetic G1 PASS are supporting evidence;
  promotion requires every named exploit family and no-live-path invariant.
- Missing stop: stop on any unexpected in-scope file change, exploit pass,
  unexplained positive failure, live-path creation, or need for provider/model
  execution.
- Unfair environment: run socket/C transport tests in trusted context and
  label sandbox-only failures as sandbox evidence. Run ordinary tests in the
  project environment without GPU initialization.
- Hidden assumption: the single trusted Linux supervisor is the reviewed
  threat boundary. Do not silently broaden the claim to hostile local actors.
- Artifact adequacy: freeze the inputs and expected outcomes before execution,
  then bind actual results and result-artifact hashes in a distinct post-run
  record. Record every excluded test and why. No aggregate count may hide a
  deselected exploit.
- Meaningless success risk: a green suite could reflect stale fixtures. Rehash
  every immutable fixture and assert each expected pre-repair behavior field
  plus current post-repair rejection.

Audit verdict: `PASS_FOR_READ_ONLY_PLAN_REVIEW_ONLY`. Do not execute until the
combined P4A-4/P4A-5 implementation review and this subplan both agree.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| existing trusted Python environment | P4A-1 through P4A-5 checks | exact environment already exercised without installs | interpreter or dependency drift changes behavior | record Python executable/version and compile first | reviewed baseline |
| trusted rerun for four socket tests | reproduced workspace sandbox `EPERM` plus trusted green slice | distinguishes sandbox policy from transport correctness | trusted run omitted or broader permissions hide another failure | collect exact four node IDs, run separately, then run complete trusted suite | reviewed environment rule |
| two deterministic G1 builds | P4A-4 contract | verifies promotion-bearing archive/manifest/candidate reproducibility | runtime preflight record variation is misreported as nondeterminism | compare only deterministic artifacts byte-for-byte; hash stdout/stderr separately | reviewed evidence rule |
| no live-shaped accepted G2 fixture | P4A-5 boundary | avoids manufacturing the evidence under test before P4B | unit fixture is later mistaken for live G2 | test live primitives independently and assert synthetic publication rejection | reviewed safety rule |
| mission control stays at Phase 3 | master program P4A-7 rule | prevents intermediate repair evidence becoming active-product state | P4A-6 result is overreported as active Phase 4 | validate mission state unchanged before and after | reviewed control rule |

## Frozen Test Universe And Execution Environment

The authoritative complete P4A-6 test universe is exactly these seven files:

1. `tests/test_ai_junior_pi_cli.py`
2. `tests/test_ai_junior_pi_closed_loop.py`
3. `tests/test_ai_junior_pi_g1_bundle.py`
4. `tests/test_ai_junior_pi_phase4.py`
5. `tests/test_ai_junior_pi_physical_loop.py`
6. `tests/test_ai_junior_pi_restart.py`
7. `tests/test_mission_control.py`

The interpreter is
`/home/chakwong/miniconda3/envs/tfgpu/bin/python3`, observed before execution as
Python `3.11.15` with pytest `9.0.2`. Every test command sets
`CUDA_VISIBLE_DEVICES=-1` before Python starts and sets `PYTHONPATH=src`.
Provider credentials (`ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`,
`OPENAI_API_KEY`, and `CODEX_API_KEY`) must be absent from the test process.

The exact sandbox non-socket command is:

```bash
env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u OPENAI_API_KEY -u CODEX_API_KEY CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src /home/chakwong/miniconda3/envs/tfgpu/bin/python3 -m pytest -q tests/test_ai_junior_pi_g1_bundle.py tests/test_ai_junior_pi_phase4.py -k 'not request_envelope_surplus_probe_preserves_real_socket_timeout and not request_envelope_surplus_probe_rejects_real_socket_duplicate_and_restores_timeout'
```

Exactly four tests, and no others, may be deselected by that command. They are
the three parameterizations and one duplicate-frame test listed below. Any
other deselection is a veto.

The exact trusted Unix-socket command is:

```bash
env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u OPENAI_API_KEY -u CODEX_API_KEY CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src /home/chakwong/miniconda3/envs/tfgpu/bin/python3 -m pytest -q 'tests/test_ai_junior_pi_phase4.py::test_request_envelope_surplus_probe_preserves_real_socket_timeout[None]' 'tests/test_ai_junior_pi_phase4.py::test_request_envelope_surplus_probe_preserves_real_socket_timeout[0.0]' 'tests/test_ai_junior_pi_phase4.py::test_request_envelope_surplus_probe_preserves_real_socket_timeout[0.25]' tests/test_ai_junior_pi_phase4.py::test_request_envelope_surplus_probe_rejects_real_socket_duplicate_and_restores_timeout
```

The exact complete trusted command is:

```bash
env -u ANTHROPIC_API_KEY -u ANTHROPIC_AUTH_TOKEN -u OPENAI_API_KEY -u CODEX_API_KEY CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src /home/chakwong/miniconda3/envs/tfgpu/bin/python3 -m pytest -q tests/test_ai_junior_pi_cli.py tests/test_ai_junior_pi_closed_loop.py tests/test_ai_junior_pi_g1_bundle.py tests/test_ai_junior_pi_phase4.py tests/test_ai_junior_pi_physical_loop.py tests/test_ai_junior_pi_restart.py tests/test_mission_control.py
```

No deselection, skip, xfail, or collection error is permitted in the complete
trusted command. Trusted execution is limited to those pytest argv vectors. It
must not invoke `scripts/phase4_authorized_treatment.py`,
`scripts/phase4_freeze_authorization_packet.py`, any `codex`/Claude/provider
launcher, or any network client. The credential-stripped environment, exact
pytest node selection, pre/post protected-path inventory, and a static check of
the selected tests and fixtures are the boundary controls. Trusted permission
exists only to allow the four local Unix-socket tests; it is not authority for
an Internet/provider request or canonical-path write.

## Case-Level Artifact Contracts

Before any P4A-6 test runs, freeze a pre-run input inventory. Each case row must
contain:

- stable `case_id`;
- `phase_id` and exploit/positive `family_id`;
- immutable fixture path and SHA-256, or an explicit `fixture_not_applicable`
  reason for code-generated mutation cases;
- the preserved pre-repair assertion;
- exact expected normalized post-repair reason or declared positive outcome;
- `positive_control_id`, with its path/hash when file-backed;
- exact `command_id`, argv, interpreter, environment, and trust context;
- the source/test/contract hashes on which the expected result depends.

The pre-run inventory must not contain claimed actual outcomes or hashes of
artifacts that do not yet exist. Its status is `FROZEN_INPUTS_NOT_RESULTS`.

After execution, the integrated replay record must bind the pre-run inventory
by path and SHA-256 and add, for every `case_id`:

- actual exit/pass/fail outcome;
- actual normalized reason and whether it exactly matched expectation;
- positive-control outcome;
- command transcript/result artifact path and SHA-256;
- any repair round or an explicit `none` value.

The post-run result inventory separately binds the integrated record, build
comparison, protected-path record, result note, and next-plan review artifacts.
Missing case rows, duplicate IDs, unresolved positive controls, or an outcome
inferred only from an aggregate test count are vetoes.

## Required Checks And Tests

1. Freeze the pre-run inventory and exact hashes of every in-scope module,
   selected test, immutable fixture, P4A result, normative contract, archive,
   manifest, candidate, and preflight stdout/stderr using the case schema above.
2. Re-run P4A-1 nested-tool and duplicate-member JSONL fixtures plus scoped
   positives.
3. Re-run P4A-2 actionable/impossible/sparse/duplicate SSE fixtures plus
   diagnostic and live-request-bound positives.
4. Re-run P4A-3 reflected-credential and delayed/duplicate framing fixtures,
   static relay harness, secret normalization, and exact four trusted socket
   tests.
5. Re-run P4A-4 forged pytest transcript and deterministic archive dependency
   controls, including two byte-identical builds.
6. Re-run P4A-5 fake PID/cwd/2040 and caller-publication fixtures, live/synthetic
   schema disjointness, process observation, chronology, coherent multi-file
   rewrite, duplicate JSON, snapshot inventory, mutation timing, final
   protected-output recheck, and exclusive-result tests.
7. Run Python compilation and `git diff --check` for all in-scope files.
8. Run the exact frozen non-socket command and require only the four declared
   socket-test deselections.
9. Run the exact four frozen socket node IDs trusted, then the exact seven-file
   complete trusted command with no deselection, skip, xfail, or collection
   error. Confirm the credential-stripped, no-launcher boundary in both records.
10. Run mission-control and milestone validators before and after; require the
    conservative Phase 3 pin to remain unchanged.
11. Prove historical packet/request remain stale and all canonical live output
    paths remain absent.
12. Write the post-run integrated record and result inventory, draft P4A-7, and
    obtain bounded read-only result/next-plan review.

## Repair Loop

For a fixable failure, preserve the failing bytes and exact command, patch the
smallest responsible source or test, rerun the focused exploit, then repeat the
complete matrix. Any source change invalidates the hash inventory and requires
the deterministic G1 two-build check again. Any material trust-boundary or
schema change requires another bounded implementation review. Five rounds for
one unchanged blocker is the ceiling.

## Forbidden Claims And Actions

- No provider/model/public-network call, packet freezer, canonical
  authorization, attempt, capture, current-core, Phase 4 result publication,
  treatment launcher, or P4B.
- No accepted live-shaped G2 fixture or synthetic-to-live relabeling.
- No aggregate green test count may substitute for the named exploit matrix.
- No sandbox socket failure may be used to claim the implementation is broken
  without the trusted rerun.
- No P4A-6 result or reviewer may authorize human, runtime, product, funding,
  or scientific boundaries.

## Exact Next-Phase Handoff Conditions

Advance to P4A-7 only when every immutable exploit and scoped positive is
accounted for, all focused and complete checks pass in the correct environment,
the deterministic artifacts reproduce, model-free evidence remains
nonpromotable, mission control remains pinned, all live paths remain absent,
the integrated record/result and P4A-7 subplan exist, and a bounded read-only
reviewer agrees with the result and closeout plan.

## Stop Conditions

- any immutable exploit passes or its baseline hash changes unexpectedly;
- an unexplained positive path fails;
- a required trusted check cannot be run;
- a canonical live output appears;
- a provider/model call or packet freeze would be required;
- an in-scope file changes concurrently;
- review does not converge after five rounds.
