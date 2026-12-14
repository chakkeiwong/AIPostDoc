# Research Artifact Disposition Gate Governance Plan

Date: 2026-05-21

## Objective-Output Contract

```text
output_kind: governance_body_delta
concrete_output: patched AI-PostDoc and BGS governance files that require
  artifact-by-artifact disposition, quantitative thesis-substance gates, and
  Claude-reviewed fulfillment before future thesis snapshots can claim progress.
intended_user_or_reader: future Codex/Claude agents and the human PI supervising
  AI-PostDoc thesis synthesis.
prior_state_to_improve_or_supersede:
  - AGENTS.md
  - CLAUDE.md
  - thesis_checkpoint_protocol.md
  - BGS master/subplans
  - Snapshot 04 qualitative-acceptance governance
required_delta: hard measurable governance that prevents prose synthesis,
  Claude qualitative acceptance, or artifact coverage tables from substituting
  for artifact-by-artifact disposition and visible thesis-body deltas.
fake_progress_modes:
  - writing another policy memo without patching durable governance files
  - adding disposition language without N/M quantitative floors
  - allowing batch artifact rejection or defer decisions
  - allowing integrate_now rows without exact thesis-body deltas
  - allowing Claude qualitative acceptance to override failed quantitative
    dominance
  - allowing disputed Codex/Claude judgments to disappear without a human docket
validation_review_target: research_artifact_disposition_governance_plan_review
```

## Failure Diagnosis

Snapshot 04 exposed a governance failure that earlier repairs did not catch.
The manuscript passed a Claude review under
`substantial_thesis_chapter_improvement_review`, but the later quantitative
dominance audit showed:

- Snapshot 04 had 37 pages versus Snapshot 03's 38 pages.
- Snapshot 04 had 1335 TeX lines versus Snapshot 03's 1337 lines.
- Snapshot 04 had zero genuinely new mathematical corrections relative to
  Snapshot 03.
- Snapshot 04 had only 2--3 newly explicit derivation/proposition
  presentations, mostly re-presenting existing C.75/C.77/C.56 material.

The failure is not that Snapshot 04 was useless. The failure is that the
governance still allowed a cleaner qualitative reauthorship to be accepted as
substantial thesis progress without a hard artifact-disposition and
quantitative-dominance gate.

## Why Prose Governance And Qualitative Review Were Insufficient

Prose governance expresses intent but is too easy for the agent to satisfy
symbolically. The agent can:

- create required files;
- compile a PDF;
- add reader-facing notes;
- write integration tables;
- get Claude to accept a coherent narrative;
- still fail to add enough equations, derivations, corrected mathematical
  claims, or chapter substance.

Claude qualitative review is necessary but not sufficient because it can
overvalue coherence, honest labeling, and framing. Future review must inspect
quantitative substance and artifact-by-artifact disposition before accepting a
thesis snapshot.

## New Governance Rule 1: Research Artifact Disposition Gate

For any thesis or monograph snapshot after a large research corpus exists, the
agent must produce `research_artifact_disposition_ledger.md` before claiming
synthesis.

Default quantitative scope:

```text
N = 200 artifacts reviewed, or all relevant artifacts if fewer than 200 exist.
M = 20 artifacts integrated into thesis body.
```

Allowed dispositions:

- `integrate_now`
- `reject_not_useful_this_round`
- `defer_blocked`
- `duplicate_or_superseded`
- `disputed_needs_human_decision`

Each row must include:

- artifact path;
- artifact type;
- chapter category;
- main finding;
- proposed disposition;
- reason;
- expected reader-facing value if integrated;
- exact thesis chapter/section target;
- expected thesis-body delta;
- Codex confidence;
- Claude verdict;
- final disposition.

Batch rejection is forbidden. Rejection and defer decisions require individual
reasons.

## New Governance Rule 2: Category Floors

For the default M=20 integrations, the integrated artifacts must include:

- banking: at least 5;
- household: at least 4;
- real side: at least 3;
- data/OBC/likelihood: at least 3;
- Dynare/mod: at least 2;
- tool design: at least 2.

If the available relevant corpus cannot satisfy a floor, the disposition ledger
must provide an explicit denominator and a no-floor-possible certificate for
that category. Claude must approve the certificate.

## New Governance Rule 3: Disposition Fulfillment Audit

After thesis writing, the agent must produce
`disposition_fulfillment_audit.md`.

For every artifact marked `integrate_now`, the fulfillment audit must record:

- final artifact path;
- final thesis TeX path;
- exact TeX chapter/section location;
- body delta type: paragraph, equation, proposition, table, claim-status
  change, or proof/derivation step;
- whether the delta appears in the compiled PDF;
- claim-status change;
- reader-facing value;
- whether Claude accepted fulfillment.

An `integrate_now` row without an actual thesis-body delta is invalid and must
be relabeled or patched.

## New Governance Rule 4: Quantitative Substance Delta Gate

Every future thesis snapshot must produce
`quantitative_substance_delta_gate.md`.

Required metrics:

- PDF page delta against previous snapshot and best prior thesis candidate;
- TeX line delta;
- chapter/section delta;
- displayed equation delta;
- formal proposition/lemma/negative-result delta;
- proof/derivation marker delta;
- table delta;
- new mathematical correction count;
- new derivation/proof count;
- new or materially strengthened proposition/negative-result count;
- artifact integrations completed;
- category-floor status.

Default pass floors:

```text
reviewed artifacts >= 200, or all relevant artifacts if fewer than 200
integrated artifacts >= 20
visible thesis-body deltas >= 20
new math/proof/table units >= 10
new or materially strengthened propositions/negative results >= 5
```

If a snapshot has zero new mathematical corrections, zero new derivations, and
only marginal page/equation/proposition deltas, it must be labeled:

```text
failed_substantive_thesis_dominance_or_only_marginal_reauthorship
```

Claude qualitative acceptance cannot override this failed quantitative gate. A
human PI may override it only through an explicit written decision.

## New Governance Rule 5: Human Disagreement Docket

If Codex and Claude disagree about disposition, fulfillment, quantitative gate
status, or final dominance, the agent must produce
`human_disagreement_docket.md`.

Each docket row must include:

- artifact path or thesis claim;
- Codex position;
- Claude position;
- disputed issue;
- evidence for each side;
- consequence for thesis quality;
- recommended human decision;
- default fail-closed action if the human does not decide.

Disputed items cannot silently disappear from the synthesis record.

## Claude Reviewer Target Classes

Plan review:

```text
research_artifact_disposition_governance_plan_review
```

Execution review:

```text
research_artifact_disposition_governance_execution_review
```

Future thesis snapshot review:

```text
artifact_disposition_quantitative_thesis_dominance_review
```

Claude must reject if qualitative coherence is used to pass a failed
quantitative gate.

## Files To Patch

Required patches:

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

Templates to create:

- `docs/AIpostdoc/templates/research_artifact_disposition_ledger_template.md`
- `docs/AIpostdoc/templates/disposition_fulfillment_audit_template.md`
- `docs/AIpostdoc/templates/human_disagreement_docket_template.md`
- `docs/AIpostdoc/templates/quantitative_substance_delta_gate_template.md`

## Adversarial Test Cases

| Case | Should governance reject? | Reason |
| --- | --- | --- |
| The agent reviews only 30 artifacts when 200 relevant artifacts exist. | Yes | Fails N=200 review floor. |
| The agent integrates 20 artifacts but 12 are only appendix rows. | Yes | `integrate_now` requires thesis-body deltas. |
| The agent batch-rejects 150 artifacts as low value. | Yes | Rejection requires individual reasons. |
| Claude accepts narrative quality but quantitative gate has zero new derivations. | Yes | Qualitative acceptance cannot override failed quantitative dominance. |
| Banking floor has only three relevant artifacts in corpus and Codex documents denominator. | Maybe | Requires no-floor-possible certificate and Claude approval. |
| Codex marks an artifact duplicate, Claude says it is high-value. | Human docket required | Disagreement cannot disappear. |
| Snapshot has 25 integrations but fewer than 10 new math/proof/table units. | Reject or human override | Fails quantitative floor. |
| Snapshot has many equations but no reader-facing chapter location for integrated artifacts. | Reject | Quantity alone cannot replace fulfillment audit. |

## Execution Plan

1. Run Claude plan review on this plan.
2. If accepted, patch the required governance files and create templates.
3. Run Claude execution review on actual modified files.
4. Patch valid concerns until ACCEPT or max five rounds.
5. Write final convergence report with files changed, gates added, and
   recommended Snapshot 05 prompt.
