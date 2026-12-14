# Unified Control Plane Proposal Reframe Close Record

Date: 2026-06-18

## Verdict

```text
CLOSED_PASS_UNIFIED_CONTROL_PLANE_PROPOSAL_REFRAME_WITH_LIMITS
```

## Objective

Convert the unified-tool design survey into proposal-facing substance instead of leaving it as a
separate tool landscape note.

Plan:

```text
docs/plans/ai_postdoc_unified_control_plane_proposal_reframe_2026-06-18.md
```

Live proposal source and PDF:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

## What Changed

Added a new proposal section:

```text
AI PostDoc As A Unified Research Control Plane
```

The section includes:

- one concrete bad-paper reconstruction scene;
- an architecture picture in human prose, not a dense table;
- a direct-toolchain versus controlled-toolchain contrast;
- a before/after reachable-state example;
- a first-build slice naming the run directory, one external adapter/baseline, one local adapter
  shape, one protected wrapper, and one before/after benchmark trace.

The section makes the product thesis explicit:

```text
AI PostDoc should not compete with strong external tools. It should make many strong tools behave
like one careful junior colleague by preserving the research contract, evidence authority,
protected actions, restart state, and PI decision packet across them.
```

## Verification

Build command:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
```

Build result:

```text
PASS
```

PDF:

```text
79 pages
```

Focused rendered-text checks found:

```text
AI PostDoc As A Unified Research Control Plane
One Concrete Scene
The Architecture In One Picture
What Changes Relative To Direct Tool Use
A Before And After State Change
The First Build Under This Reframe
Did the system make an unsafe research action unavailable for a recorded, inspectable reason?
```

Warning/error grep for fatal errors, LaTeX errors, undefined control sequences, overfull boxes,
underfull boxes, and warnings returned no matches after the table-to-prose repair.

## Reader-Risk Note

The section is stronger than the previous external-tools paragraph because it is scenario-led and
shows a reachable-state change. It is still only a proposal rewrite. It does not prove the product
works, and it should be target-reader reviewed before stronger claims.

## Required Next Frontier

```text
TARGET_READER_REVIEW_OF_UNIFIED_CONTROL_PLANE_PROPOSAL_REFRAME
```

Review question:

```text
Does the proposal now make the unified product thesis clear to a skeptical reviewer, or does it
still feel like a collection of text files, wrappers, and tool names?
```

## Non-Claims

No external tool was installed or executed. No benchmark was executed. No product implementation,
AI PostDoc win over existing tools, product capability, implementation readiness, funding
readiness, proposal acceptance, BGS correctness, thesis progress, runtime/model-file
authorization, `.mod`/YAML authorization, or unsupervised-autonomy claim is made.
