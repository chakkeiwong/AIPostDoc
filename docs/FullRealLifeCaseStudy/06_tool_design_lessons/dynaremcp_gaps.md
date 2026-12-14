# DynareMCP Gaps From BGS Pilot

Evidence source: Phase 2 logs and artifacts.

## Blockers

- `triage_replication` expects a local source tree. The governed workflow needed a pre-clone URL/file-list triage mode that can inspect repository metadata, visible file lists, size, license, and likely model-spec files before clone/download approval.

## High-Value Improvements

- Add a YAML model-spec intake/readiness tool that can compare paper equation labels against a structured YAML file once the raw file is approved.
- Add a "paper-to-model ledger initializer" that consumes ResearchAssistant equation candidates plus source-file metadata and creates a review ledger without claiming typo authority.
- Add license/reuse warnings to replication triage: `pydsge` metadata reports MIT, while `projectlib` metadata reports no license.

## Documentation/User-Education Gaps

- The tool-design docs should emphasize that source-code metadata triage is a separate safer step before local-source static triage.



## Phase 3b Observations - 2026-05-15T01:22:38+08:00

- Useful: `paper_code_audit` classified the manually supplied paper/YAML snippets as diagnostic-only and returned `review_required`, avoiding typo overclaiming.
- High value: DynareMCP needs a richer paper-vs-YAML/model-spec audit schema that preserves PDF page anchors, YAML line numbers, comparison dimensions, and domain-review blockers, rather than relying only on string normalization.
- Blocker: no Dynare implementation should begin until the Phase 3b ledger can promote a reviewed subset; the tool should make this gate first-class.

## Phase 4-10 Research-Salvage Observations - 2026-05-15T08:47:52+08:00

- Blocker/high value: DynareMCP needs a prototype-readiness gate that refuses `.mod` generation
  unless a closed surviving world or explicitly approved reduced closed world exists.
- High value: add a `model_closure_gap` diagnostic that distinguishes missing equation,
  specialization, redundant equation, and unsupported closure invention.
- High value: add an OBC/ZLB semantics inspector for approved YAML/model-spec witnesses, separate
  from runtime execution.
- High value: add data-contract layering: formula mapping, source/date semantics, missing-data
  policy, transform preview, and likelihood readiness must be distinct statuses.
- High value: generated TFP scaffold tools should consume readiness gates and problem cards, and
  should output a blocked scaffold manifest instead of code when evidence is insufficient.
- Guidebook need: Dynare is a diagnostic harness after reconstruction, not a way to make unresolved
  economics disappear.

## Phase 5 Diagnostic Harness Gaps (2026-05-15T14:12:00+08:00)

- High-value gap: DynareMCP source-only `analyze-model-source --output-root` should retain `model_ir_v2.json` even when macro expansion or Dynare JSON is not requested. During the C.76/C.77 diagnostic branch pass, useful source evidence existed only in stdout unless captured externally.
- Release/runtime gap: system `python3` is 3.10 and failed because DynareMCP imports `datetime.UTC`, a Python 3.11 API, while `pyproject.toml` declares `requires-python >=3.10`. Either require Python >=3.11 or add a 3.10-compatible fallback. Conda Python 3.11.15 succeeded.
- Useful capability: source/timing/residual-smoke diagnostics worked well as diagnostic microscopes for branch `.mod` files.

## Iteration 8 OBC/Data Gate Gaps (2026-05-15T22:21:54+08:00)

- Blocker/high value: add an OBC/complementarity semantics inspector that reads YAML constraint
  blocks, `x_bar`, and shadow-rate equations and emits a typed complementarity artifact.
- High value: tag equations like `r=rn` as `obc_source_placeholder` so code generation does not
  treat them as ordinary unconstrained linear equations.
- High value: support data-contract status levels: formula-only, exploratory source contract,
  row-level transform preview, production-approved, likelihood-ready.
- Tool limitation: residual/equation diagnostics remain source-level; they cannot certify OBC
  runtime behavior.
