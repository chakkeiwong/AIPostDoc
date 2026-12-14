# Final Convergence Report: Research Artifact Disposition Governance

Date: 2026-05-21

## Task

Fix the repeated thesis-synthesis governance failure by adding a hard
research-artifact disposition gate and quantitative thesis-substance gate.

## Failure Addressed

Snapshot 04 passed a qualitative Claude review as a better chapter set, but a
later quantitative audit showed weak dominance over Snapshot 03:

- one fewer PDF page than Snapshot 03;
- nearly identical TeX line count;
- zero genuinely new mathematical corrections relative to Snapshot 03;
- only 2--3 newly explicit proposition/derivation presentations, mostly
  re-presentations of existing material.

The failure was that prose governance and qualitative review could still accept
coherent reauthorship as thesis progress without hard artifact disposition and
quantitative dominance.

## Files Changed

Governance files:

- `AGENTS.md`
- `CLAUDE.md`
- `docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`
- `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`
- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`

Plan/review files:

- `docs/AIpostdoc/plans/research_artifact_disposition_gate_governance_plan_2026-05-21.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/round_01_claude_plan_review.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/round_01_codex_plan_response.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/round_01_plan_close.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_01_claude_review.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_01_codex_response.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_01_close.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_02_claude_review.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_02_codex_response.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_02_close.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_03_claude_review.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_03_codex_response.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_03_close.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_04_claude_review.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_04_codex_response.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_04_close.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_05_claude_review.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_05_codex_response.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_round_05_close.md`
- `docs/AIpostdoc/reviews/research_artifact_disposition_governance_2026_05_21/final_convergence_report.md`

Templates:

- `docs/AIpostdoc/templates/research_artifact_disposition_ledger_template.md`
- `docs/AIpostdoc/templates/disposition_fulfillment_audit_template.md`
- `docs/AIpostdoc/templates/human_disagreement_docket_template.md`
- `docs/AIpostdoc/templates/quantitative_substance_delta_gate_template.md`
- `docs/AIpostdoc/templates/final_dominance_verdict_template.md`

## Gates Added

### N/M Gates

Default floors:

```text
N = 200 artifacts reviewed, or all relevant artifacts if fewer than 200 exist
M = 20 artifacts integrated into thesis body
minimum visible thesis-body deltas = 20
minimum new math/proof/table units = 10
minimum new or materially strengthened propositions/negative results = 5
```

### Category Floors

```text
banking >= 5
household >= 4
real side >= 3
data/OBC/likelihood >= 3
Dynare/mod >= 2
tool design >= 2
```

Category floors fail closed unless a human PI explicitly overrides in writing.

### Artifact Disposition Rule

Future post-corpus snapshots/handoffs/candidates must produce
`research_artifact_disposition_ledger.md` and inspect artifacts one by one.

Allowed dispositions:

```text
integrate_now
reject_not_useful_this_round
defer_blocked
duplicate_or_superseded
disputed_needs_human_decision
```

Batch rejection and batch deferral are invalid.

### Fulfillment Audit Rule

Every `integrate_now` artifact must be mapped in
`disposition_fulfillment_audit.md` to an actual thesis-body delta:

- paragraph;
- displayed equation;
- proposition/lemma/negative result;
- proof or derivation step;
- table;
- claim-status change.

Appendix-only and audit-only changes do not count unless the reader-facing
thesis body also changes.

### Quantitative Dominance Rule

Future snapshots must produce `quantitative_substance_delta_gate.md` comparing
against the previous snapshot and best prior thesis candidate.

If zero new mathematical corrections plus zero new derivations plus marginal
reauthorship hold, the required label is:

```text
failed_substantive_thesis_dominance_or_only_marginal_reauthorship
```

unless a human PI explicitly overrides in writing.

### Human Disagreement Docket

If Codex and Claude disagree about disposition, fulfillment, gate status, or
dominance, future runs must produce `human_disagreement_docket.md`. Disputes
cannot silently disappear.

### Final Dominance Verdict

Every covered progress-bearing post-corpus snapshot, Phase 10a handoff, or
synthesis candidate must produce `final_dominance_verdict.md` with:

```text
quantitative_gate_verdict
corpus_integration_verdict
objective_output_contract_verdict
human_override_status
final_label
blocking_rationale
next_required_action
```

The final label set is closed; there is no open `other` bucket and no weaker
`thesis_progress_snapshot` final label.

## Claude Verdicts

Plan review:

- Round 01: `ACCEPT`

Execution review:

- Round 01: `REJECT`; Phase 10a scope too narrow, category-floor waiver too
  soft, final verdict underspecified.
- Round 02: `REJECT`; master program still weaker than subplans.
- Round 03: `REJECT`; final verdict template had schema slack.
- Round 04: `REJECT`; final verdict label set and binders under-specified
  objective-output contract verdict.
- Round 05: `ACCEPT`.

Claude final execution verdict:

```text
ACCEPT
```

Claude certified governance closure only. It did not certify thesis progress,
thesis grade, model correctness, implementation readiness, or truthful future
satisfaction of the gates.

## Remaining Risks

- Future agents can still fill the ledgers poorly; the rule is now harder to
  bypass, but execution quality still matters.
- The `relevant artifact` denominator still requires honest corpus
  identification.
- Quantitative gates can be gamed with low-quality equations or fragmented
  deltas; Claude and human review must reject atomized or junk deltas.
- A human PI override remains possible by design; it must be explicit and
  written.

## Recommended Snapshot 05 Prompt

```text
We are in /home/chakwong/python/DynareMCP.

Produce thesis_snapshot_05 under the research-artifact disposition and
quantitative thesis-substance gate. This is thesis authorship and synthesis,
not a new BGS research run. Do not run pydsge. Do not clone/install packages.
Do not run MCMC/HMC/posterior/long likelihood jobs. Do not commit/tag/push.
Use apply_patch for edits.

Read first:

AGENTS.md
CLAUDE.md
docs/AIpostdoc/design/ai_postdoc_application_design_2026_05_20/thesis_checkpoint_protocol.md
docs/AIpostdoc/templates/research_artifact_disposition_ledger_template.md
docs/AIpostdoc/templates/disposition_fulfillment_audit_template.md
docs/AIpostdoc/templates/quantitative_substance_delta_gate_template.md
docs/AIpostdoc/templates/human_disagreement_docket_template.md
docs/AIpostdoc/templates/final_dominance_verdict_template.md
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_04_2026_05_21/thesis_snapshot_04.tex
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_04_2026_05_21/snapshot_04_quantitative_dominance_audit.md

Use Snapshot 04 as the base and produce Snapshot 05 only if the hard gates can
be satisfied.

Required pre-writing step:

Create research_artifact_disposition_ledger.md by inspecting N=200 artifacts,
or all relevant artifacts if fewer than 200 exist. Assign each artifact one of:
integrate_now, reject_not_useful_this_round, defer_blocked,
duplicate_or_superseded, disputed_needs_human_decision. No batch rejection.

Integrate at least M=20 artifacts into the thesis body with category floors:
banking >= 5, household >= 4, real side >= 3, data/OBC/likelihood >= 3,
Dynare/mod >= 2, tool design >= 2.

After writing, produce:

- thesis_snapshot_05.tex
- thesis_snapshot_05.pdf
- build_log.txt
- disposition_fulfillment_audit.md
- quantitative_substance_delta_gate.md
- human_disagreement_docket.md if Codex and Claude disagree
- final_dominance_verdict.md

The quantitative gate must show:

- visible thesis-body deltas >= 20;
- new math/proof/table units >= 10;
- new or materially strengthened propositions/negative results >= 5.

If the gate fails, label the result
failed_substantive_thesis_dominance_or_only_marginal_reauthorship.

Use Claude Code exactly:

claude -p --model claude-opus-4-7 --effort max '<review prompt>'

Claude target class:
artifact_disposition_quantitative_thesis_dominance_review

Claude must inspect the actual disposition ledger, thesis TeX/PDF, fulfillment
audit, quantitative gate, and final dominance verdict. Claude qualitative
acceptance cannot override a failed quantitative gate.

Stop before commit/push.
```
