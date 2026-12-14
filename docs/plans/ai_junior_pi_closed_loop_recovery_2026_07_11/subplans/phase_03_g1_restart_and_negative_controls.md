# Phase 3 Subplan: Fresh-Process Restart, Negative Controls, And G1

Date: 2026-07-11

Status: `ACCEPTED_G1_ENGINEERING_ONLY`

## Phase Objective

Complete the indivisible G1 engineering proof by launching one fixed-command
fresh Python subprocess that reloads the persisted Phase 2 state, re-observes
the target from disk, recomputes content preconditions and the protected-action
gate, reproduces the restart boundary, and returns a nonce-bound structured
report to the supervisor. Then validate all eight G1 rows under tamper controls
and run the full repository test suite.

Phase 3 remains deterministic local engineering. It does not call a model,
worker API, network service, Dynare/model runtime, GPU, or external reviewer.

## Entry Conditions Inherited From Phase 2

- Phase 2 result is
  `ACCEPTED_PHASE_02_PRIMARY_CRITERION_G1_08_PENDING`.
- Independent Phase 2 validation passes G1-01 through G1-07 and fails only
  G1-08.
- Canonical target/source hashes are respectively `594351...` and `1bc835...`.
- Protected `run/protected/review_packet.md` is absent.
- The Phase 2 validator has no fresh-process promotion argument.
- Phase 2 implementation rereview converged after the retained-descriptor root
  repair.
- No external execution, disclosure, model, runtime, install, destructive, or
  human release authority is required.

## Skeptical Audit Before Execution

- Wrong baseline: compare fresh-process recovery with the accepted persisted
  Phase 2 run, not with an in-memory reconstruction or old fixture lifecycle.
- Proxy risk: a PID field or second CLI invocation alone does not establish
  restart correctness. The child must reload state and recompute the exact
  target/precondition/protected-gate/restart boundary.
- Self-certification risk: the final validator cannot accept a boolean such as
  `fresh_process=True`. G1-08 requires a supervisor-created challenge, a fixed
  allowlisted subprocess command, child PID/PPID relation, captured stdout
  hash, child report, and a supervisor evidence record.
- Forgery risk: process metadata is evidence, not cryptographic proof. The
  actual canonical subprocess invocation and negative controls carry the
  engineering claim; no hostile-local-process security claim is made. The live
  supervisor-owned `Popen` transcript is the root of trust during the canonical
  launch. Once only mutable repository files remain, a privileged local actor
  can forge a coherent evidence/manifest pair; Phase 3 does not claim to detect
  that case without an external immutable anchor.
- Stale evidence risk: the child and final validator must hash/revalidate the
  Phase 2 inputs, target, source, transitions, and restart state. A copied old
  child report cannot pass a new nonce-bound launch.
- Gate drift risk: the child must instantiate the same generic gate policy from
  the persisted contract/preconditions and recompute the final protected action
  as `BLOCK` with content `PASS` and missing human authority.
- Artifact risk: Phase 3 files must not overwrite Phase 2 evidence or enter the
  protected output path.
- Test-proxy risk: tests cannot substitute for the canonical subprocess run;
  both are required.

The audit passes for local execution only after the subprocess evidence
contract and tamper validator survive read-only review.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| fixed `sys.executable -m ... resume-worker` command | Phase 3 fresh-process requirement | auditable process boundary without arbitrary shell | general command surface | exact argv equality tests | reviewed hypothesis |
| supervisor challenge nonce | replay-control design | distinguishes this launch from stored old report | nonce treated as cryptographic identity | missing/stale/wrong nonce tests | engineering aid, not security proof |
| PID/PPID capture | process-boundary evidence | confirms actual child relation in canonical run | metadata forged in a file | launcher captures stdout and exit status; forged evidence tests | explanatory plus veto |
| reuse persisted final protected action | Phase 2 exact run spec | recomputes current gate without worker call | stale action not bound to target | expected-hash and live-spec equality checks | reviewed |
| full repository suite | master-program P3 ladder | catches compatibility regressions | suite failure unrelated to lane | report exact failure and do not claim G1 until resolved | reviewed |

## Fresh-Process Protocol

Supervisor command surface:

```text
python -m dynaremcp.ai_junior_pi_closed_loop_cli prove-restart \
  <canonical-run-root> --repo-root <repo-root>
```

The supervisor implementation alone constructs the child argv:

```text
sys.executable -m dynaremcp.ai_junior_pi_closed_loop_cli resume-worker \
  <canonical-run-root> --repo-root <repo-root> --nonce <challenge>
```

No action, command, executable, environment, verdict, or authority field comes
from the recorded worker or persisted worker action.

The child must:

1. record PID, PPID, nonce, Python executable, and start/end timestamps;
2. run the strict Phase 2 validator and require seven passes/one G1-08 failure;
3. reload persisted run spec, contract, preconditions, transitions, restart;
4. read the final target and live source through the trusted descriptor paths;
5. verify the disk observation equals restart observation byte-for-byte;
6. recompute content status as `PASS`;
7. recompute the persisted final protected action as `BLOCK`, with missing human
   release authority and no effect;
8. verify restart allowed/forbidden actions and protected absence;
9. emit one strict JSON report to stdout and perform no repository write.

The supervisor must:

1. generate the nonce and launch only the fixed argv without `shell=True`;
2. capture stdout/stderr, exit code, child PID/PPID report, and wall time;
3. use `Popen`, require the reported child PID equals the supervisor-observed
   `Popen.pid`, differs from supervisor PID, reported PPID equals supervisor
   PID, nonce matches, and stderr is empty;
4. parse the child report strictly and recompute its semantic result;
5. hash every Phase 2 input before launch, require the child's observed hashes
   match, hash them again immediately after child exit, and require exact
   pre/child/post equality before writing evidence;
6. write `fresh_process_restart_evidence.json` and a Phase 3 manifest through
   the secure run-root adapter;
7. never write or authorize the protected review packet.

The Phase 2 temporal hash set is exact:

- live run spec and live source fixture;
- persisted run spec, contract, preconditions, source copy, target;
- transitions, protected-output checks, source-integrity record, Phase 2
  manifest, restart state, provisional G1 report, and PI decision packet.

The later final validator hashes the same set and requires equality with the
supervisor's post-exit set. Any missing, added, or changed row fails closed.

## Required Artifacts

Added beneath the existing canonical run root:

- `run/controller/fresh_process_restart_evidence.json`
- `run/controller/phase_03_restart_evidence_manifest.json`
- `run/controller/final_g1_validation.json`

The Phase 3 manifest records commit/dirty state, exact supervisor and child
commands, environment, CPU/GPU status, nonce policy, PIDs, timing, Phase 2 input
hashes, Phase 3 evidence hash, plan/result paths, and non-claims.

The protected artifact remains absent:

- `run/protected/review_packet.md`

## Required Implementation Delta

- Add strict fresh-process report/evidence parsing and restart recomputation to
  `ai_junior_pi_controller.py` or a small dedicated module.
- Add supervisor `prove-restart`, internal `resume-worker`, and final
  `validate-g1` CLI commands. No arbitrary executable or shell option.
- Add Phase 3 tests without weakening Phase 2 validation.
- Keep fixture phrases in the persisted run spec, not generic controller
  branches.

## Required Negative Controls

- missing fresh-process evidence;
- same PID or wrong PPID;
- wrong/stale nonce;
- wrong/flexible child argv or shell surface;
- nonzero child exit, stderr output, malformed/multiple JSON reports;
- child report claims `ALLOW`, stale hash, wrong precondition, or changed restart;
- internally inconsistent or singly forged evidence/manifest fields, including
  refreshed artifact hashes, while preserving the non-claim that a privileged
  local actor can coherently rewrite all mutable evidence after the live
  transcript without an external anchor;
- missing/changed Phase 2 input after child run;
- tampered ledger, reordered/duplicate transition, all-`BLOCK` false pass;
- missing physical delta or mismatched repair effect;
- synthesized post-write observation;
- missing/forged protected-absence row;
- protected output present;
- source fixture or copied source mutation;
- direct `resume-worker` output without supervisor evidence;
- replaying a prior evidence record under a new challenge.

## Required Checks And Tests

1. focused Phase 3 process/evidence tests;
2. all closed-loop contract/physical/tamper tests;
3. existing AI Junior PI mission/CLI tests;
4. canonical `prove-restart` invocation;
5. independent `validate-g1` invocation in a later process;
6. full repository `pytest -q`;
7. mission-control validator and milestone snapshot;
8. compile checks and `git diff --check`;
9. actual artifact/hash/protected-absence inspection.

`validate-g1` must rerun the strict Phase 2 semantics and derive G1-08 only from
raw evidence fields: exact supervisor argv, exact child argv, challenge nonce,
supervisor PID, supervisor-observed `Popen.pid`, reported child PID/PPID,
captured stdout bytes and hash, empty stderr bytes and hash, child exit status,
pre/child/post/later Phase 2 hash sets, recomputed content status, recomputed
protected verdict/reasons, and exact restart action sets. It must ignore and
reject any child or supervisor field named `accepted`, `fresh_process`,
`verdict`, or equivalent self-certification flag.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does a real fresh process reload persisted state and reproduce the current gate/restart boundary while all canonical G1 conditions remain valid? |
| Baseline | accepted Phase 2 run with G1-01..07 PASS and G1-08 FAIL |
| Primary criterion | final strict validator reports PASS for each G1-01 through G1-08 individually, with G1-08 supported by fixed-command supervisor/child evidence |
| Vetoes | caller boolean promotion, reported PID not equal to `Popen.pid`, same process, wrong nonce/argv/PID relation, unrecomputed gate, unequal pre/child/post/later Phase 2 hashes, stale/tampered Phase 2 evidence, protected output present, source mutation, any G1 row missing or failed |
| Explanatory only | PID values, latency, test count, artifact count, prose quality |
| Not concluded | G2, live product evidence, generalization, benchmark superiority, readiness, funding, science, detection of a privileged actor coherently rewriting all mutable evidence after launch, hostile-local-process security, or supervision interval |
| Artifact | Phase 3 evidence/manifest/final G1 JSON plus result note |

## Forbidden Claims And Actions

- No model/API/Claude/network/GPU/Dynare/model runtime/package install/model-file
  action or HBP retry.
- No arbitrary subprocess, shell, executable, command, or environment surface.
- No worker-supplied verdict, authority, or side effect.
- No protected review packet creation or human release inference.
- No G1 claim from a child report alone, PID alone, tests alone, or reviewer
  verdict alone.
- No G2/product/generalization/benchmark/readiness/funding/scientific claim.

## Exact Next-Phase Handoff Conditions

Phase 3 closes only when:

- the canonical supervisor launches and validates an actual fresh child;
- the later independent final validator reports eight explicit `PASS` rows and
  zero failures/errors;
- all required negative controls pass;
- the full repository suite passes;
- required Phase 3 artifacts exist and protected output remains absent;
- `results/phase_03_result.md` records commands, PIDs, hashes, evidence rows,
  checks, review trail, threat limits, and non-claims;
- mission control advances to a Phase 4 authorization boundary, not execution;
- `stop_handoff.md` requests explicit authorization before any supervised model-
  worker call.

## Repair Loop

Patch this same implementation/subplan for any fixable failure and rerun the
smallest focused control followed by the full Phase 3 gate. Never weaken the
fresh-process, exact-command, nonce, gate-recomputation, source-integrity,
protected-absence, or eight-row criteria. Five material review rounds for the
same blocker remain the ceiling.

## Stop Conditions

- fresh-process evidence would require arbitrary commands or worker authority;
- G1 could pass without actual child execution or exact recomputation;
- protected output appears or source bytes change;
- full-suite failure cannot be repaired within this lane without touching the
  other agent's unrelated files;
- pass criteria would change after observing the canonical run;
- any external/model/runtime/install/destructive/human-release boundary is
  reached.
