# BGS Option 3 Branch-Preserving Authoring Sidecar Plan

Date: 2026-06-10

Status:

```text
EXECUTING_ALLOWED_SIDECARE_AFTER_OPTION3_GATE_ACCEPTANCE
```

## Objective

Create the first allowed option-3 artifact after Claude accepted the entry gate: a non-executable
branch-preserving sidecar for future model-file authoring. The sidecar must upgrade `VAR-L64A` to
official-code-supported planning status after external retrieval while retaining `VAR-L64B` and
`VAR-BASE-C/L64C`.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can we prepare a future candidate-authoring surface without creating a `.mod`, editing YAML, or authorizing runtime? |
| baseline | accepted option-3 entry gate, external retrieval package, no-run row-level plan, candidate variant dossier, comments-only template |
| primary criterion | non-executable sidecar with candidate branch vector, row obligations, source provenance, runtime revival prerequisites, and non-claims |
| veto diagnostics | executable syntax treated as model file; `.mod`/YAML file created; `L64-B/C` omitted; runtime authorized; singleton/corrected model claim |
| artifact preserving result | package under `bgs_option3_branch_preserving_authoring_sidecar_2026_06_10/` |
| not concluded | BGS correctness, executable readiness, runtime validation, empirical replication, thesis/product/funding readiness |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: starts from accepted option-3 gate, not runtime behavior |
| proxy metrics | pass: sidecar completeness is not model correctness |
| missing stop condition | pass: stop after sidecar, checks, close record, and optional review |
| unfair comparison | pass: preserves `L64-A/B/C`, `L68-A/B`, and `EQ8-A/B` |
| hidden assumptions | pass: official code remains implementation witness, not source truth |
| stale context | pass: incorporates 2026-06-10 retrieval and Claude option-3 gate acceptance |
| environment mismatch | pass: no runtime or installs |
| artifact mismatch | pass: output is exactly the allowed non-executable sidecar |

Audit verdict:

```text
PASS_TO_EXECUTE_BRANCH_PRESERVING_AUTHORING_SIDECAR
```

## Non-Claims

```text
NO_BGS_CORRECTNESS
NO_SINGLETON_BGS_MODEL
NO_CORRECTED_BGS_MODEL
NO_EXECUTABLE_BGS_MOD
NO_DYNARE_RUNTIME_VALIDATION
NO_PYDSGE_RUNTIME_VALIDATION
NO_EMPIRICAL_REPLICATION
NO_THESIS_PROGRESS_OR_FINAL_PDF_CLAIM
NO_YAML_EDIT_AUTHORIZED
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_PANEL_READINESS_CLAIM
```
