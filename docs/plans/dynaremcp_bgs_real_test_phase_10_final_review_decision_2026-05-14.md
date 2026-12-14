# BGS Real Test Phase 10 Subplan: Final Review And Decision

Date: 2026-05-14
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: all three MCPs
Status: governed planning artifact; no execution yet

Review role: `final_review_plan`.

This subplan is a `final_review_plan` under the canonical review-role law in
`docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`.
It must carry or inherit final stop-certificate, frontier-proof, diagnostic `.mod` portfolio,
artifact-class, output-label, and critic-review governance.

Governing standard:

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`
- This governance file overrides any weaker wording below. A report is not acceptable merely
  because it is more readable than a log bundle, has chapters, or builds to PDF.

Trial-2 AI-postdoc revision:

- Phase 10 is final assembly only after Phase 10a admits chapter packages.
- Final review target class must match the requested output label:
  `thesis_grade_candidate`, `partial_thesis_candidate`, `frontier_monograph_candidate`, or
  `blocked_dossier`.
- A `blocked_dossier_accepted` or `blocked_dossier_accepted_as_governance_only` result is a
  governance pass and a thesis/research failure.
- If no `chapter_package_accepted` exists, Phase 10 cannot produce a `thesis_grade_candidate`.
  After the declared Phase 10a budget is exhausted, it must still decide whether the strongest
  truthful output is `partial_thesis_candidate`, `frontier_monograph_candidate`, or
  `blocked_dossier`. It must not assemble any candidate from raw logs, ledgers, branch tables, or
  blocked dossiers without scholarly synthesis and explicit support-status labels.
- Every Phase 10 closeout must answer: `What thesis-grade substance was added?` If none, status is
  `local_completion_only` and no thesis gate may advance.
- Every Phase 10 closeout and final artifact review must also answer:
  `Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?`
- Main text must be scholarly synthesis. Stitched markdown, ledgers, branch tables, raw reviews, or
  logs promoted into the narrative without rewriting are `mechanical_assembly_rejected`.

Frontier-loop revision:

- `frontier_monograph_candidate` is an allowed intermediate artifact and critique target.
- It is not `thesis_grade_candidate`, not final prose, and not a substitute for admitted Phase 10a
  research dossiers.
- Before any renewed Phase 10 assembly attempt, run the loop:
  `frontier candidate -> chapter-depth audit -> governed Phase 10a research queue -> research
  execution -> reassemble -> reaudit`.
- The current accepted queue is the fifteen-node Phase 10a escalation queue under
  `docs/plans/reviews/bgs_frontier_monograph_loop/`.
- Once the accepted research queue is executed or a true stop certificate is written, Phase 10 must
  assemble the best current candidate synthesis when coherent substance exists. Full thesis failure
  demotes the label; it does not automatically suppress Phase 10 assembly.

MCTS-style final review update:

- Phase 10 may assemble only after the current research frontier has a valid stop certificate or
  the relevant chapter packages are admitted. A generic statement that "more work remains" is not a
  stop certificate.
- Phase 10 must verify the full node contract before synthesis: every selected node ran exactly
  three substantive rounds unless a `true_veto`, `requires_human_decision`, or `scope_invalid`
  certificate exists; no node was admitted, blocked, expanded, pruned, or requeued before round 3;
  and each node records the canonical ordinal UCB-style scorecard from
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`, including `raw_value`,
  `ucb_bonus`, `selection_score`, `node_visits`, `parent_visits`, and one-sentence justification
  for every numeric field.
- Allowed transitions are `frontier -> selected -> round_1_complete -> round_2_complete ->
  round_3_complete -> admitted_local | admitted_chapter_package | expanded | pruned |
  blocked_after_research_attempts | requeued_with_updated_score`, with early terminal transitions
  only to `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Final review must include a frontier-wide table enumerating every queued frontier node and every
  provisional child node: node id, parent id, depth, status, rounds used, disposition proof,
  citation lines, and whether a `.mod` candidate or no-mod certificate is required.
- Final review must also audit exploration governance: per-chapter tick shares, concentration
  certificates for any chapter/problem family above 40 percent, exploration picks or justified
  exploration vetoes every five ticks, and whether at least 25 percent of serious-run ticks went to
  safe underexplored nodes with plausible chapter value. A run may be useful but must be labeled
  as locally concentrated if it fails these anti-drilling checks.
- Final review must audit valid tick substance. A `100 tick` run cannot be accepted as a serious
  research run merely because the stop certificate includes a valid-tick ledger with concrete
  artifact-producing actions and research deltas. Tick rows are subordinate evidence under the
  research-operation budget law. If the run mostly summarizes prior work, the final artifact may
  still be an honest synthesis, but the run label must be demoted to `thin_synthesis_batch`,
  `atomized_packet_batch`, `substance_shortfall`, or `budget_not_honestly_spent`. Claude acceptance
  of honest non-claims cannot substitute for `research_depth_and_duration` or `postdoc_substance`
  review.
- Final review must audit research-operation substance. A serious-run tick ledger is subordinate
  evidence, not a budget certificate. Phase 10 must inspect the `research_operation_manifest`,
  operation-to-tick mapping, operation types, artifacts touched, research deltas, and
  packet-row-substitution checks before using a run as chapter evidence.
- Final review must audit thesis-trajectory checkpoints. For any serious run with 50 or more valid
  research operations, Phase 10 must inspect every required `thesis_snapshot_NN` package:
  `thesis_snapshot_NN.tex`, compiled PDF, `diff_against_previous_snapshot.md`,
  `chapter_gap_matrix.md`, `claim_registry_delta.md`, `thesis_readiness_audit.md`,
  `thesis_trajectory_review.md`, `scoring_feedback.md`, and `build_log.txt`. Missing snapshots or
  missing diff reports are `thesis_snapshot_missing` and block final synthesis unless a valid
  `no_current_thesis_base_certificate` and explicit user-requested interim synthesis apply.
- Phase 10 must inspect the objective-realization label for every checkpoint:
  `thesis_progress_snapshot`, `baseline_only_no_material_thesis_delta`,
  `checkpoint_failed_no_material_thesis_delta`, or
  `objective_delta_blocked_pending_named_research`. Only `thesis_progress_snapshot` can support a
  thesis-progress claim. The hard veto is: no material thesis-body delta means no
  thesis-progress credit.
- Phase 10 must inspect separate TeX and PDF delta evidence. Metadata-only TeX changes, compiled
  PDFs with unchanged body content, added ledgers/appendices/reviews/reset memos, and baseline
  Claude acceptance are not semantic thesis improvement.
- Phase 10 must inspect the artifact-disposition and quantitative-dominance
  package for every post-corpus thesis snapshot:
  `research_artifact_disposition_ledger.md`,
  `disposition_fulfillment_audit.md`,
  `quantitative_substance_delta_gate.md`,
  `human_disagreement_docket.md` when Codex and Claude disagree, and
  `final_dominance_verdict.md`. Missing files block any `partial_thesis_candidate`,
  `frontier_monograph_candidate`, or `thesis_grade_candidate` progress claim
  unless the user explicitly requested a baseline-only interim artifact.
- The quantitative package must verify N=200 reviewed artifacts or all relevant
  artifacts if fewer than 200 exist, M=20 thesis-body integrations, at least 20
  visible thesis-body deltas, at least 10 new math/proof/table units, and at
  least 5 new or materially strengthened propositions/negative results. It
  must also verify the category floors: banking >= 5, household >= 4, real
  side >= 3, data/OBC/likelihood >= 3, Dynare/mod >= 2, and tool design >= 2.
- Claude qualitative acceptance cannot override a failed quantitative
  dominance gate. If zero new mathematical corrections plus zero new
  derivations plus marginal reauthorship hold, Phase 10 must label it
  `failed_substantive_thesis_dominance_or_only_marginal_reauthorship` unless a
  human PI explicitly overrides the gate in writing.
- `final_dominance_verdict.md` must state quantitative gate verdict,
  corpus-integration verdict, objective-output-contract verdict, human override
  status, final label, blocking rationale, and next required action. Unmet
  category floors fail closed unless there is an explicit written human PI
  override. Missing objective-output contract satisfaction blocks
  progress-bearing certification. Missing `final_dominance_verdict.md` blocks
  progress-bearing synthesis.
- Phase 10 must reject any final synthesis that treats operation ledgers, candidate-model
  acceptance, diagnostic `.mod` acceptance, honest labels, or stop certificates as thesis progress
  without showing how the current best thesis-shaped draft improved, which thesis-blocking gap was
  closed, or what exact child work was created for the thesis.
- If the latest checkpoint is `baseline_only_no_material_thesis_delta`, Phase 10 must reject a
  broad new research recommendation unless it first proves that integration of existing artifacts
  cannot honestly improve the thesis and records
  `objective_delta_blocked_pending_named_research`.
- Phase 10 must verify that `thesis_trajectory_feedback` from each checkpoint was backpropagated
  into the next MCTS/UCB scorecards. Two consecutive weak snapshots without score/direction
  reconsideration are `thesis_trajectory_failed_twice_recompute_scoring` and require return to
  Phase 10a.
- Phase 10 must reject the UCB150 atomized pattern: many packet rows from a few compact node
  packets cannot certify serious work, chapter readiness, or thesis-useful substance unless they
  map to distinct sustained operations. The pattern `6 packets * 25 rows = 150 ticks` is
  `atomized_packet_batch` unless operation evidence proves otherwise.
- Neither elapsed wall-clock time nor complete ledger/manifest conformance can certify serious-run
  completion by itself. Honest artifact labels and honest stop labels do not establish sustained
  research depth or thesis-useful chapter evidence.
- Hard chapter gate: Phase 10 may make no thesis-useful chapter/package claim unless the cited
  chapter artifacts are backed by reviewed operation manifests and chapter-package readiness
  criteria. If `research_depth_and_duration` or `postdoc_substance` fails, serious-run completion
  is rejected even when the ledger is complete and the output label is honest.
- If operation evidence is thin, atomized, or not honestly budget-spending, Phase 10 must demote the
  run status to `atomized_packet_batch`, `substance_shortfall`, or `budget_not_honestly_spent` and
  must not accept `budget_exhausted_frontier_open`.
- Phase 10 must audit stop reasonableness before final synthesis. A stop certificate is valid only
  if it passes `controller_stop_validity_and_master_drift` for the current research frontier. Phase
  10 inherits the default `stopping_is_invalid_until_proven_valid` and must reject synthesis as
  final closeout when a safe concrete next operation exists that can add
  chapter readiness, source/derivation evidence, diagnostic `.mod` badge evidence,
  hypothesis-world pruning, or tool-design requirements.
- Phase 10 must treat `budget_not_honestly_spent` with safe frontier open, unspent declared budget,
  no catastrophic blocker, and no explicit user pause as `invalid_premature_under_spend`. In that
  state Phase 10 may assemble an interim artifact only if the user explicitly asked for interim
  synthesis; otherwise it must return to Phase 10a with `continue_current_node`, `split_node`, or
  `switch_to_higher_value_node`.
- Phase 10 final review must include the fields `safe_next_operation_available`,
  `next_safe_operation_if_not_stopping`, `stop_validity`, and `required_controller_action`.
  Allowed actions are only `continue_current_node`, `split_node`, `switch_to_higher_value_node`,
  and `valid_stop`.
- Phase 10 final review must include the field `current_best_thesis_snapshot`. If no current best
  thesis-shaped draft exists, Phase 10 must create a `no_current_thesis_base_certificate` and may
  only produce a blocked/interim artifact, not a `partial_thesis_candidate` or
  `thesis_grade_candidate`.
- Claude acceptance of honest labeling, artifact quality, `research_depth_and_duration`,
  `postdoc_substance`, `node_execution`, `chapter_package`, `mod_candidate_promotion`, or
  `final_thesis_artifact` is insufficient for final closeout unless
  `controller_stop_validity_and_master_drift` also accepts the decision to stop or synthesize.
- Final review must also include a role-scoped file-by-file governance compliance table with exactly
  these columns:

  | File | File role | Tree controller present or inherited/N/A | Mandatory 3-round node budget present or inherited/N/A | UCB/scoring present or inherited/N/A | Status transitions present or inherited/N/A | No pre-round-3 shortcut path remains or N/A | `.mod` portfolio governance present or N/A | Stop certificate/frontier proof present or N/A | Artifact-class distinction present or N/A | Verdict | Citation lines |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

  Omission of any modified governing file is automatic reject.
- Final review must also include a stop-reasonableness compliance table with exactly these columns:

  | File | File role | Stop-reasonableness guard present/inherited | `stopping_is_invalid_until_proven_valid` | `invalid_premature_under_spend` | `controller_stop_validity_and_master_drift` | `continue_current_node|split_node|switch_to_higher_value_node|valid_stop` | Master-drift delta checks | Summary-only next-move handoff rejected | Artifact-quality acceptance not stop validity | Role-scoped protection | Verdict | Citation lines |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

  Omission of any modified governing file from this table is automatic reject. A row fails if it
  treats a ranked next-action queue, honest label, or artifact-quality acceptance as a valid stop
  without `controller_stop_validity_and_master_drift`.
- Final review must also include a thesis-trajectory checkpoint compliance table with exactly these
  columns:

  | File | File role | 50-operation thesis snapshot required/inherited | Current best thesis-shaped draft required | PDF compile required | `diff_against_previous_snapshot.md` required | Objective-realization label required | TeX/PDF semantic delta inspected | Chapter gap matrix required | Claim registry delta required | `thesis_trajectory_review` required | Self-contained-monograph question required | `thesis_trajectory_feedback` to scoring required | Two-weak-snapshot reconsideration required | Artifact ledgers not thesis progress | Verdict | Citation lines |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

  Omission of any modified governing file from this table is automatic reject.
- For `execution_plan` and `final_review_plan` rows, the table must prove that no selected node was
  admitted, blocked, pruned, expanded, or requeued before round 3 unless a `true_veto`,
  `requires_human_decision`, or `scope_invalid` certificate exists. For `audit_plan`,
  `learning_note`, `review_record`, and `modification_plan` rows, nonlocal controller criteria may
  be marked `N/A-with-citation` when the row cites the canonical review-role law and does not make
  unsupported execution claims.
- Safe admissible child nodes force `expanded` or `requeued_with_updated_score`, not terminal
  blocking. If Phase 10 finds a safe child node that was terminally blocked, it must return to
  Phase 10a rather than write around the gap.
- Final synthesis must verify `.mod` portfolio governance present for every implementation-relevant
  node: cite `.mod` disposition artifacts, diagnostic candidate paths, no-mod certificates, candidate
  rankings, completeness, soundness, diagnostic performance, uncertainty, overclaim risk, blocked
  tests, and next tests. A diagnostic `.mod` candidate remains a hypothesis artifact unless separate
  implementation gates pass.
- Artifact labels remain distinct: documented candidate model, diagnostic `.mod` candidate,
  implementation-ready `.mod` candidate, `partial_thesis_candidate`, and `thesis_grade_candidate`
  are separate claims with separate gates.
- Phase 10 may include a candidate-model portfolio section when Phase 10a produced
  `documented_candidate_model` records. Each included model must cite its commitment record,
  scope, equation inventory, assumptions/timing/normalizations/conventions, source witness map,
  contradiction audit, rival-world comparison, `.mod`/no-mod disposition, next-test ladder,
  falsification rule, and Claude/Codex review target. Phase 10 must not convert a documented
  candidate model into a corrected model, implementation-ready `.mod`, or thesis-grade claim.

Post-overnight chapter-completion final-assembly law:

- Phase 10 must audit chapter readiness, not only node disposition. A `node_execution_ACCEPT`
  review, accepted blocked dossier, or useful diagnostic branch cannot certify a chapter package.
- Final artifact inputs must be one of:
  - `chapter_package_accepted`;
  - `precisely_blocked_chapter_package` with exact missing elements and a stop certificate;
  - `blocked_docket_only` appendix/input material.
- A final artifact review must declare one target class:
  `final_thesis_artifact`, `chapter_package`, `mod_candidate_promotion`, `node_execution`, or
  `plan_governance`. Acceptance under one target class cannot promote another target class.
- Phase 10 must reject any synthesis path that writes around a missing chapter package by
  stitching logs, node dossiers, branch ledgers, or accepted governance reviews into main text.
- For every chapter, Phase 10 must cite:
  - target chapter;
  - chapter package status;
  - chapter readiness before/after the last Phase 10a run;
  - selected nodes that advanced the chapter;
  - remaining chapter-package requirements;
  - child nodes created or blocked;
  - critic target class and verdict.
- If chapter packages are incomplete but coherent partial scholarship exists, Phase 10 must label
  the artifact `partial_thesis_candidate`, `frontier_monograph_candidate`, or `blocked_dossier`
  and must state why `thesis_grade_candidate` is not justified.
- `ACCEPT with limitations` is acceptance only for the declared target class and declared label. It
  must trigger continued research, label demotion, or a stop certificate when thesis gates remain
  open.

Five-class artifact-governance matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One explicit hypothesis world is coherent, bounded, ranked, testable, falsifiable, and worth documenting in the candidate-model portfolio. | Corrected model, diagnostic `.mod` existence, implementation readiness, thesis-grade report, production likelihood, TFP readiness, or final paper-error claim. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One explicit hypothesis world has a syntactic/testable Dynare representation under stated assumptions and available diagnostics. | Corrected model, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | The branch passes separate implementation gates for closure, timing, assumptions, normalizations, diagnostics, and hidden-assumption audit. | Thesis-grade exposition, paper correctness, production likelihood, data readiness, or TFP readiness. | `implementation_ready_candidate` |
| partial thesis candidate | Coherent scholarly synthesis exists with proved/cited/diagnostic claims, explicit conjectures, competing worlds, blocked claims, and next tests. | Full thesis completion, corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | All chapter package gates and final critic gates pass. | Production runtime, data, likelihood, or TFP claims unless separately proven. | `thesis_grade_candidate` |

Output-class ladder:

- `thesis_grade_candidate`: all thesis gates pass and the critic accepts the label.
- `partial_thesis_candidate`: enough coherent research exists for a self-contained partial
  scholarly monograph, but some chapters, derivations, data semantics, implementation paths, or
  human decisions remain blocked.
- `frontier_monograph_candidate`: the artifact mainly states the current research frontier,
  candidate worlds, branch evidence, and next research queue.
- `blocked_dossier`: the record is auditable but too thin or incoherent for reader-facing
  scholarly synthesis.

The Phase 10 decision is therefore two-dimensional:

1. What label is justified?
2. What synthesis should be written under that label?

Do not collapse those questions into "thesis-grade failed, therefore no candidate."

## Goal

End the pilot with explicit forensic reconstruction, research, and product decisions, plus a
human-readable LaTeX academic reconstruction that explains the model and the disputed mathematics
for principal-investigator review. The final report must be a scholarly exposition, not a bundle of
logs rendered into PDF. It may be long, and long is good when it preserves evidence, derivations,
alternative hypotheses, and auditability.

The existing Phase 10 generated PDF is a failed draft against the thesis standard unless and until
it passes the governance gates. Phase 10 completion is absolute-standard acceptance, not relative
improvement.

Phase 10 is not only a `.mod` portfolio update and not only a formatting pass. It is the final
execution of the thesis-grade monograph program: model atlas, notation dictionary, claim registry,
proof obligations, source/citation audit, alternative-world tree, Dynare candidate portfolio,
data/TFP/likelihood readiness, human-decision docket, and MCP/tool-design lessons.

Phase 10 is not the primary research phase. The missing research/write/audit work belongs to
Phase 10a:

- `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`

Phase 10 may only assemble the final monograph from admitted Phase 10a research dossiers and
precisely blocked dossier summaries. If a substantive chapter lacks a dossier, Phase 10 must send
the work back to Phase 10a rather than summarizing logs.

Blocked dossier summaries do not satisfy admission for a substantive chapter. They may only appear
as constrained blocked sections, blocked-work dockets, or appendices, with exact missing
chapter-package elements.

## Governance

Allowed:

- synthesize phase outputs,
- classify final model status,
- recommend next research and MCP-development work.

Requires human approval:

- publishing or sharing the annotated note,
- committing pilot artifacts,
- declaring a paper correction as definitive,
- starting a new implementation phase.

Forbidden:

- presenting unreviewed corrections as final,
- claiming implementability beyond the evidence,
- treating MCP improvement suggestions as already implemented.
- reverting to paper/code-as-ground-truth framing.
- treating `review_debt` as chapter acceptance,
- treating LaTeX build success as scholarly adequacy,
- calling a report final without independent adversarial critic review.
- treating the critic as advisory when it has vetoed a chapter or global gate.
- presenting thin, label-driven, or two-page substantive chapters as completed thesis chapters.
- stopping after a failed audit instead of converting failures into research/proof/evidence work
  packages and rerunning the audit loop.
- declaring the master program, Phase 9/10 handoff, or completion standard ready before Claude Code
  accepts them in the bounded meta-review loop.

## Inputs

- All phase outputs.
- Phase 10a research dossiers.
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`.
- Issue ledger.
- Annotated model note.
- Dynare status.
- TFP port contract.
- MCP improvement backlog.

## Execution Instructions

1. Review phase outputs, issue ledger, branch ledgers, problem cards, derivation reports, data
   contracts, tool-design notes, and existing report drafts.
2. Review Phase 10a research dossiers and
   `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`.
2a. If the available report-like artifact is only a `frontier_monograph_candidate`, run the
   frontier-loop audit/queue process before claiming `thesis_grade_candidate`. After the declared
   research queue is exhausted, assemble the strongest justified candidate label rather than
   stopping solely because thesis-grade gates still fail.
3. Stop `thesis_grade_candidate` assembly if any substantive chapter lacks an admitted or precisely
   blocked research dossier. Convert that gap into Phase 10a research/write/audit work while budget
   remains. After budget exhaustion, assemble a `partial_thesis_candidate`,
   `frontier_monograph_candidate`, or `blocked_dossier` if that label is honest and useful.
4. For each blocked dossier, verify that the acceptance matrix names target chapter(s), allowed
   integration mode `blocked_docket_only`, and exact unmet chapter-package requirements. Do not use
   a blocked dossier as `full_chapter_input`.
5. Execute the monograph dossier readiness audit from
   `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`.
6. Create or update:
   - `04_model_note/monograph_work/claim_registry.json`;
   - `04_model_note/monograph_work/proof_obligation_ledger.json`;
   - `04_model_note/monograph_work/source_to_chapter_map.md`;
   - `04_model_note/monograph_work/mod_candidate_to_chapter_map.md`;
   - `04_model_note/monograph_work/model_atlas_status.md`;
   - `04_model_note/monograph_work/chapter_outline.md`;
   - `04_model_note/monograph_work/chapter_acceptance_matrix.md`.
7. Do not draft or integrate final prose until every safe compatible missing-substance item is
   executed through Phase 10a or explicitly blocked.
8. Before drafting any chapter, execute chapter admission control from the monograph plan. Each
   substantive chapter needs a work package with model exposition, notation, equation/status
   coverage, claim map, proof obligations, citation packets, alternative worlds, implementation
   implications, objective class, objective rationale, critic admission review, and a backing
   Phase 10a research dossier.
9. Do not admit thin substantive chapters. If a chapter is only a few pages, the critic must veto
   unless it is front matter, an index, or an explicitly blocked-work docket.
10. Write the chosen candidate artifact by assembling admitted dossiers, proved/cited local
    subclaims, diagnostic results, precisely blocked dossier summaries, and a next research queue.
    Use the label in the file title and metadata:
    - `thesis_grade_candidate`;
    - `partial_thesis_candidate`;
    - `frontier_monograph_candidate`;
    - `blocked_dossier`.
    A partial candidate must be written as scholarly synthesis, not as a log bundle.
11. Build `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX tooling is
   available.
11. The LaTeX report must be written for a human academic reader who is not familiar with the whole
   pilot history. It must not rely on raw labels such as "C.75 sign issue" without explaining the
   underlying economics and mathematics.
12. The report must not optimize for brevity. It should include every derivation, proof, witness
   comparison, alternative world, and blocked-test explanation needed for later detective work.
   Use a concise executive summary at the front, but allow the main text and appendices to become
   thesis-length if the evidence requires it.
13. The report must use a multi-chapter academic monograph structure rather than a flat operations
   report. Chapters should separate model background, notation, candidate reconstruction,
   proposition/proof analyses, alternative worlds, implementation status, and tool lessons.
14. Every substantive claim in the main text must be labeled or written so its support status is
   clear:
   - `proved`: derived in the report from stated assumptions;
   - `cited`: supported by cited paper/code/data/documentation/literature witness;
   - `diagnostic`: supported only as a bounded diagnostic artifact;
   - `conjecture`: plausible but not yet proved or cited strongly enough;
   - `review_debt`: needs human review before correction/implementation;
   - `blocked`: cannot advance under current evidence or permissions.
15. The main report body must include:
   - executive academic summary and salvage decision;
   - self-contained summary of the original paper's model and economic mechanism;
   - notation, timing, normalization, and measurement guide;
   - corrected annotated candidate specification, or an explicit statement that only a partial
     candidate frontier exists;
   - proposition-proof sections for each substantive doubtful block;
   - alternative-world sections when several mathematical interpretations remain possible;
   - rejected-world arguments with the exact algebra, timing, dimensional, or closure test that
     rejects each world;
   - Dynare `.mod` candidate portfolio: include every generated candidate file, every branch report
     without a `.mod` file, branch-world meaning, pros, cons, assumptions, diagnostics, blocked
     tests, next-phase tests, and further work required. Do not write "no workable Dynare path"
     without first documenting the candidate portfolio and explaining why each candidate remains
     diagnostic or blocked;
   - TFP and likelihood/filter readiness status;
   - precise human-intervention checklist;
   - MCP/tool-design lessons.
16. Each proposition-proof section must use this structure:
   - reader-facing title, not just an equation label;
   - economic object being studied;
   - original paper expression and source location;
   - code/YAML/literature/data witnesses where relevant;
   - assumptions and symbol mappings;
   - proposition statement;
   - proof or derivation with enough algebra to audit the claim;
   - alternative possible worlds, if any;
   - conclusion: accepted, corrected candidate, branch-dependent, review debt, or rejected mapping.
17. Machine-oriented materials must be appendices or cited source artifacts, not the narrative spine:
   - source/evidence provenance table;
   - external evidence ledger with citations;
   - paper/YAML/code/literature witness ledger;
   - equation and notation ledger;
   - all problem cards;
   - all derivation task cards;
   - all explicit assumption nodes;
   - all candidate worlds and branch cards;
   - full Dynare `.mod` candidate portfolio with one row per generated candidate;
   - next-phase test matrix for ranking, pruning, or promoting `.mod` candidates;
   - all tests and experiments attempted, including blocked tests;
   - review-debt ledger and next hypotheses.
17a. Mechanical-assembly rejection test:
   - every main-text chapter must contain synthesized scholarly prose, definitions, argument flow,
     claim support, and interpretation;
   - every table or ledger in the main text must be introduced by an argument and followed by an
     interpretation;
   - appendix material may not be promoted into main text without scholarly rewriting;
   - any stitched-fragment chapter is `mechanical_assembly_rejected` and cannot be counted as a
     chapter package.
18. Execute the independent critic loop with hard veto power:
   - create `04_model_note/monograph_work/review_rounds/round_01/` through at least `round_10/`;
   - in each round record critic review, author response, work performed, gate outcomes, and
     remaining blockers;
   - in each round classify every work item as
     `objective_class: tool_design | research_salvage | local_bgs_repair` and include
     `objective_rationale`;
   - treat `veto: yes` as binding, not advisory;
   - revise, add evidence, add derivations, demote claims, or block chapters until the critic
     withdraws the veto or a true stop condition fires;
   - do not call the artifact `thesis_grade_candidate` before at least ten substantive rounds have
     completed and all gates pass.
   - count a round as substantive only if it closes a failed gate, adds proof/evidence/diagnostic
     evidence, converts ambiguity into a work package or blocked decision, rejects a world by test,
     or changes implementation/data/TFP readiness with evidence.
19. Forbid `local_bgs_repair`-only work packages unless separately approved by the user. When
    multiple safe missing-substance tasks exist, prioritize tasks that advance both thesis gates and
    tool-design/research-salvage learning.
20. Write `07_process_logs/final_pilot_report.md`.
21. Write final decisions:
   - model reconstruction status,
   - surviving/rejected worlds,
   - paper-error/code-bug candidates,
   - Dynare implementability status,
   - TFP port readiness status,
   - unresolved economic decisions,
   - top MCP gaps.
22. Create final artifact index.
23. Recommend next action:
   - continue model implementation,
   - add missing MCP capabilities,
   - request human economic choices only for items that cannot be further tested as review debt,
   - stop due to insufficient evidence.
24. Before requesting human choices, audit whether the remaining choices are truly mutually
   exclusive. If they are compatible safe next actions, write them as a ranked follow-on action
   queue rather than as a user decision.
24a. A ranked follow-on action queue is an execution obligation, not a sufficient final handoff,
    whenever any listed action is safe, in scope, and can add chapter readiness, evidence/derivation,
    `.mod` badge evidence, hypothesis pruning, or tool-design requirements. In that condition final
    closeout is invalid unless `controller_stop_validity_and_master_drift` returns `valid_stop`;
    otherwise return to Phase 10a with `continue_current_node`, `split_node`, or
    `switch_to_higher_value_node`.
25. Before any final acceptance claim, run the thesis-standard governance review and write
    `04_model_note/monograph_work/thesis_gate_review.md`:
   - model atlas gate,
   - equation completeness gate,
   - proof/citation gate,
   - alternative-world gate,
   - implementation gate,
   - human-intervention precision gate,
   - adversarial-review gate,
   - review-debt gate,
   - research-dossier admission gate,
   - chapter-admission/thin-chapter gate,
   - ten-round author/critic loop gate,
   - objective-alignment gate.
26. If any gate fails, label the report `draft_with_review_debt` or `blocked_thesis_dossier`.
    Do not call it final. Convert missing substance into a ranked Phase 10a research dossier or
    proof/evidence work-package list and rerun the author/critic loop unless a true stop condition
    fires.
26a. If the declared Phase 10a budget is exhausted and enough coherent substance exists for a
     reader-facing partial document, produce `partial_thesis_candidate` instead of stopping at
     `blocked_thesis_dossier`. The partial candidate must include:
   - self-contained original-model background for the covered blocks;
   - notation and timing tables for used symbols;
   - proposition/proof packets for admitted mathematical subclaims;
   - citations or source witnesses for every cited claim;
   - competing worlds and rejected worlds;
   - candidate Dynare portfolio and blocked/promotable tests;
   - exact missing research queue and human-decision docket;
   - explicit statement that it is not a final corrected model and not implementation-ready unless
     those separate gates pass.
27. Run an independent Claude Code or equivalent critic as a dissertation examiner with veto power.
    If no independent critic is available, record the report as `unreviewed_draft`; it cannot pass
    Phase 10 as thesis grade.
27a. The critic prompt must declare target class `thesis_grade_candidate` for final report review.
     If the prompt asks only for `blocked_dossier` adequacy, the review is `critic_scope_invalid`
     and cannot support Phase 10 acceptance.
28. After the Phase 10 content/gate work, run a separate Claude Code meta-review of the governing
    plan set and completion standard with target class `role_scoped_plan_governance`:
   - master program;
   - Phase 9 subplan;
   - Phase 10 subplan;
   - thesis-standard governance;
   - thesis-grade monograph plan;
   - consistency audit;
   - current completion standard.
29. Claude Code must review as a skeptical program-design/dissertation examiner and decide
    `accepted`, `revise`, or `blocked`. It must check whether the plan prevents local optimization,
    enforces hard vetoes, requires at least ten substantive author/critic rounds, blocks thin
    chapters, keeps the tool-design objective central, and gives Phase 9/10 executable completion
    criteria. Claude's hard veto is role-scoped under
    `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md#canonical-review-role-law`:
    missing controller or final-review governance is a veto for `execution_plan` and
    `final_review_plan` files, but a learning note, review record, audit plan, or modification plan
    may satisfy review by citing/adopting the canonical governance when it does not execute the
    controller locally.
30. Save each Claude meta-review under
    `04_model_note/monograph_work/claude_plan_meta_review/iteration_NN/claude_review.md`.
31. Codex must audit each Claude review, patch valid or ambiguous concerns in the plan files, and
    save `codex_response.md` and `plan_patch_summary.md` in the same iteration directory.
32. A vetoed Claude iteration counts only if Codex produces a concrete plan-file patch or a cited
    demonstration that the requirement already exists. Rebuttal-only responses do not count.
33. If two consecutive Claude vetoes are meta-recursive and do not improve execution safety,
    research substance, or overclaim risk, stop as `blocked_due_to_review_law_degeneracy`, record
    the degeneration, and narrow the review target rather than adding more self-governance.
34. Loop until Claude Code explicitly accepts or until iteration 10. If Claude has not accepted by
    iteration 10, mark Phase 10 `blocked_pending_claude_plan_acceptance` and do not claim the
    plan set, completion standard, or final report is accepted.
35. If Claude does not accept by iteration 10, write
    `04_model_note/monograph_work/claude_plan_meta_review/final_unresolved_meta_review_matrix.md`
    with every remaining Claude concern, attempted patch, cited evidence, current status, and exact
    reason acceptance failed.

## Checks

- Final claims cite artifacts.
- Research conclusions and product conclusions are separate.
- A claim registry, proof-obligation ledger, source-to-chapter map, model-atlas status file, and
  chapter acceptance matrix exist before any thesis-status claim.
- Phase 10a research dossiers and `research_dossier_acceptance_matrix.md` exist before any
  final-report status claim.
- Blocked dossiers are integrated only as `blocked_docket_only`, never as substantive accepted
  chapters.
- Every unresolved blocker has an owner or decision path.
- All assumption nodes and external evidence are included or explicitly excluded with a reason.
- The main report can be read as an academic note without opening JSON logs.
- The report teaches the original model before discussing anomalies.
- Every shorthand issue label is translated into reader-facing economic and mathematical language.
- Every substantive correction or doubt has a proposition/proof or explicit statement that such a
  proof is not yet available.
- Every substantive chapter is backed by an admitted or precisely blocked Phase 10a research
  dossier.
- Every blocked dossier lists target chapter(s), integration mode, and exact missing
  chapter-package elements.
- The report does not omit derivations, alternative worlds, or evidence merely to remain short.
- Every nontrivial claim is proved, cited, diagnostic-only, conjectural, review debt, or blocked.
- Every generated `.mod` candidate is documented with pros, cons, diagnostics, limitations, and
  next tests.
- Branch reports without `.mod` files are documented with the reason no `.mod` was generated.
- The report does not collapse "not implementation-ready" into "no `.mod` exists."
- Data/measurement and TFP/likelihood readiness are explained as separate chapters or sections, not
  as side comments in the Dynare section.
- Tool-design lessons are linked to observed pilot artifacts, not generic frustration.
- No chapter with material review debt is marked accepted.
- Independent critic review exists, has hard veto power, and all vetoes are resolved; otherwise the
  report is explicitly marked `unreviewed_draft`.
- At least ten substantive author/critic rounds are logged before any thesis-grade claim.
- Thin substantive chapters are vetoed or converted into work packages/blocked dockets.
- Every Phase 10 work package and review-round response has objective class/rationale; no
  `local_bgs_repair`-only task is approved without separate user approval.
- Claude Code plan meta-review accepts the master program, Phase 9, Phase 10, and completion
  standard, or Phase 10 is labelled `blocked_pending_claude_plan_acceptance`.
- The acceptance decision cites the thesis-standard rubric rather than relative improvement.

## Outputs

- `07_process_logs/final_pilot_report.md`
- `04_model_note/final_bgs_forensic_reconstruction_report.tex`
- `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX builds
- `04_model_note/final_bgs_annotated_model_note.tex`
- `04_model_note/monograph_work/claim_registry.json`
- `04_model_note/monograph_work/proof_obligation_ledger.json`
- `04_model_note/monograph_work/source_to_chapter_map.md`
- `04_model_note/monograph_work/mod_candidate_to_chapter_map.md`
- `04_model_note/monograph_work/model_atlas_status.md`
- `04_model_note/monograph_work/chapter_outline.md`
- `04_model_note/monograph_work/chapter_acceptance_matrix.md`
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`
- `04_model_note/monograph_work/thesis_gate_review.md`
- `04_model_note/monograph_work/review_rounds/round_01/` through at least `round_10/`
- `04_model_note/monograph_work/chapter_work_packages/`
- `04_model_note/monograph_work/claude_plan_meta_review/`
- `04_model_note/monograph_work/objective_class_ledger.md`
- `05_dynare_model/final_or_blocked_dynare_status.md`
- `06_tfp_contract/final_tfp_port_decision.md`
- `07_process_logs/final_artifact_index.md`

## Success Criteria

- Final decision is explicit.
- Next steps are ranked.
- Research claims remain conservative.
- The LaTeX report is detailed enough to reconstruct the model, the mathematical doubts, the
  candidate corrections, and the implementation blockers without the chat transcript or raw logs.
- A reader with macro-finance training but no pilot history can understand the original mechanism,
  the disputed equations, and the proposed next academic decisions.
- Long-form completeness is preferred over compactness whenever the extra material improves
  forensic review or later implementation.
- The report contains a complete model atlas or explicitly fails as `blocked_thesis_dossier`.
- The report contains an equation-by-equation status table for all implementation-relevant model
  equations or explicitly fails as `blocked_thesis_dossier`.
- All material review debt is converted into precise proof/evidence/human-decision work packages.
- Every missing research substrate is routed to Phase 10a rather than being patched by prose.
- The critic has no unresolved veto and the author response log shows at least ten substantive
  revision-audit rounds before acceptance.
- No thin substantive chapter is counted as accepted.
- Objective-alignment gate passes: Phase 10 did not drift into unapproved local BGS repair.
- Claude Code has explicitly accepted the governing plan set and completion standard after Codex
  audits and patches, or the phase is blocked with `blocked_pending_claude_plan_acceptance`.

## Research Corpus Integration Gate

Phase 10 final review must inspect whether the assembled thesis candidate integrates the research
corpus into reader-facing chapters. The review target is not satisfied by a material TeX diff,
PDF build success, preserved v1 content, or governance/framing additions.

Phase 10 must also reject any candidate that fails to preserve or explicitly supersede the best
prior thesis substance. Chapter integration is not allowed to work by replacing substantive prior
model material with thinner prose, even when new corpus findings are added elsewhere. The final
review must name the prior-best thesis artifact, compare affected chapters against it, and state
which prior substance is preserved, which substance is explicitly superseded, and why any
supersession is stronger for a macro-finance reader.

The final artifact must include a `research_corpus_integration_matrix.md` or equivalent chapter
tables with:

```text
prior_best_artifact_path
source_artifact_path
finding_integrated
chapter_location
claim_status_change
reader_facing_value
remaining_blocker
best_prior_substance_preserved_or_superseded
supersession_rationale
```

If a relevant corpus exists but banking, household, real-side, data/OBC, Dynare, or tool-design
findings remain outside the thesis chapters, Phase 10 must label the result
`synthesis_failure_research_corpus_not_integrated` and explain which governance rule failed.
If corpus integration exists but prior-best chapter substance was dropped, thinned, or hidden
without a chapter-specific preservation/supersession rationale, Phase 10 must reject the artifact as
`synthesis_failure_research_corpus_not_integrated` or a stricter thesis-regression failure label.

## Veto Conditions

- Stop if final evidence is contradictory.
- Do not stop merely because human review is needed later; write the evidence and assumptions for
  review. Stop only if a core conclusion would require an unsupported definitive claim.
- Stop if final report would expose restricted or large artifacts.
- Stop final assembly if a substantive chapter lacks an admitted or precisely blocked Phase 10a
  research dossier.
- Stop finalization only if the critic vetoes after at least ten substantive rounds and no allowed
  proof/evidence/revision action remains. Before ten rounds, a veto is a work order, not a stopping
  reason.
- Stop finalization if the Claude Code meta-review loop reaches ten iterations without acceptance.
- Stop local BGS repair work unless the user separately approves BGS repair as an objective.

## Completion

After Phase 10, decide separately whether to create repo-local summaries, sanitized fixtures, or MCP
implementation plans.
