# Audit-Replicate V39 Phase 02 Material Review R5 Bundle

Date: 2026-07-12

Review name: `audit-replicate-v39-phase02-material-r5`

Supervisor/executor: Codex

Reviewer: fresh internal Codex read-only fallback reviewer

## Boundary

Review only the bound Audit-Replicate source, tests, CLI, plan, and frozen V38
fixture regions named below. Do not edit files, run mutating commands, launch
agents, inspect the concurrent AI Junior PI implementation, or infer execution
authority from review agreement.

Claude review was blocked by external-disclosure policy before process
creation; no probe ran and no repository content was sent. This fallback has a
lower evidence class, so local tests retain the evidence burden.

This review may accept or revise Phase 02 local implementation correctness. It
cannot authorize Phase 03A, workers, retrieval, scientific runtime,
model/data/YAML changes, publication, commit/push, product claims, or
scientific claims.

## Exact Binding

Aggregate SHA-256 over complete lexicographically sorted path-bearing
`sha256sum` rows for the five named files plus all 47 regular files under the
frozen fixture:

```text
f12b7b0d67b3c218139f7dac7ad06fe9d0ef8039236efb2285f0edae4ff41cca
```

Named file hashes:

```text
a4c044a0a68384ae9a9fddedd7df4d1756c4c69ea099eeeb4773b6c4ccaee757  src/dynaremcp/audit_replicate.py
cf1364987d85cb34a465e3674a0cc7926b032f0e06fe242c38f8bbcbd19af024  src/dynaremcp/audit_replicate_profiles.py
613fd3ab64a5648a2aedf8e8213c466ee8d57169df60c9f0d13930c8efc55643  src/dynaremcp/cli.py
1290917e3d8da2971a5dfcf350b59eb00a62838ddf42a9cd25eb79f8e3756162  tests/test_audit_replicate_cli.py
03caaaaaa6b4df87c9e397732b6827c7929a11b95ac8711c6fa5ed7fd2c3e6c4  docs/plans/audit_replicate_v39_phase02_target_neutral_run_subplan_2026_07_11.md
```

Frozen fixture aggregate:

```text
1ac097399257f57ebb005fa0cede2bb1344f646b2e403ebdc72fe5eb321cce40  tests/fixtures/audit_replicate_v38_golden (47 files)
```

Recompute first. If it differs, return `REVISE` without reviewing changed
files.

## Question And Evidence Contract

Does Phase 02 provide target-neutral static profiles and exact read-only V38
compatibility without allowing writable run data to manufacture authority or
freezing post-migration V39 ledgers?

Primary criterion:

```text
generic state contains no inherited BGS or Phase-3 scientific authority;
exact V38 resolution and evidence-neutral migration work;
noncanonical authorization records never grant authority;
historical V38 prefixes are exact while valid V39 rows remain appendable.
```

Vetoes include any run-authored protected grant, legacy mutation reaching a
migration lock, valid fixture rejection, generic BGS/Phase-3 leakage,
invented migration evidence, whole-ledger freezing, or Phase 3A authority.

Not concluded: arbitrary-paper support, worker safety, scientific validity,
replication success, product readiness, or Phase 3A authorization.

## Complete Bounded Source Regions

### Profiles And Legacy Compatibility

```bash
sed -n '12,130p' src/dynaremcp/audit_replicate_profiles.py
sed -n '240,385p' src/dynaremcp/audit_replicate_profiles.py
sed -n '390,570p' src/dynaremcp/audit_replicate_profiles.py
sed -n '590,930p' src/dynaremcp/audit_replicate_profiles.py
```

These spans include generic required/forbidden files and Phase-3 tokens,
immutable profiles, initialization and run resolution, recursive commitments,
exact built-in authorization digest, tree validation, and complete
`_validate_legacy_bgs_shape()`.

### Generic Construction And Isolation

```bash
sed -n '90,115p' src/dynaremcp/audit_replicate.py
sed -n '590,1065p' src/dynaremcp/audit_replicate.py
sed -n '1130,1490p' src/dynaremcp/audit_replicate.py
```

### Protected-Action Writer And Check Path

```bash
sed -n '1723,1892p' src/dynaremcp/audit_replicate.py
sed -n '2083,2145p' src/dynaremcp/audit_replicate.py
sed -n '6151,6205p' src/dynaremcp/audit_replicate.py
sed -n '6976,6999p' src/dynaremcp/audit_replicate.py
```

The writer must validate status before any rewrite. The check path must combine
profile resolution, full run validation, and independent authorization lookup.

### Migration Construction And Complete Prefix Validation

```bash
sed -n '3650,4025p' src/dynaremcp/audit_replicate.py
sed -n '7320,7610p' src/dynaremcp/audit_replicate.py
```

The second span includes the complete bodies of
`_historical_v38_prefix_counts()`,
`_validate_historical_v38_ledger_prefixes()`, and
`_validate_bound_jsonl_prefix()` through its final short-ledger check.

### Authorization Factory, Lookup, Validator, And Frozen Row

```bash
sed -n '9745,9920p' src/dynaremcp/audit_replicate.py
sed -n '14025,14135p' src/dynaremcp/audit_replicate.py
sed -n '1p' tests/fixtures/audit_replicate_v38_golden/run/authorization_records.jsonl
```

Compare `_authorization_record_rows()` with the fixture row and digest
`40fbacc2cdfe03cf45aa4d2c5d4910aa296b483380b3095b04ac598af4f5d2d8`.
Any record set other than the exact singleton canonical row must return no
authorization and fail validation.

## Complete Bounded Test Regions

### Generic And Phase-3 Isolation

```bash
sed -n '1260,1540p' tests/test_audit_replicate_cli.py
sed -n '2025,2300p' tests/test_audit_replicate_cli.py
```

### Legacy And Authorization Attacks

```bash
sed -n '2350,2725p' tests/test_audit_replicate_cli.py
```

This includes same-shape permutations, legacy pre-lock checks, explicit
built-in relabel/mutation attacks, typed and untyped run-authored grants, the
no-rewrite assertion for `write_protected_actions()`, and reserved built-in
identities.

### Migration, Prefixes, And Positive V39 Appendability

```bash
sed -n '3690,4005p' tests/test_audit_replicate_cli.py
```

This span includes complete bodies for:

- evidence-neutral idempotent migration;
- positive migrated-V38 `scheduler-run --mode continue_once` append;
- exact preservation of historical progress/heartbeat byte prefixes;
- correlated V39 `scheduler_operation_0003` rows and final validation;
- historical prefix tamper rejection;
- copied V38-style post-prefix row rejection;
- migration-record history-expansion rejection.

Also inspect:

```bash
sed -n '1,120p' tests/fixtures/audit_replicate_v38_golden/fixture_manifest.json
sed -n '1,220p' tests/fixtures/audit_replicate_v38_golden/README.md
```

## Review Trail

- R1: six generic-isolation, legacy-exactness, writer, scheduler, identity,
  and lock findings; repaired.
- R2: same-shaped semantic permutations; repaired.
- Withdrawn R3 `64678c64...`: supervisor found missing `authorized_scope`
  commitment before verdict.
- R3 `fd0153dc...`: built-in discriminator relabel and legacy pre-lock
  type/status findings; repaired.
- R3 replacement `946fee3a...`: run-authored JSON could claim human authority;
  repaired by rejecting all appended records and making lookup independently
  fail closed.
- R4 `7ea9393a...`: no exposed-code bypass, but bounded spans omitted full
  writer/check and prefix/test bodies; withdrawn.
- Pre-R5 skeptical audit then added a direct positive post-migration V39
  scheduler append test instead of inferring appendability from negative tests.

## Final Local Evidence

All Python tests used `CUDA_VISIBLE_DEVICES=-1` before import.

```text
historical-prefix positive and negative checks: 8 passed, 276 deselected
run-authored authority and built-in mutation checks: 14 passed, 270 deselected
focused profile/generic/migration/legacy/authorization suite: 115 passed, 169 deselected
full Audit-Replicate suite: 284 passed
combined AI Junior PI CLI + Audit-Replicate suite: 384 passed
mission-control tests: 31 passed
trusted CPU-only full repository suite: 1132 passed, 78 subtests passed
Python compilation: passed
both mission-control validators: accepted, zero errors
git diff --check: passed
```

The trusted suite produced only two known TensorFlow Probability
`distutils.version` deprecation warnings.

## Required Skeptical Checks

1. Recompute and explicitly confirm `f12b7b0d...`.
2. Trace a forged appended grant through status, writer, validation, lookup,
   and action checking. It must grant nothing and cause no rewrite.
3. Confirm the untouched canonical row supports safe-local lifecycle behavior
   but no protected action.
4. Confirm factory, fixture row, and exact legacy digest agree.
5. Confirm legacy scope/type/status mutations fail before lock creation.
6. Confirm generic files/content reject BGS and all Phase-3 receipt,
   proposal, promotion, and final-packet surfaces.
7. Confirm migration invents no closure evidence, is idempotent, preserves
   exact historical bytes, accepts correlated strict V39 rows afterward, and
   rejects copied V38 rows after the prefix.
8. Look for any remaining path where run-local claims, provenance, IDs,
   scopes, status, or type become authority.
9. Confirm no Phase 3A schema, CLI, or authority exists.
10. Return `REVISE` for any material correctness issue, false exactness claim,
    hidden default, or still-omitted required review surface.

## Required Output

Return findings by severity with exact function or file/line references. State
whether the full R5 binding was recomputed. End with exactly one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
