# BGS Process-History Full Corpus Phase 54 Subplan

## Phase Objective

Create a compact implementation manual for the current local
`dynaremcp audit-replicate` controller surface. The manual should extract the
V18 tool-design lessons into a developer-facing command map: command, generated
or refreshed artifact, validator coverage, allowed claim, forbidden claim, and
remaining gap.

## Entry Conditions

- Phase 53 passed: V18 TeX, PDF, text extract, readback, and result note exist.
- Phase 50--52 controller surfaces passed focused tests.
- Public retrieval, fresh runtime, source edits, publication claims, product
  readiness claims, and final scientific truth claims remain forbidden.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase54_tool_implementation_manual_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/audit_replicate_compact_implementation_manual_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase54_result.md
```

## Required Checks, Tests, And Reviews

```text
rg -n "audit_replicate_.*add_parser|audit-replicate|write_.*\\(" src/dynaremcp/cli.py src/dynaremcp/audit_replicate.py tests/test_audit_replicate_cli.py
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Manual scan checks:

```text
must contain implemented/partial/blocked/planned status vocabulary
must contain not_product_readiness
must contain not_universal_paper_replication
must contain public retrieval and runtime as protected/blocked unless authorized
must not contain product-ready or final truth claims
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the current local controller command surface be explained compactly from actual code/tests rather than only from V18 prose? |
| Baseline | V18 Part II is explanatory but still long; developers need a concise command/file/validator map. |
| Primary criterion | Manual exists, maps commands to artifacts and validators, states status and gaps, and passes focused code/test/mission-control checks. |
| Veto diagnostics | Product-readiness/final-truth/public-retrieval/runtime overclaims; stale command names; hiding partial/blocked/planned surfaces; test failure. |
| Explanatory diagnostics | CLI/test grep, py_compile, focused pytest, mission-control validators, manual wording scan. |
| Not concluded | Product readiness, universal paper replication, automatic fresh-paper audit, public retrieval authorization, runtime authorization, source reading, automatic derivation, or final BGS truth. |
| Artifact preserving result | Compact manual and Phase 54 result note. |

## Forbidden Claims And Actions

- Do not run fresh public retrieval or model runtime.
- Do not edit source YAML/data/model files.
- Do not claim product readiness or universal replication capability.
- Do not claim automatic derivation, source reading, or fresh-pilot completion.
- Do not hide blocked or planned surfaces.

## Exact Next-Phase Handoff Conditions

- Compact manual exists.
- Manual is grounded in current CLI/tests.
- Checks pass.
- Result note identifies the next safe local frontier.

## Stop Conditions

Stop only if current code/tests cannot be inspected, the manual would require
public retrieval/runtime authority, or focused checks fail in a way that cannot
be repaired without crossing protected boundaries.

## Skeptical Plan Audit

Verdict:

```text
PASS_LOCAL_MANUAL_NOT_PRODUCT_DOC
```

This phase answers a real gap left by V18: the monograph teaches the design,
but a developer needs a compact implementation map. The plan is safe because it
uses only local code/test inspection and documentation edits. The main risk is
overclaiming the manual as product documentation; the evidence contract blocks
that by requiring explicit partial, blocked, planned, and nonclaim rows.
