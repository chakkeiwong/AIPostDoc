# Scholarly Readability Mission-Control Setup Result

Date: 2026-07-19

Status: `CONTROL_PLANE_ACTIVE_M0_IN_PROGRESS_NO_READABILITY_PROGRESS_CLAIM`

## Decision

A separate, minimal mission-control lane is justified because the readability
work has repeatedly drifted from reader-facing argument construction into source
catalogues, shorter documents, scientific sidequests, review packets, or
governance artifacts. The control plane is intentionally not a second AI Junior
PI product-completion ladder.

The governing objective is reusable argument-first authoring:

```text
live puzzle
-> competing explanations
-> discriminating evidence
-> belief update
-> necessary next section
-> unresolved research question and falsifier
```

## Files Created

- `docs/AIpostdoc/scholarly_readability_mission_control.md`
- `docs/AIpostdoc/scholarly_readability_mission_control_state.json`
- `docs/AIpostdoc/scholarly_readability_milestones.json`
- `docs/AIpostdoc/validate_scholarly_readability_mission_control.py`
- `docs/plans/scholarly_readability_mission_control_setup_2026_07_19.md`
- `AGENTS.md` routing instructions for this lane

## Why This Is Not More Governance Ritual

The control plane contains six outcome milestones, but only M0 is a
non-progress-bearing prerequisite. M1 and M2 require actual TeX/PDF body repair
or an explicit transfer failure. M3 requires comparison against direct Codex plus
the existing bounded repair skill. No new runtime, controller, schema, plugin, or
argument-first skill may be built before M2 and M3.

The validator checks only structural consistency. It cannot pass readability,
mathematical integrity, source fidelity, or a milestone. The mission file lists
explicit non-progress cases and drift vetoes so that a clean build, source count,
review memo, or scientific subpass cannot be promoted into writing progress.

## Current Live State

`SR_M0_BASELINE_AND_MISSION_FREEZE` is `in_progress`.

The next action is to hash-bind and render the candidate M1 baselines, freeze the
seven reader questions and argument-state fields, and preselect one independent
scholarly artifact for M2 before drafting. M0 will not be marked complete until
those prerequisites exist. The later freeze selected the 13-page AI Postdoc
industrial-design proposal; BGS is not a required target for this lane.

## Skeptical Audit

| Risk | Verdict |
| --- | --- |
| Wrong baseline | Direct Codex plus the existing readability skill remains the comparator. |
| Governance substitution | Vetoed by requiring body or transfer evidence for progress-bearing milestones. |
| Scientific drift | Scientific subpasses are explicitly out of lane unless predeclared as writing-transfer tests. |
| Content deletion | Explicit veto; the 102-page dossier and 115-page full-content edition remain baselines. |
| PI-supplied spine hidden as autonomy | Explicit M2 veto and intervention log requirement. |
| Premature infrastructure | New runtime/schema/skill forbidden before independent transfer and M3 decision. |
| Stale state | Separate validator and live snapshot added; broader AI Junior PI mission state was not overwritten. |

Audit verdict: `PASS_FOR_MINIMAL_CONTROL_PLANE_SETUP`.

## Validation

```text
python3 -m py_compile docs/AIpostdoc/validate_scholarly_readability_mission_control.py
python3 docs/AIpostdoc/validate_scholarly_readability_mission_control.py
```

Result: accepted. The validator reports structural consistency only and confirms
that exactly M0 is in progress. The repository's broader
`docs/AIpostdoc/validate_mission_control.py` also remains valid; its shared state
was preserved because this is a separate writing lane.

## Non-Claims

- The setup itself is not readability progress.
- No authoring behavior has yet transferred.
- No reusable writing skill or runtime is justified yet.
- No full-dossier rewrite is authorized.
- No scientific research question, benchmark, model, calibration, simulation, or
  estimation decision was made.
