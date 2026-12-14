# Born-Pfeifer Table 4 Dispatch Fallback Review

Date: 2026-07-13

Status: `R2_AGREE_WITH_RUNTIME_UNEXECUTED`

Reviewer role: independent read-only Codex reviewer

## Objective

Identify any material false-pass, process-budget, scientific-boundary, or
runtime-compatibility defect in the exact-error fallback and fixed one-case
probe before requesting runtime authority.

## Bounded Spans

- harness constants and fallback command:
  `born_pfeifer_table4_runtime.py:52-57`, `:1046-1131`;
- fixed probe branch and CLI:
  `born_pfeifer_table4_runtime.py:1253-1405`;
- focused fallback/probe tests:
  `test_born_pfeifer_table4_runtime.py:185-240`, `:475-500`;
- failure evidence and repair contract:
  `audit_replicate_second_paper_born_pfeifer_table4_partial_preflight_2026_07_13.md`;
- live-plan stopped-attempt and dispatch-probe sections only.

## Review Questions

1. Can the fallback activate on anything other than the exact observed
   `Octave:undefined-function` package-dispatch failure with an existing
   generated driver?
2. Can fallback or probe mode suppress a solver/root/runtime veto, create a
   preflight certificate, unlock expansion, or attempt more than one model
   process?
3. Is direct generated-driver invocation in the same process the smallest
   defensible compatibility repair without changing model semantics?
4. Is any scientific or authorization conclusion stronger than the preserved
   evidence?

## Required Verdict

List concrete material findings with file/line references. End with exactly
one line:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```

## Review Result

### Round 1

The reviewer found one material evidence-binding mismatch. The partial result
called implementation `11eb48d0...` with `35 passed` final, while the fixed
probe and `static_v6` bind implementation `6120beeb...`, focused tests
`165fe726...`, and `38 passed`. That ambiguity could cause authorization to
name the wrong executable candidate.

```text
VERDICT: REVISE
```

### Visible Repair

The partial result now labels `11eb48d0...` / `35 passed` a superseded
fallback-only intermediate and names `static_v6`, implementation
`6120beeb...`, test file `165fe726...`, and `38 passed` as the sole
authorization-facing unexecuted candidate. Historical executed evidence
remains bound to `ef375a8e...`; no model was rerun.

### Round 2

The reviewer found no remaining material defect. The result clearly labels
`11eb48d0...` / `35 passed` as superseded and binds the authorization-facing
unexecuted `static_v6` candidate to implementation `6120beeb...`, focused
tests `165fe726...`, and `38 passed`. The hashes match the live files and
manifest, and no runtime acceptance is implied.

```text
VERDICT: AGREE
```

This verdict accepts only the exact-error fallback, fixed one-process probe
surface, and evidence binding. It does not authorize execution, accept a
paired preflight, unlock expansion, or certify any scientific result.
