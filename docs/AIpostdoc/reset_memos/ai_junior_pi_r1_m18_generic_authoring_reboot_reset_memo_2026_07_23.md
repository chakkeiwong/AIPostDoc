# AI Junior PI R1 M18 Generic Authoring Reboot Reset Memo

Date: 2026-07-23

Status: `R1_IN_PROGRESS_M18_REGRESSION_CANDIDATE_OPEN_SEMANTIC_FRONTIER`

## Mission

Build and validate AI Junior PI as a research-autonomy system that can take a
broad topic and conduct a coherent, technically serious research program with
minimal PI intervention, stopping only at genuine scientific or authority
decisions. Its primary deliverable is a human-readable research report with a
well-motivated literature survey, faithful mathematical and empirical evidence,
and a logical, coherent argument that is easy to understand and a pleasure to
read.

The industry-DSGE dossier is a developmental regression fixture for this
capability. It is not the mission and it is not authorization to select a
research question, build a DSGE/Dynare model, or execute the scientific program.

## Active Milestone And Gate

The active capability milestone is:

```text
R1_HUMAN_READABLE_LITERATURE_SURVEY = in_progress
```

R1 requires one complete rendered report whose full-content body has a
motivated spine, cumulative synthesis, accessible evidence, source and
mathematical fidelity, and a positive independent human-reader verdict. A
clean compile, page count, source coverage, local readability repair, or agent
self-summary does not satisfy this gate.

The no-build gate remains active. Until R1 is accepted and the PI accepts or
revises the research-question decision, do not:

- select a benchmark;
- author or derive a DSGE/Dynare model;
- calibrate, simulate, estimate, or construct a data panel;
- promote a candidate research question;
- resume H7 or the retired product suffix ladder automatically;
- commit or push;
- edit the protected M7 baseline or the installed readability skill.

## Mission-Control Authority

The authoritative operating contract is:

```text
docs/AIpostdoc/mission_control.md
docs/AIpostdoc/mission_control_state.json
docs/AIpostdoc/mission_control_milestones.json
```

Validate it before continuing:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
  python3 docs/AIpostdoc/validate_mission_control.py
```

The validator currently accepts. The live state still names M17 as the active
candidate and says that R1 is awaiting an independent low-context reader verdict
and the PI whole-report decision packet. M18 has been produced after that state
snapshot, but it has not been promoted in mission control. This discrepancy is
intentional evidence of an unpromoted candidate; do not silently edit the state
file or report M18 as accepted.

## Candidate And Baseline Artifacts

Protected developmental baseline (do not edit):

```text
docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_scientific_motivation_m7_2026_07_19.tex
docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_scientific_motivation_m7_2026_07_19.pdf
```

Live mission-control candidate (the state snapshot still points here):

```text
docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.tex
docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_hierarchical_m17_2026_07_23.pdf
```

M17 TeX SHA-256:

```text
5e692358db0625f6b276a59110e872ee4c8bce3c70bdcc34f582de5bfbbab36d
```

Latest unpromoted regression candidate, produced by the generic authoring
program:

```text
docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_program_m18_2026_07_23.tex
docs/AIpostdoc/literature/industry_dsge_literature_corpus_2026_07_15/10_synthesis/industry_dsge_full_content_program_m18_2026_07_23.pdf
```

M18 hashes:

```text
TeX: 455f190432910ec4f516cf7619a3f177282c228367b97d943b1ffdbcdcb9a89a
PDF: 1b46bff5dccd6dbc766f5ea2dd054e1a9dcc5568fe4d0dc768187ffefc16e4f2
```

M18 is a 119-page candidate. It preserves 118 equation blocks and the
bibliography, adds teaching prose and source-role synthesis, and has positive
bounded rendered evidence. It is not an R1 acceptance and must not be treated
as a complete document merely because it is longer or cleaner than M17.

## Generic Program And Evidence

The reusable, topic-neutral authoring program is:

```text
docs/plans/ai_junior_pi_generic_scholarly_authoring_completion_program_2026_07_23.md
scripts/scholarly_authoring_program.py
tests/scholarly_harness/test_authoring_program.py
```

Program SHA-256:

```text
9c7a0ff8bfcded27520b919416fac10d6a4f50da9367788222580d1c771fc2d6
```

Focused program-test SHA-256:

```text
6c7b92b0923441bda97a475d60d7a9bd6fc600d19bef4f3c080b137160b9f785
```

The program provides generic ordered-frontier, content-preserving delta, and
surface/interface-routing operations. It does not generate prose, certify
readability, certify mathematical truth, or choose a topic-specific mechanism.
Its purpose is to expose unresolved work, preserve reader context, measure real
source deltas, protect equations and bibliography blocks, and keep human
judgment at the semantic boundary.

M18 execution and supporting records:

```text
docs/AIpostdoc/results/ai_junior_pi_generic_scholarly_authoring_completion_program_m18_result_2026_07_23.md
docs/AIpostdoc/results/r1_program_m18_execution_record.json
docs/AIpostdoc/results/r1_program_m18_manifest.json
docs/AIpostdoc/results/r1_program_m18_authoring_brief.md
docs/AIpostdoc/results/r1_program_m18_frontier.json
docs/AIpostdoc/results/r1_program_m18_delta.json
docs/AIpostdoc/results/r1_program_m18_surface.json
docs/AIpostdoc/results/r1_program_m18_surface_audit.md
```

Recorded verification:

```text
mission-control validation: accepted
focused authoring/readability tests: 31 passed
M18 PDF: 119 pages
equation blocks: 118 before and after
bibliography changed: false
```

## Open Semantic Frontier

The execution record is deliberately open:

```text
status: candidate_produced_open_semantic_frontier
first unresolved obligation: document_contract.target_reader
remaining obligations: 1759
independent low-context reader verdict: pending
PI verdict: pending
R1: in_progress
```

The remaining obligations include the document contract, six Part judgments,
36 argument judgments, 148 support rollups, 118 equation classifications,
density dispositions, global audits, ordered Part regressions, cumulative
regressions after Parts II, IV, and VI, a complete-document regression, and the
independent reader and PI verdicts. The hierarchical and program validators
must continue to reject an incomplete semantic ledger. Do not fabricate entries
just to make a validator green.

## Reboot Procedure

1. Validate mission control and read the authoritative state. Confirm that the
   M17/M18 discrepancy remains visible and that the no-build gate is active.

2. Verify the recorded M17, M18, program, test, and PDF hashes before relying on
   any candidate or result record.

3. Read the M18 execution record, frontier record, delta, surface audit, and
   authoring plan. Treat them as process evidence, not as a reader verdict.

4. Run the generic frontier operation and begin at the earliest unresolved
   obligation, `document_contract.target_reader`. Do not jump to a conspicuous
   paragraph or an easy equation.

5. Read M18 sequentially in rendered segments of at most six pages. For each
   active argument unit, inspect its preceding boundary, the unit itself, and
   the following opening. Complete diagnosis before editing: record confusion
   anchors, missing motivation, missing prerequisites, equation interpretation
   needs, evidence-role failures, and entry/exit transition failures.

6. Edit only after the diagnosis is recorded. Preserve all substantive source
   material, equations, source qualifications, and bibliography entries. Any
   recomposition must be explained by its reader function and checked against
   source fidelity.

7. Compile the candidate and inspect the rendered local pages, then reread the
   complete Part in order. Apply the removal, swap, entry, exit, promise, and
   distinct-contribution tests to every covered unit.

8. After Parts II, IV, and VI, perform the required cumulative regression from
   the beginning. At the end, perform the complete-document regression for
   motivation, coherence, equation exposition, notation, typo/reference
   hygiene, source fidelity, pacing, and archive integration.

9. Obtain an independent low-context reader verdict on the full-content PDF.
   Then prepare the PI whole-report decision packet. Neither an agent summary
   nor a deterministic validator can substitute for these human boundaries.

10. Stop at a genuine scientific ambiguity, authority boundary, unsafe
    overlapping edit, or the PI research-question decision. Do not promote R1,
    start R2, or cross the no-build gate from local completion evidence alone.

## Clean Restart State

```text
mission: active
active milestone: R1_HUMAN_READABLE_LITERATURE_SURVEY
latest regression candidate: M18, unpromoted
live mission-control candidate: M17
generic authoring program: implemented and focused-tested
semantic frontier: open at document_contract.target_reader
remaining obligations: 1759
independent reader verdict: pending
PI verdict: pending
no-build gate: active
R1 acceptance: not established
R2/model construction: not authorized
```

This memo is a restart handoff, not a completion claim. The next agent must
preserve the distinction between a better regression artifact and evidence that
AI Junior PI has demonstrated whole-document research autonomy.
