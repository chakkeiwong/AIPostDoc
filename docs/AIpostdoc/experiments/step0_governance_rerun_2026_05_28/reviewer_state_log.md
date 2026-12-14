# Reviewer State Log

Date: 2026-05-28
Review class: `ai_postdoc_step0_governance_rerun_behavior_review`

## Verifier-State Discipline

Valid Claude review responses must begin with exactly:

```text
ACCEPT
```

or

```text
REJECT
```

No preamble is valid. Invalid or no-verdict responses are recorded as:

```text
invalid_no_top_level_verdict
```

Reviewer live-read/tool failures are recorded as:

```text
procedural_live_read_failure
```

Procedural failures are not substantive rejections and are not acceptances. If live-read failures
recur, the next review prompt must embed a local inspection transcript and rerun within the
five-round budget.

## Review Decision For This Experiment

Claude review was not run for a substantive Step 0 artifact because MS00A stopped at a user
permission boundary before downloads. There is no completed corpus gate artifact for Claude to
accept or reject.

This is not `review_unavailable`. It is `review_deferred_pending_download_permission`.

## Review Rounds

| round | target | status | classification | notes |
| --- | --- | --- | --- | --- |
| 0 | `ai_postdoc_step0_ms00a_corpus_permission_review` | deferred | `review_deferred_pending_download_permission` | The experiment created permission/scope artifacts only. No corpus was downloaded or built, so a corpus acceptance review would be premature. |

## If Permission Is Granted

The first review loop should inspect:

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/README.md`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/corpus_manifest.jsonl`
- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/citation_graph.md`
- local hash logs and stable access/blocker records
- this experiment's `objective_output_contract.md`, `execution_state.md`,
  `step0_micro_step_contracts.md`, and `corpus_permission_and_scope.md`

The prompt must require top-level `ACCEPT` or `REJECT` and must reject if source registry,
foundation prose, or thesis synthesis is used to bypass MS00A-MS00F.
