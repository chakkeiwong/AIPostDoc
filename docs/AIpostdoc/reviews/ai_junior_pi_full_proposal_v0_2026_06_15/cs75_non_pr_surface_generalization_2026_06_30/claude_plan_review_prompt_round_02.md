# CS75 Claude Plan Review Prompt Round 02

READ-ONLY REVIEW ONLY.

Do not edit files, run commands, launch agents, or change state.

This is a focused review of the CS75 Round 01 repairs. Do not request full artifact directories.

Round 01 asked for these repairs:

1. Limit the claim to the selected BP/PF/RR proof slice.
2. Add an explicit legacy PR-01 regression gate under the frozen CS72 scorer.
3. Label live Codex/Claude smoke as surface sanity or spot-check evidence only.
4. Require field-level captured-output provenance for every acceptance-critical scored datum.
5. Externalize the non-PR human-decision oracle/rubric in the fixture manifest.
6. Make optional Claude worker smoke non-blocking/corroborative.
7. Use the same extraction/provenance path across worker surfaces.
8. Add a non-claim that BP/PF/RR do not establish a complete future non-PR ontology.

Applied R2 repairs:

- Master program status changed to `DRAFT_R2_REVISED_AFTER_CLAUDE_REVIEW`.
- Objective now says exactly three selected fixture families: BP/PF/RR.
- Primary criterion now requires BP/PF/RR local fixtures, field-level provenance, and explicit legacy PR-01
  fixture/test gate with `score_cs72_dual_axis.py` unchanged.
- Live-surface criterion now says Codex smoke is a surface sanity check only and Claude is non-blocking
  corroboration.
- Veto diagnostics now include legacy PR-01 gate failure, field-level provenance missing, and human oracle inferred
  only from scorer logic.
- Default audit now requires an externalized human oracle and same extractor/provenance path across surfaces.
- Phase subplans now require fixture human-decision labels/rationales, PR-01 regression assertions, field-level
  provenance reports, and final non-claims for broad non-PR generalization/ontology completeness.

Please check only whether the R1 material blockers are sufficiently fixed for implementation to begin.

Findings first. End with exactly:

VERDICT: AGREE

or

VERDICT: REVISE
