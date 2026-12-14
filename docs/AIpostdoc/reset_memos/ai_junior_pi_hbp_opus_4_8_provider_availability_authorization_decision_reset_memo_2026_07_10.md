# Reset Memo: AI Junior PI HBP Opus 4.8 Provider Availability Authorization Decision

Date: 2026-07-10

Status:

```text
RESET_MEMO_HBP_LOCAL_FORENSICS_COMPLETE_RETRY_NOT_AUTHORIZED
```

## What Changed

The HBP lane now has a local-only decision closeout for the Opus 4.8 provider/model ambiguity.
Local wrapper inspection found no repository-side translation from `model=opus` to a concrete
Claude Opus 4.8 provider identifier. The worker settings inspected are permission policies only and
do not define model aliases.

The existing HBP invalid-run package still governs:

```text
intended target: Claude Opus 4.8
surface used: Claude Code model=opus effort=high
observed error: API Error 500 model is not available, model claude-opus-4-7
baseline answer returned: false
remaining rows launched: false
validate_hbp_baseline_results: blocked
replay review: not run
```

## Current Boundary

No new Claude/model/API call was made in this closeout. No HBP retry, alternate model, replay,
worker edit, prompt answer, `.mod`, YAML/YML, or runtime artifact was created.

The previous `claude --version` and `claude --help` permission-denied observation should be treated
only as local CLI/sandbox executability evidence. It does not prove provider/model availability.

## Next Frontier

```text
hbp_opus_4_8_retry_or_alternate_model_authorization_decision
```

Before any further HBP call, obtain one explicit human decision:

```text
authorize_minimal_non_answer_model_availability_probe
or authorize_exact_hbp_retry_under_known_opus_4_8_identifier_or_surface
or authorize_alternate_model_hbp_baseline_surface
or defer_hbp_baselines_and_continue_local_productization
```

Until then, preserve:

```text
accepted_baseline_rows=0
invalid_run_rows=1
unlaunched_rows=5
validate_hbp_baseline_results=blocked
replay_review_run=false
benchmark_or_month_5_claim_allowed=false
```

## Validation Snapshot

Mission-control validation and milestone validation accepted this blocked frontier on 2026-07-10.
The HBP approval package still validates. HBP result validation remains blocked as expected with
`incomplete_provider_model_blocked_not_failed`, zero accepted rows, one invalid-run row, five
missing rows, and no `RUN_COMPLETE`. Focused CLI tests passed: `100 passed`.

## Non-Claims

Not fresh HBP baseline behavior, not Opus 4.8 availability proof, not benchmark completion, not
Month 5 completion, not product capability, not AI Junior PI win, not funding readiness, not
scientific correctness, and not safe unsupervised autonomy.
