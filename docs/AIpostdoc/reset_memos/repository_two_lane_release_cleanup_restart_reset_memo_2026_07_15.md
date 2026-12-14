# Repository Two-Lane Release Cleanup And Restart Reset

Date: 2026-07-15

Status: `CLEAN_RESTART_PREPARED_NO_AUTOMATIC_SUCCESSOR`

## Mission State

This repository contains two distinct AI Postdoc lanes. Both are closed at
their current scoped frontier and neither has an automatic execution successor.

### AI Junior PI

- mission status: `complete_with_limits`;
- active phase record:
  `product_completion_epoch_01_canonical_runtime_live_worker_vertical_slice`;
- live next frontier:
  `single_user_scientific_utility_awaiting_research_goal`;
- canonical runtime status: optional single-user academic prototype;
- blocked reason: none for ordinary scientific work;
- unclaimed: hosted live-worker evidence, G2/G3, confirmatory comparison,
  product readiness, benchmark victory, scientific correctness, and longer
  safe supervision.

The historical Phase 5B preservation mismatch remains explicit. Its two stale
tests are not silently relabeled as passing: current recomputation records
`negative_control_failed:NC14`, Phase 5A external-binding drift, stored
validation drift, and artifact-manifest binding drift. This retired checkpoint
does not block ordinary science-first work.

### Audit-Replicate

- controller state status: `active`, with terminal frontier status
  `complete_with_limits`;
- active phase:
  `aguiar_gopinath_decision_rule_extraction_and_point_moment_comparison_complete`;
- terminal verdict: `POINT_MOMENT_COMPARISON_COMPLETE_WITH_LIMITS`;
- milestone state: registered Milestones 0 through 14 complete at their stated
  limits; no Milestone 15 exists;
- scientific result: ten Aguiar-Gopinath Table 5 population point moments were
  reconstructed from the preserved decision rule, with 8 of 10 matching the
  published cells at two decimals;
- model/Dynare/Octave execution in Milestone 14: none;
- next action class: `no_automatic_successor_human_scope_required`.

The result does not establish the complete printed Table 5 object, delta-method
standard errors, `mu_g` provenance, historical author-runtime identity,
GMM/data replication, paper correctness, publication readiness, universal
capability, or product readiness.

## Git Classification Policy

The release applies one repository-wide rule:

- track source, tests, mission control, plans, reset/result/review records,
  derivations, source maps, reader-facing packages, and exact machine-readable
  artifacts needed to reproduce or substantiate accepted claims;
- ignore caches, local agent/reviewer transcripts, replaceable build output,
  unselected retrieval/search payloads, and future prompt/response/receipt/raw
  runtime plumbing unless an evidence contract promotes their exact bytes;
- force-track exact prompt, response, fixture, authorization, compiled-bundle,
  or run-summary bytes only where current tests or accepted milestone bindings
  require them;
- preserve exact-byte upstream/evidence whitespace with narrow
  `.gitattributes` entries instead of rewriting hash-bound artifacts.

At release preflight:

```text
git ls-files --others --exclude-standard -> 0 paths
git diff --cached --check               -> pass
unstaged tracked changes                -> 0 paths
```

The retired Phase 4C authorization check was made clean-clone portable. Git
cannot encode mode `0600`; the content hash remains exact, and current code
requires a regular file with no group/world write bits instead of falsely
requiring a permission mode Git cannot reproduce.

## Verification Record

- AI Junior PI mission-control validator: accepted;
- Audit-Replicate mission-control validator: accepted;
- Audit-Replicate focused/full lane suite: `508 passed`;
- trusted clean-checkout AI Junior PI suite: `759 passed, 2 deselected`;
- deselected tests: the two historical Phase 5B assertions whose failure state
  is already recorded above and in mission control;
- focused clean-checkout compatibility suite after release repairs:
  `194 passed`;
- UNIX-socket tests: included in the trusted `759`-test pass; their untrusted
  sandbox attempts failed with `EPERM` and were not treated as code failures;
- staged diff whitespace audit: passed.

No network, GPU, new model run, scientific claim promotion, publication, or
destructive action was used for the cleanup or verification.

## Restart Procedure

From the repository root:

```bash
git status --short --branch
git log -3 --oneline --decorate
git ls-files --others --exclude-standard
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
```

Required restart invariant:

```text
branch = main
main = origin/main
worktree = clean
nonignored untracked files = 0
both mission-control validators = accepted
```

Then read, in order:

1. `AGENTS.md`;
2. `docs/AIpostdoc/mission_control.md` and
   `docs/AIpostdoc/mission_control_state.json` for AI Junior PI work;
3. `docs/AIpostdoc/audit_replicate_controller/mission_control.md` and
   `docs/AIpostdoc/audit_replicate_controller/state.json` for Audit-Replicate
   work;
4. this reset memo;
5. the plan/result/review named by the selected lane's live frontier.

## Real Decision Boundaries

Do not restart the Phase 5 suffix ladder, invent Audit-Replicate Milestone 15,
or begin confirmatory comparison automatically. A new human scope is required
for a new scientific program, confirmatory unblinding, publication/release,
claim or default promotion, new credentials or provider billing, private or
paywalled data, unusually costly compute, destructive actions, or another
commit/push.

Ordinary local scientific inspection, derivation, source-grounded planning,
short CPU diagnostics, and bounded public scholarly retrieval may proceed
under the active academic profiles once a concrete scientific question is
selected.
