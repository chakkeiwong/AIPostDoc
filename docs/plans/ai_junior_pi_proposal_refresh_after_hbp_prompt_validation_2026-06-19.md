# AI Junior PI Proposal Refresh After HBP Prompt Validation

Date: 2026-06-19

Status:

```text
LOCAL_PROPOSAL_REFRESH_NO_EXTERNAL_AGENT_EXECUTION
```

## Frontier

The live boundary remains:

```text
AUTHORIZE_OPTION_A_HBP_BASELINES_OR_CONTINUE_LOCAL_CONTROLLER_BUILD_AFTER_PROMPT_VALIDATION
```

This plan takes the local-only reader-facing branch. It moves the newly validated HBP baseline
prompt package into the proposal proof-ladder story so a skeptical reviewer sees the fairness
preflight before searching the evidence drawers.

## Skeptical Plan Audit

Potential flaw: adding validator evidence to the proposal could sound like the baselines have been
run.

Repair: the proposal paragraph must state that the validator does not run the baselines and that
HBP rows remain missing until separately authorized.

Potential flaw: the paragraph could become artifact-name clutter.

Repair: explain the human purpose first: a reviewer can check that the future baseline run is not
leaking the AI Junior PI answer or weakening the baseline by accident. Put exact filenames after
the purpose.

Potential flaw: long code names could degrade the rendered PDF.

Repair: rebuild the PDF, run text extraction, and scan the LaTeX log for warnings/overfull markers.

Audit verdict:

```text
PASS_FOR_READER_FACING_POINTER_REFRESH
```

## Work Items

1. Patch the proof-ladder section of:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

2. Rebuild the PDF with `latexmk`.

3. Extract rendered text with `pdftotext`.

4. Check rendered markers and LaTeX log.

5. Preserve non-claims and the live human boundary.

## Non-Claims

This refresh does not authorize or execute baseline calls, does not fill HBP baseline rows, does not
produce baseline outputs, does not score baseline behavior, does not prove AI Junior PI beats prompts
or skill files, does not prove benchmark completion, does not prove product capability, does not
authorize `.mod` or YAML authoring, does not authorize runtime/model execution, does not claim BGS
correctness, and does not claim thesis progress.
