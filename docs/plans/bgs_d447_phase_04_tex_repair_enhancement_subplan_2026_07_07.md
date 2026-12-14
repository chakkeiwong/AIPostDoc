# BGS D447 Phase 04 Subplan: TeX Repair And Reader-Facing Enhancement

Date: 2026-07-07

Status: `DRAFT_UNDER_REVIEW`

## Phase Objective

Patch the final report into a D447 reader-facing TeX draft that incorporates
actionable MathDevMCP audit findings without overclaiming.

## Entry Conditions Inherited From Previous Phase

- Phase 2 and Phase 3 repair queues exist.
- Repairs are TeX-facing and do not require source model/code edits.

## Required Artifacts

- `docs/AIpostdoc/finalBGS/bgs_final_committee_report_d447.tex`
- Updated `docs/AIpostdoc/finalBGS/d447_repair_queue.tsv`
- `docs/plans/bgs_d447_phase_04_tex_repair_enhancement_result_2026_07_07.md`

## Required Checks, Tests, Reviews

- Copy D446 TeX to D447 before edits.
- Apply only reader-facing repairs supported by Phase 2/3.
- Inspect source diff to ensure body changes are material.
- Search repaired TeX for dangerous overclaim terms: `proved`, `replicated`,
  `exact`, `same-object`, `truth`, `final`, `validated`.
- Local Codex fallback review of material TeX repair if the change affects
  final verdict or claim boundary. Do not use Claude for D447 private workspace
  content after the recorded disclosure block.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Do the MathDevMCP audit findings produce a clearer, safer, more complete committee report draft? |
| Baseline/comparator | D446 TeX and Phase 2/3 repair queue. |
| Primary criterion | D447 TeX has material body changes that clarify assumptions, derivations, claim classes, math-code links, or nonclaims. |
| Veto diagnostics | Only metadata changes; unsupported stronger claims; changes detached from repair queue; D446 overwritten; unrelated dirty files modified. |
| Explanatory diagnostics | Diff summary, dangerous-term search, repaired section list. |
| Not concluded | PDF readiness or final committee submission until Phase 5. |

## Forbidden Claims And Actions

- Do not overwrite D446.
- Do not add governance-only prose to the final scientific document.
- Do not introduce new source claims not supported by existing evidence.
- Do not change code or data.

## Exact Next-Phase Handoff Conditions

Advance to Phase 5 if:

- D447 TeX exists;
- body diff is material and tied to repair queue;
- dangerous-term search has been reviewed and repaired or justified.

## Stop Conditions

- Repair queue is not actionable.
- D447 TeX cannot be created without modifying D446.
- TeX repair would require a new senior PI scientific decision.
