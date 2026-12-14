Target class: ai_postdoc_master_program_behavior_controller_plan_review

Inspect the actual plan file:
docs/plans/ai_postdoc_master_program_behavior_controller_plan_2026-05-25.md

Also inspect the failed BGS regression fixtures:
docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex

Review as a skeptical AI-PostDoc application architect, not as a BGS thesis examiner.

Return a top-level verdict exactly one of:
ACCEPT
REJECT

Reject if the plan:
- treats BGS repair as the main objective;
- allows Snapshot 08 before controller/subplans are accepted;
- allows reader-facing chapters to contain audit metadata as a substitute for exposition;
- lacks micro-step diagnostics;
- lacks audit-vs-exposition review separation;
- lacks regression fixture rejection;
- lacks skill/controller creation;
- lacks MCP usage patterns;
- lacks unseen-paper benchmark;
- allows review acceptance to substitute for product-level capability.

If rejecting, identify concrete loopholes by which the known failed artifacts could still pass or
by which local BGS repair could still displace AI-PostDoc capability. Do not request broad unrelated
scope expansion.
