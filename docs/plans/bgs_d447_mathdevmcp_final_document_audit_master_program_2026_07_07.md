# BGS D447 MathDevMCP Final Document Audit Master Program

Date: 2026-07-07

Status: `REVISED_AFTER_CODEX_FALLBACK_REVIEW`

Supervisor and executor: Codex.

Reviewer: local Codex fallback reviewer. Claude review was attempted and
blocked by external-disclosure policy before execution.

## Objective

Use MathDevMCP to audit and enhance the final BGS committee report package under
`docs/AIpostdoc/finalBGS/`, producing a D447 upgraded TeX/PDF only after the
audit creates reader-facing scientific improvements.

Primary target:

- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d446.tex`
- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d446.pdf`
- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d446_pdf_text.txt`

Expected D447 outputs:

- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex`
- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.pdf`
- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447_pdf_text.txt`
- `docs/AIpostdoc/finalBGS/d447_label_and_claim_inventory.tsv`
- `docs/AIpostdoc/finalBGS/d447_derivation_audit_report.md`
- `docs/AIpostdoc/finalBGS/d447_assumption_and_claim_support_audit.md`
- `docs/AIpostdoc/finalBGS/d447_math_code_alignment_audit.md`
- `docs/AIpostdoc/finalBGS/d447_repair_queue.tsv`
- `docs/AIpostdoc/finalBGS/bgs_final_mathdevmcp_audit_close_record_d447.md`
- `docs/AIpostdoc/finalBGS/bgs_final_senior_pi_readout_d447.md`

## Governing Rule

MathDevMCP is an audit and repair-guidance system, not an oracle. A MathDevMCP
diagnostic may identify a derivation gap, assumption gap, unsupported claim,
notation conflict, or code-math mismatch. It does not by itself prove that BGS
is right, prove that BGS is wrong, certify the final report, or authorize a
stronger scientific claim.

Progress requires a material reader-facing document delta: repaired TeX,
rebuilt PDF, refreshed text extract, and a close record that names the scientific
gap closed or narrowed.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does MathDevMCP expose repairable derivation, assumption, claim-support, notation, or math-code weaknesses in the D446 final BGS report, and can those weaknesses be repaired into a stronger D447 committee report? |
| Baseline/comparator | D446 final report package in `docs/AIpostdoc/finalBGS/`; source-side evidence already cited in that report; existing BGS code/evidence artifacts already in the repository. |
| Primary pass criterion | D447 TeX/PDF materially improves reader-facing derivations, assumptions, claim labels, Appendix I-L language, OBC boundary explanation, and math-code alignment without overclaiming. |
| Veto diagnostics | MathDevMCP cannot index the report; high-stakes labels cannot be located; audit output is treated as proof; unsupported stronger claims are introduced; TeX repair does not build; final PDF/text extract is stale; unrelated dirty work is modified. |
| Explanatory diagnostics | Label counts, audit row counts, search hits, tool readiness, local fallback review comments, and generated repair suggestions. |
| Not concluded | Final BGS truth, exact paper replication, exact OBC validation, same-object Appendix I-L replication, upstream pydsge patching, publication acceptance, or reviewer acceptance. |
| Artifacts | Phase subplans/results, visible ledger, external-disclosure blocker record, local fallback review record, D447 audit files, D447 TeX/PDF/text extract, final close record. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| D446 report is the baseline | User identified D446 finalBGS package as current committee report | It is the latest committed final package and the target of improvement | Auditing an obsolete draft would waste effort | Check file paths and label inventory before audit | Reviewed baseline |
| Use MathDevMCP MCP tools first | User request and available MCP surface | The tools directly support LaTeX search, derivation, assumption, claim, and code-math audits | Tool output could be overpromoted | Record diagnostic-only nonclaim in every phase | Reviewed diagnostic tool |
| Sample all high-stakes sections plus selected foundation labels | Report has 593 labels | Full manual audit of every label may be excessive; high-stakes final claims carry committee risk | Sampling misses a hidden derivation bug | Inventory labels by section and include all final-claim labels | Baseline audit scope |
| Local Codex fallback reviewer | Claude review was blocked by external-disclosure policy | Independent local advisory review catches plan flaws without disclosure | Weaker than external review | Record blocker and fallback review explicitly | Reviewed fallback |
| TeX copy D446 to D447 before repair | FinalBGS package convention | Preserves D446 and produces auditable delta | Mechanical copy without body repair could be fake progress | Compare source/PDF text before final close | Reviewed implementation path |

## Skeptical Plan Audit

Initial audit verdict: plan may proceed after local fallback review because it
has an explicit baseline, nonclaim boundary, stop conditions, concrete
artifacts, and a reader-facing TeX/PDF pass criterion. The main risks are:

- treating MathDevMCP diagnostics as proof;
- producing only audit files without document repair;
- relying on label counts as progress;
- letting any reviewer approve a scientific claim boundary;
- modifying unrelated dirty work already present in the repository.

The phase subplans below include explicit controls for these risks.

## Phase Index

| Phase | Name | Subplan | Required result artifact |
| --- | --- | --- | --- |
| 0 | Readiness, scope, and plan review | `docs/plans/bgs_d447_phase_00_readiness_and_scope_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_00_readiness_and_scope_result_2026_07_07.md` |
| 1 | Label and high-stakes claim inventory | `docs/plans/bgs_d447_phase_01_label_claim_inventory_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_01_label_claim_inventory_result_2026_07_07.md` |
| 2 | Derivation and assumption audit | `docs/plans/bgs_d447_phase_02_derivation_assumption_audit_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_02_derivation_assumption_audit_result_2026_07_07.md` |
| 3 | Math-code alignment audit | `docs/plans/bgs_d447_phase_03_math_code_alignment_audit_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_03_math_code_alignment_audit_result_2026_07_07.md` |
| 4 | TeX repair and reader-facing enhancement | `docs/plans/bgs_d447_phase_04_tex_repair_enhancement_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_04_tex_repair_enhancement_result_2026_07_07.md` |
| 5 | PDF readback, final re-audit, and close | `docs/plans/bgs_d447_phase_05_pdf_readback_final_close_subplan_2026_07_07.md` | `docs/plans/bgs_d447_phase_05_pdf_readback_final_close_result_2026_07_07.md` |

## MathDevMCP Tool Use Map

| Tool | D447 use | Boundary |
| --- | --- | --- |
| `search_latex` | Locate high-stakes claims and equation families | Search hit is not support |
| `latex_label_lookup` | Extract exact equation/prose neighborhoods | Context extraction is not audit closure |
| `audit_derivation_label` | Diagnose missing obligations around labels | Diagnostic only |
| `audit_and_propose_derivations` | Generate repair queue for derivation gaps | Proposed repair is not automatically applied |
| `audit_and_propose_assumptions` | Identify hidden or missing assumptions | Diagnostic only |
| `literature_local_audit` | Compare source assumptions to local report assumptions | Uses supplied assumptions only |
| `classify_math_claim` | Classify final claims as derivation, diagnostic, conjecture, or nonclaim | Classification is not truth |
| `audit_math_to_code` | Compare equations to selected code snippets | Structural match is not proof |
| `code_implements_equation` | Narrow equation-code term check | Diagnostic only |
| `release_readiness` | Check MathDevMCP readiness if needed | Tool readiness is not BGS report readiness |

## Review Protocol

Claude review gate was requested by the user but rejected by tool policy because
it would disclose private workspace review content to an external service.
Therefore D447 must not retry Claude, redesign prompts for Claude, or route
around the disclosure block. The D447 review trail is:

- external-disclosure blocker record in the Phase 00 result;
- local Codex fallback read-only review;
- Codex supervisor skeptical audits at every phase.

The attempted Claude command is retained only as a blocked record:

Use:

```bash
bash /home/chakwong/python/claudecodex/scripts/claude_review_gate.sh \
  --cwd /home/chakwong/python/DynareMCP \
  --review-name bgs-d447-mathdevmcp-plan-review \
  --bundle /home/chakwong/python/DynareMCP/docs/reviews/bgs_d447_mathdevmcp_plan_review_bundle_2026_07_07.md \
  --probe-timeout 90 \
  --timeout-seconds 180 \
  --max-retries 1 \
  --allow-bounded-fallback
```

Result: `BLOCKED_BY_EXTERNAL_DISCLOSURE_POLICY`.

Local fallback review may be performed by a fresh Codex reviewer or by a
documented Codex supervisor self-review when spawning a reviewer is unavailable.
Fallback review is advisory and cannot authorize human, runtime, model-file,
funding, product-capability, or scientific-claim boundaries.

## Anticipated Approvals And Boundaries

Already requested from the user in this program:

- permission to run MathDevMCP local/MCP diagnostic tools;
- permission to build the final PDF locally if TeX repair reaches Phase 5.

Unavailable in this execution:

- Claude Code review of private workspace content, because the review gate was
  rejected by external-disclosure policy.

Not authorized by this plan:

- external web retrieval;
- package installation;
- source YAML/data/model edits;
- upstream pydsge modification;
- destructive git operations;
- final BGS truth claims or exact replication claims.

## Program Stop Conditions

Stop and write a blocker result if:

- a phase cannot satisfy its evidence contract;
- local fallback review and Codex supervisor review fail to converge after five
  repair rounds for the same material blocker;
- continuing would require new external retrieval, package installation,
  private credentials, source-model edits, or a project-direction decision;
- TeX build fails in a way that cannot be repaired without changing scientific
  content beyond the reviewed scope;
- final repair would introduce claims stronger than available evidence.
