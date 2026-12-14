# T9 CLI And Release Result

Date: 2026-07-15  
Status: `PASS_COMPLETE_WITH_LIMITS`  
Git baseline: `9e26921acb621f5edda190412b7b90fb360a8169`

## Delivered CLI

The existing `dynaremcp audit-replicate` command now exposes the compact core:

```text
run --case <plugin> --out <fresh-directory>
status <run-directory>
resume <run-directory>
validate <run-directory>
report <closed-run-directory>
```

`status`, `resume`, and `validate` detect `audit_run_manifest.v2` compact runs.
All legacy run directories continue through the unchanged historical handlers.

Registered plugins:

- `bgs-legacy-reviewed-v1`;
- `born-pfeifer-reviewed-v1`;
- `aguiar-gopinath-reviewed-v1`.

## Release Repairs

Skeptical release review found and repaired:

- raw ignored package dependencies in Born/Aguiar plugins, replaced by compact
  promoted review witnesses with explicit no-raw-revalidation scope;
- missing evidence-contract persistence, now frozen in each run manifest;
- unbound compact witness files, now fixed to plugin SHA-256 constants;
- `resume` validating state before event/state recovery;
- incomplete serious-run manifest fields;
- self-consistent state tamper not compared with event replay;
- ambiguous Born source-validation wording under one administrative runbook
  drift;
- incomplete Born paper title.

## Verification

Final CPU-only lane command result:

```text
658 passed in 82.53s
```

The suite includes compact CLI, three-plugin, generic workflow, restart/crash,
architecture, Aguiar witness, all legacy Audit-Replicate CLI/quarantine,
mission-control, scientific-frontier, Born, Aguiar, and paper-code tests.

Clean tar-archive candidate after final recovery-hardening repair:

```text
25 passed in 2.27s
```

The clean archive also completed one BGS `run`, `validate`, and `report`
sequence. A wheel built locally with `pip wheel --no-deps
--no-build-isolation` contained all three compact JSON witnesses:

```text
wheel_package_data_pass:dynaremcp-0.2.0-py3-none-any.whl
```

No package was installed and no network access occurred.

## Decision Table

| Field | Result |
| --- | --- |
| Decision | compact generic reviewed-evidence controller accepted with limits |
| Primary criterion | passed: fresh generic runs reach state-derived limited close |
| Veto diagnostics | passed: architecture, restart, ledger/state, provenance, archive, and package-data checks |
| Main uncertainty | legacy monolith remains; raw historical runtime outputs are not bundled |
| Next justified action | use optional compact CLI for reviewed evidence; require new scope for fresh science |
| Not concluded | universal replication, fresh model replication, exact author runtime, product readiness, publication readiness |

## Run Manifest

- source revision: `9e26921acb621f5edda190412b7b90fb360a8169` plus this uncommitted candidate;
- environment: Python 3.11, CPU-only with `CUDA_VISIBLE_DEVICES=-1`;
- data version: tracked reviewed packages plus promoted compact witnesses;
- seeds: N/A, deterministic replay and local synthetic tests;
- plan: `docs/plans/audit_replicate_refactor_program_2026_07_15.md`;
- result: this file;
- generated test/run outputs: `/tmp` only;
- model execution: none;
- GPU/network/install/publication/commit/push: none.

## Close Boundaries

Compact Born and Aguiar witnesses reproduce the accepted review record and
manifest inventory in a clean archive. They do not make ignored raw runtime
outputs available or perform current raw-package revalidation. The Born
witness permanently discloses the later administrative runbook hash drift.

Historical Milestone 14 remains complete and unchanged. This engineering
program creates no automatic scientific successor milestone.
