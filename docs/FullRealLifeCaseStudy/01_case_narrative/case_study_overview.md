# Case Study Overview

This case study records a real-life research-salvage pilot around the BGS quantitative easing model.
The stress case is representative of applied macro-finance work: a useful idea may be present, but
paper exposition, derivations, code, data semantics, and runtime behavior are not automatically
trustworthy.

The pilot uses three MCP-style tools:

- ResearchAssistant for paper/source/literature evidence;
- MathDevMCP for derivations and algebraic checks;
- DynareMCP for model-source diagnostics, branch `.mod` files, timing, and implementation gates.

## Core Lesson

The workflow must behave like a forensic post-doc, not a linear implementer and not a passive
auditor.

The correct default loop is:

```text
collect evidence -> form worlds -> derive candidates -> test worlds -> admit local propositions
-> keep parent claims blocked when needed -> write human-readable research notes
```

## Current Research State

The pilot has:

- a primary paper/source fixture;
- raw YAML and data witnesses;
- problem cards and branch ledgers;
- diagnostic Dynare `.mod` candidates;
- research dossiers;
- proposition packets for selected household, banking, OBC, and data subclaims.

The pilot does not yet have:

- a corrected full model;
- implementation-ready Dynare candidate;
- production data pipeline;
- TFP/likelihood readiness;
- thesis-grade final report.

## Why This Directory Exists

The `/tmp` pilot artifacts are useful during experimentation but are not durable. This directory is
the curated case-study fixture for future testing, critique, and tool design.
