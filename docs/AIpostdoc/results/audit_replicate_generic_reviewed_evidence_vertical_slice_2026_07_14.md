# Audit-Replicate Generic Reviewed-Evidence Vertical Slice Result

Date: 2026-07-14

Milestone: `arc_milestone_08_generic_reviewed_evidence_vertical_slice`

Verdict: `GENERIC_REVIEWED_EVIDENCE_VERTICAL_SLICE_ACCEPTED_WITH_LIMITS`

## Outcome

The generic `audit-replicate reviewed-evidence-replay` command now owns one
frozen reviewed-package workflow from explicit paper identity and immutable
local input through a non-authoritative child adapter, controller-recomputed
manifest hashes, one typed adapter receipt, five controller-owned transitions,
restart-safe recovery, and a limited state-derived close.

The fresh Born-Pfeifer package replay accepted with:

- adapter receipts: `1`;
- controller-owned replay transitions: `5`;
- controller-recomputed package files: `28`;
- model execution: `false`;
- controller scientific status: `not_established_by_replay`;
- report status: `preexisting_report_bound_not_controller_authored`; and
- product readiness: `false`.

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept milestone 08 with limits | Pass: supported command binds immutable reviewed evidence, records one non-authoritative receipt and five controller transitions, resumes exactly once, validates hashes, and emits a limited close | Pass: no target-specific core branch, no adapter authority, no duplicate effect, no scientific runtime, no product promotion | The slice consumes already reviewed evidence and does not show that the generic core can normalize a fresh paper/corpus into the adapter contract | Run a fresh tractable third-case target-selection and evidence-normalization pilot through the same generic core before any new scientific runtime | Fresh-paper automation, scientific correctness, exact replication, universal replication, portability, unsupervised autonomy, or product readiness |

## Engineering Evidence

Implementation:

- `src/dynaremcp/audit_replicate.py` SHA-256 `561dcfac74706d6b05ac1da87357b048b750228e3ed87be1c51ee02fec578825`;
- `src/dynaremcp/audit_replicate_profiles.py` SHA-256 `f83833a074b89669ace8b31825c3052572b5d8c2c84ebe1c6dbd3517378c0ba7`;
- `src/dynaremcp/audit_replicate_reviewed_evidence_adapter.py` SHA-256 `82c0e64994405f262efa8311437b3145ebe2d61a6229aa27c2ab1aecac61b59b`;
- `src/dynaremcp/cli.py` SHA-256 `6f6acefe6ef7d564329996350b2ba117ef19123fd381a5463a1962593a5ccd01`; and
- `tests/test_audit_replicate_cli.py` SHA-256 `929a89b5aee96485878f5f8363f5b4c73cdb7f111f406f1ef3c10f2b3635172c`.

Focused replay tests passed `16/16`. The authority/profile regression set
passed `40/40`. The complete lane suite passed `336/336`:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest \
  tests/test_audit_replicate_cli.py \
  tests/test_audit_replicate_born_pfeifer_control.py \
  tests/test_audit_replicate_scientific_frontier.py -q
```

The new coverage includes successful replay, controller hash recomputation,
manifest/package-validation tampering, root/path/symlink rejection, unknown
adapter rejection, adapter non-authority, target-neutral core branching,
interruption after request/receipt/close, exactly-once resume, completed-run
idempotence, and identity/input drift rejection.

After the milestone close and successor-frontier update, the dedicated
mission-control suite passed `50/50`; the final combined controller,
scientific-frontier, and mission-control suite passed `386/386`. Both mission
validators accepted with
`arc_milestone_09_third_case_generic_intake_pilot` as the sole active
Audit-Replicate frontier.

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit at run | `850ded4d82ebfd95b8a0bf18b184dd88c703f1dc` |
| Command | `env CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src python3 -m dynaremcp.cli audit-replicate reviewed-evidence-replay --paper-id BORN-PFEIFER-2018-REVIEWED-PACKAGE --title 'Born-Pfeifer 2018 reviewed package replay' --evidence-root /home/chakwong/python/DynareMCP --package-manifest /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/10_report_and_code_package/package_manifest.json --package-validation /home/chakwong/python/DynareMCP/docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/10_report_and_code_package/package_validation.json --out /tmp/dynaremcp_arc08_born_pfeifer_replay_20260714_v1` |
| Environment | Python `3.11.15`; repository source via `PYTHONPATH=src`; no install |
| CPU/GPU status | CPU-only package replay; GPU intentionally hidden with `CUDA_VISIBLE_DEVICES=-1` |
| Data version | Born-Pfeifer reviewed package manifest SHA-256 `a85a28f97c0310a330e7fad285829d2528e03d9b1b9a1fba9d9c1afc77df9dbb` |
| Random seeds | N/A; deterministic package read and hash validation |
| Wall time | `0.3 s` reported by command wrapper |
| Output directory | `/tmp/dynaremcp_arc08_born_pfeifer_replay_20260714_v1` |
| Plan | `docs/plans/audit_replicate_generic_reviewed_evidence_vertical_slice_2026_07_14.md` |
| Result | `docs/AIpostdoc/results/audit_replicate_generic_reviewed_evidence_vertical_slice_2026_07_14.md` |

Key fresh-run artifact hashes:

| Artifact | SHA-256 |
| --- | --- |
| `run_manifest.json` | `e20c7f4322b1f8d36f69d502156cee0e1cf2342ba981130c2117f53f9ef702b4` |
| `controller_state.json` | `d0d8edfbc6b2a8e5a0711506cb516b5716dab18af831c17138a4decb9e9711d8` |
| `diagnostics/reviewed_evidence_adapter_receipts.jsonl` | `f75025666c3cfd1ecdc593e18827ef77fc7422dc3b193952cd3cbda2506e4934` |
| `diagnostics/reviewed_evidence_transitions.jsonl` | `d27990f202be11674c1e59944779105308ac681c350554cef6e0e655a827452c` |
| `diagnostics/reviewed_evidence_close.json` | `9f40abe981fb3706bb46b3cbc2e1a45493ef926051a7f1ec47fc9fc5bcd44f57` |
| `diagnostics/reviewed_evidence_close_manifest.json` | `ccb50cab54773b74b2f9bbc8f5d87a5bbd858a1a4b6a67cce1da9912a06bfa27` |

## Preexisting Package Checks

Both reviewed package verifiers passed in check-only mode before the fresh
replay. Born-Pfeifer explicitly reported `model_execution_performed: false`;
Hansen performed only package/hash checks. Both lane and repository mission
validators accepted before the smoke.

## Failure Classification

The first smoke command used `python3 -m dynaremcp.cli` without an installed
package or `PYTHONPATH=src` and failed before controller creation with
`ModuleNotFoundError: No module named 'dynaremcp'`. This was an environment
entry-point mismatch, not controller, adapter, package, numerical, or
scientific failure. No output run directory was created. The corrected command
used the repository source path and passed without installation.

## Post-Run Red Team

Strongest alternative explanation: the vertical slice may be overfit to a
ready-made package-manifest vocabulary even though its code contains no paper
identity branch. A third paper could expose package-schema or evidence-role
normalization gaps before any scientific method becomes relevant.

What would overturn the engineering conclusion: a fresh target whose ordinary
corpus/package cannot be represented without paper-specific controller logic,
or an interruption that duplicates the adapter receipt or close effect.

Weakest evidence: the fresh smoke tested the final non-interrupted path against
Born-Pfeifer; interruption paths are synthetic tests rather than a second
fresh-process package replay.

## Ledger Separation

- Engineering correctness: accepted for this frozen-evidence vertical slice.
- Numerical or sampler validity: not run and not established.
- Scientific interpretation: inherited reviewed package status was bound as
  preexisting evidence; no new scientific conclusion was produced.

## Boundary

This result is integration evidence only. It does not establish fresh-paper
automation, scientific correctness, exact replication, universal replication,
provider portability, publication readiness, or product readiness.

## Handoff

Milestone 08 is recorded `complete_with_limits`. The active successor is
`arc_milestone_09_third_case_generic_intake_pilot`, governed by
`docs/plans/audit_replicate_third_case_generic_intake_pilot_2026_07_14.md`.
Its authorized next action is public target comparison, source/code identity,
and evidence-role normalization only; it does not authorize scientific model
execution.
