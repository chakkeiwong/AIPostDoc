# BGS Thesis-Standard Governance Laws

Date: 2026-05-16
Project root: `/home/chakwong/python/DynareMCP`
Pilot root: `/tmp/dynaremcp_bgs_real_test`
Status: governing plan update for all future BGS monograph/report execution

## Canonical Review-Role Law

This section is the canonical review-role law for BGS AI-postdoc plan governance. Other BGS
governing files may cite this section instead of reproducing the whole review constitution.

File roles:

- `execution_plan`: a file that directly governs research or implementation execution.
- `final_review_plan`: a file that governs final synthesis, final labels, final stop certificates,
  or final critic review.
- `audit_plan`: a file that audits whether other governing files satisfy the canonical standards.
- `learning_note`: a file that records reusable lessons, failure modes, remedies, or design
  requirements.
- `review_record`: a file that preserves critic verdicts, evidence, Codex responses, round closes,
  or convergence history.
- `modification_plan`: a file that specifies intended governance changes, acceptance criteria, and
  implementation scope.
- `research_artifact`: a file that records case-study evidence, derivations, diagnostics,
  hypothesis worlds, `.mod` candidates, or experiment results.
- `output_artifact`: a file that presents a report, monograph, thesis candidate, blocked dossier,
  or human-facing synthesis.

Role-scoped review requirements:

- `execution_plan` and `final_review_plan` files must carry or explicitly inherit full controller,
  transition, stop-certificate, `.mod` portfolio, and artifact-class governance.
- `audit_plan` files must audit the canonical governance and cite this canonical standard. They do
  not need to become full research-tree controller artifacts.
- `learning_note` files must record lessons and cite or adopt canonical governance. They must not
  be forced to reproduce the full execution law unless they are explicitly promoted to
  `execution_plan`.
- `review_record` files preserve verdicts, evidence, responses, and round-close state. They are not
  execution plans and must not be rejected merely for lacking controller transition tables.
- `modification_plan` files specify intended changes and acceptance criteria. They should not be
  recursively reviewed as research nodes unless explicitly used as execution plans.
- `research_artifact` files are reviewed against their declared research/evidence purpose, not
  against plan-governance completeness.
- `output_artifact` files are reviewed against their declared output label, claim support, and
  artifact-class gates.

Exact-string matching is allowed only for machine-readable schemas, table headers, required status
labels, or command forms intended for mechanical consumption. Prose governance may pass by semantic
equivalence when it preserves execution safety, research quality, and overclaim control.

Anti-degenerate-review rule:

- Claude or any independent critic has hard veto power only within the declared file role and
  target class.
- If two consecutive vetoes are purely meta-recursive and do not improve execution safety,
  research substance, or overclaim risk, Codex must stop, record the degeneration, narrow the
  review target, and write `blocked_due_to_review_law_degeneracy` rather than adding another layer
  of self-governance.
- A reviewer must not reject a `learning_note`, `review_record`, or `audit_plan` merely because it
  cites this canonical section instead of reproducing the full MCTS controller law.

## Trial-2 AI-Postdoc Revision Invariants

This governance file inherits the Trial-1 experimental record and the plan-governance revision
program:

- `docs/AIpostdoc/reports/trial1_ai_postdoc_experiment_record_2026-05-17.md`
- `docs/AIpostdoc/plans/dynaremcp_bgs_master_subplan_revision_plan_ai_postdoc_thesis_gates_2026-05-17.md`

The following status labels are mandatory in Phase 9/10/10a governance:

- `evidence_docket`;
- `blocked_dossier`;
- `blocked_dossier_accepted_as_governance_only`;
- `blocked_after_research_attempts`;
- `local_completion_only`;
- `chapter_package_candidate`;
- `chapter_package_accepted`;
- `chapter_package_rejected`;
- `frontier_monograph_candidate`;
- `partial_thesis_candidate`;
- `blocked_thesis_dossier`;
- `thesis_grade_candidate`;
- `thesis_grade_rejected`;
- `mechanical_assembly_rejected`;
- `critic_scope_invalid`;
- `thesis_snapshot_required`;
- `thesis_snapshot_missing`;
- `thesis_trajectory_review`;
- `thesis_trajectory_improved`;
- `thesis_trajectory_weak`;
- `thesis_trajectory_failed_twice_recompute_scoring`.

Every phase-end audit must answer:

```text
What thesis-grade substance was added?
```

Every serious research-run checkpoint and every Phase 10/10a handoff must also answer:

```text
Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
```

If the answer is none, the status is `local_completion_only`. A local artifact with clean
provenance, a readable blocked dossier, a successful build, or a useful branch table cannot promote
to a thesis gate without thesis-grade substance.

`blocked_dossier_accepted_as_governance_only` is not a thesis or chapter pass. It means the dossier
is auditable and the research/thesis gate failed.

Every critic review must declare its target class. A review of `blocked_dossier` adequacy cannot be
used as acceptance of a `chapter_package_candidate` or `thesis_grade_candidate`.

Candidate-thesis assembly law:

- Failure to satisfy full thesis-grade gates blocks the `thesis_grade_candidate` label only.
- It does not by itself block Phase 10 from producing a useful, honestly labeled scholarly
  synthesis.
- After a declared Phase 10a research budget is exhausted, Phase 10 must choose the strongest
  defensible output class:
  - `thesis_grade_candidate` when all thesis gates pass;
  - `partial_thesis_candidate` when substantial coherent research, local propositions, or chapter
    packets can teach a reader but some chapters remain blocked;
  - `frontier_monograph_candidate` when the artifact is mainly a state-of-frontier synthesis plus
    research queue;
  - `blocked_dossier` when the evidence is traceable but too thin or incoherent for scholarly
    exposition.
- A `partial_thesis_candidate` cannot claim final corrected model status, production Dynare
  readiness, likelihood/filter readiness, TFP readiness, or paper-error certainty unless those
  specific gates pass. It must label proved, cited, diagnostic, conjectural, review-debt, and
  blocked claims explicitly.
- A critic may veto the chosen label. If the artifact called `partial_thesis_candidate` is merely a
  log bundle, stitched ledger, or blocked dossier, it must be demoted and the missing substance must
  be queued.

MCTS-style forensic research-tree law:

- The controlling research unit is a node in a durable frontier tree. Global phase budgets are
  secondary to node-level depth.
- Every unresolved scholarly or implementation issue must become a node with hypotheses, witnesses,
  derivation targets, diagnostics, value, uncertainty, dependency unlock, implementation unlock,
  cost, overclaim risk, score, depth, children, and status.
- A selected node must run exactly three substantive research-review rounds unless a `true_veto`,
  `requires_human_decision`, or `scope_invalid` certificate is written. No selected node may be
  admitted, blocked, expanded, pruned, or requeued before round 3 without that certificate.
- Allowed transitions are `frontier -> selected -> round_1_complete -> round_2_complete ->
  round_3_complete -> admitted_local | admitted_chapter_package | expanded | pruned |
  blocked_after_research_attempts | requeued_with_updated_score`, with early terminal transitions
  only to `true_veto`, `requires_human_decision`, or `scope_invalid`.
- Safe admissible child nodes force `expanded` or `requeued_with_updated_score`, not terminal
  blocking. Blocked means safe research actions for that node and its admissible children have been
  exhausted under the current scope.
- Selection must record the canonical ordinal UCB-style score defined in
  `Canonical Research-Tree Value And Exploration Scoring Law` below. A node cannot be high value
  merely because it is easy or recently salient.
- Stop certificates must include a frontier snapshot enumerating all queued frontier nodes and
  provisional children with disposition proof and citation lines.
- Diagnostic `.mod` candidates are hypothesis artifacts. They can support diagnostic evidence but
  not corrected-model, implementation-ready, TFP-ready, or thesis-grade claims without separate
  gates. Thesis gates must distinguish diagnostic `.mod` evidence from implementation readiness.
- Artifact classes are separate review targets: documented candidate model, diagnostic `.mod`,
  implementation-ready `.mod`, partial thesis candidate, and thesis-grade report cannot promote
  into one another without their own gates and critic review.

Candidate-model documentation gate:

- A `documented_candidate_model` is a coherent, explicit hypothesis world committed to the
  candidate-model portfolio for reader review and future tests. It is weaker than a corrected
  model and stronger than a loose hypothesis.
- A branch may be committed to documentation only when it has:
  - declared scope and equation inventory;
  - explicit assumptions, timing, units, normalizations, convention choices, and closures;
  - no known unresolved internal contradiction in signs, timing, identities, dimensions,
    accounting, or declared closures;
  - source/witness map for core equations or blocks;
  - competing-world and rejected-world comparison;
  - known blockers, uncertainty, and forbidden claims;
  - diagnostic `.mod` candidate, no-mod certificate, or not-`.mod`-relevant disposition;
  - next-test ladder;
  - falsification or pruning rule.
- The controller may stop exploring a branch for documentation only when further safe exploration
  is unlikely to change its current label, ranking, or claim boundary, and remaining uncertainties
  have been converted into explicit child tests, tool requirements, or human-decision dockets.
- `documented_candidate_model_ACCEPT` is branch-local. It does not close the whole frontier and
  does not imply diagnostic `.mod`, implementation-ready `.mod`, partial thesis, thesis grade,
  likelihood/data readiness, TFP readiness, or final paper-error claims.

Five-class artifact-governance matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One explicit hypothesis world is coherent, bounded, ranked, testable, falsifiable, and worth committing to the candidate-model portfolio. | Corrected model, diagnostic `.mod` existence, implementation readiness, thesis-grade report, production likelihood, TFP readiness, or final paper-error claim. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One explicit hypothesis world has a syntactic/testable Dynare representation under stated assumptions and available diagnostics. | Corrected model, implementation readiness, thesis-grade report, production likelihood, or TFP readiness. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | The branch passes separate implementation gates for closure, timing, assumptions, normalizations, diagnostics, and hidden-assumption audit. | Thesis-grade exposition, paper correctness, production likelihood, data readiness, or TFP readiness. | `implementation_ready_candidate` |
| partial thesis candidate | Reader-facing synthesis exists with proved/cited/diagnostic claims, conjectures, competing worlds, blocked claims, and next tests. | Full thesis completion, corrected model, or implementation readiness. | `partial_thesis_candidate` |
| thesis-grade report | All chapter package gates and final critic gates pass with source citations, derivations, propositions/proofs, and implementation implications. | Production runtime, data, likelihood, or TFP claims unless separately proven. | `thesis_grade_candidate` |

## Canonical Chapter-Completion Controller Law

This section is the controlling law for the post-overnight MCTS revision. It closes the failure mode
where selected nodes can be completed honestly while no chapter package becomes thesis-useful.

The MCTS controller must optimize for chapter-package completion, not selected-node completion.
Every research node that can affect a chapter must record:

```text
target_chapter:
chapter_completion_impact:
chapter_package_requirements_advanced:
chapter_package_requirements_missing:
chapter_readiness_before:
chapter_readiness_after:
```

A node can be `admitted_local` while its chapter remains blocked. In that case the node result must
backpropagate into chapter readiness and create or requeue safe child nodes for the missing chapter
requirements. Safe high-value child nodes inherit:

```text
local_round_budget: 3
depth:
max_depth:
parent_chapter_gap:
selection_score:
```

Recursive child-node exploration continues until one of these conditions is true:

- the chapter package is accepted under `chapter_package`;
- declared max depth is reached with a stop certificate;
- a `true_veto`, `requires_human_decision`, or `scope_invalid` certificate fires;
- no safe admissible child node remains under the approved scope.

A node dossier is not a chapter package. A chapter package must include model background, notation
and timing table, primitive assumptions, equation inventory and status table, derivations,
proposition/proof packets, witness citations, competing worlds, rejected worlds and rejection
tests, surviving worlds and limitations, implementation implications, `.mod` candidate
implications where relevant, next tests, and critic review scoped to `chapter_package`.

## Canonical Thesis-Trajectory Checkpoint Law

This section closes the Stopguard300 thesis-drift failure. A serious research run can produce valid
operations, candidate-model portfolios, `.mod` badge boundaries, and honest labels while the actual
thesis artifact remains weak. The controller must therefore treat the current best thesis-shaped
LaTeX document as a live objective, not as an end-of-run formatting product.

Every serious BGS AI-postdoc run must produce a thesis-trajectory checkpoint every 50 valid
research operations. The checkpoint artifact directory is:

```text
thesis_snapshot_NN/
  thesis_snapshot_NN.tex
  thesis_snapshot_NN.pdf
  diff_against_previous_snapshot.md
  chapter_gap_matrix.md
  claim_registry_delta.md
  thesis_readiness_audit.md
  thesis_trajectory_review.md
  scoring_feedback.md
  build_log.txt
```

The snapshot must update the current best thesis-shaped LaTeX source. A newly written log-shaped
summary, ledger appendix, branch table, stop certificate, or report-like synthesis is not a valid
snapshot unless it is explicitly based on the current best thesis draft and improves, blocks, or
creates child work for thesis chapters.

The checkpoint must also satisfy the objective-realization gate inherited from the AI PostDoc
protocol:

```text
No material thesis-body delta means no thesis-progress credit.
```

Every checkpoint must classify itself as exactly one of:

```text
thesis_progress_snapshot
baseline_only_no_material_thesis_delta
checkpoint_failed_no_material_thesis_delta
objective_delta_blocked_pending_named_research
```

Only `thesis_progress_snapshot` counts as thesis trajectory progress. It requires a material
reader-facing change in the thesis body and a named thesis-blocking gap closed or narrowed.
`baseline_only_no_material_thesis_delta` is allowed only for Snapshot 00 or an explicit baseline
reset and cannot support a progress claim. `checkpoint_failed_no_material_thesis_delta` is required
when a progress checkpoint has no material thesis-body delta.
`objective_delta_blocked_pending_named_research` is non-progress and must name the research or
integration work blocking the thesis delta.

`diff_against_previous_snapshot.md` is mandatory. It must include separate TeX and PDF inspection
evidence: previous/current artifact paths, changed files, changed chapters or sections, body versus
metadata classification, pages affected when available, reader-facing concepts newly explained,
thesis-blocking gaps closed/narrowed/unchanged/newly discovered, claim-status deltas, and the
outcome label. PDF compilation is build evidence only; it is not semantic improvement.

The review target class is:

```text
thesis_trajectory_review
```

The critic must review as a skeptical macro-finance dissertation examiner and answer:

```text
Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
```

The review must inspect the actual `.tex`, compiled PDF, `diff_against_previous_snapshot.md`,
chapter gap matrix, claim-registry delta, and thesis-readiness audit. It must reject if
research-operation ledgers, honest labels,
candidate-model acceptance, diagnostic `.mod` acceptance, stop certificates, or Claude acceptance
under another target class substitute for thesis progress.

The critic must also answer:

```text
What can a macro-finance reader understand now that they could not understand in the previous
snapshot?
Which pages, chapters, or sections changed?
Which named thesis-blocking gap was closed or narrowed?
```

If the critic cannot answer these with artifact citations, the checkpoint is not a
`thesis_progress_snapshot`, even if it is accepted as a baseline or honest non-overclaiming record.

The checkpoint verdict must feed back into MCTS/UCB scoring:

- increase value for branches that improved the thesis draft, closed a named thesis-blocking gap,
  or created exact child work needed for thesis improvement;
- reduce value for branches that produced only local artifacts, labels, ledgers, or review records;
- raise exploration priority for underdeveloped chapters that prevent self-contained exposition;
- record `thesis_trajectory_feedback` in the next scorecard.

If two consecutive thesis snapshots are `thesis_trajectory_weak` or fail to improve the thesis
draft, the controller must not continue the same scoring policy. It must recompute branch scores,
change branch selection, split overbroad nodes, alter depth/breadth policy, park locally productive
but thesis-weak work, or request a human PI decision. The required status is
`thesis_trajectory_failed_twice_recompute_scoring` until this reconsideration is documented.

Research progress counts toward the master thesis objective only if it:

1. improves the current thesis draft;
2. closes or narrows a named thesis-blocking gap; or
3. creates exact child work needed to improve the thesis draft.

Artifact production, honest labels, candidate-model acceptance, diagnostic `.mod` acceptance,
complete manifests, and stop certificates are necessary audit evidence only. They do not by
themselves establish thesis trajectory progress.

Before any checkpoint closeout, reset memo, Phase 10 synthesis, or final user-facing answer, the
agent must inspect the thesis-source/body delta. If the source diff is metadata-only, if the only
new content is a ledger/appendix/review/reset memo/stop certificate, or if Claude accepts only a
baseline without naming new reader-facing understanding, finalization is blocked until the
checkpoint is labeled `baseline_only_no_material_thesis_delta`,
`checkpoint_failed_no_material_thesis_delta`, or
`objective_delta_blocked_pending_named_research` and the next integration action is named.

## Canonical Research-Tree Value And Exploration Scoring Law

This section is the governing law for defining high-value branches. Its purpose is to avoid both
local artifact completion and over-drilling in one familiar area. The controller must score
research nodes by expected contribution to the final scholarly product plus an explicit epistemic
frontier value, not by ease, convenience, or recent attention.

Each selected node must include a scorecard with one-sentence justification for every numeric
entry. Use ordinal values rather than false precision:

```text
0 = none or not applicable
1 = weak
2 = moderate
3 = strong
```

The raw score is:

```text
raw_value =
  thesis_value
+ chapter_completion_impact
+ dependency_unlock
+ mod_candidate_unlock
+ uncertainty_reduction
+ exploration_bonus_capped
+ evidence_availability
- expected_cost
- overclaim_risk
- local_completion_risk
```

Field definitions:

| Field | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| `thesis_value` | no reader/model value | appendix/background value | improves one important chapter | central to the economic model or final decision |
| `chapter_completion_impact` | no readiness movement | adds evidence only | moves blocked to partial or partial to near-accepted | likely produces or accepts a chapter package |
| `dependency_unlock` | unlocks nothing | unlocks one small child | unlocks one major chapter/phase | unlocks multiple chapters, `.mod` promotion, or final synthesis |
| `mod_candidate_unlock` | unrelated to `.mod` | clarifies candidate assumptions | advances one badge | advances multiple badges or can promote/demote a leading candidate |
| `uncertainty_reduction` | confirms known material | narrows one minor hypothesis | prunes/ranks several worlds | could collapse a major ambiguity |
| `evidence_availability` | unavailable, private, paywalled, unsafe | exists but hard to use | local evidence needs extraction | evidence and tools are ready now |
| `expected_cost` | tiny | one normal node | several children likely | large subtree or many dependencies |
| `overclaim_risk` | low | manageable | likely to tempt unsupported claims | high risk of false certainty |
| `local_completion_risk` | directly improves proof/test/chapter | mostly useful | could become a pretty dossier without substance | likely log/governance completion only |

The exploration bonus represents epistemic frontier value. It rewards uncertain, underexplored,
high-pruning nodes so the search does not drill only where the agent already has momentum:

```text
exploration_bonus_uncapped =
  underexplored_bonus
+ world_count_bonus
+ stale_node_bonus
+ novelty_bonus
+ expected_pruning_power_bonus
exploration_bonus_capped = min(4, exploration_bonus_uncapped)
```

Use this scale for each exploration subfield:

| Exploration subfield | 0 | 1 | 2 |
| --- | --- | --- | --- |
| `underexplored_bonus` | heavily explored | some prior work but thin | little or no prior work |
| `world_count_bonus` | one surviving world | two surviving worlds | three or more plausible worlds |
| `stale_node_bonus` | worked in the latest run | not worked recently | repeatedly postponed despite importance |
| `novelty_bonus` | same evidence type as before | new evidence type/derivation/source/diagnostic | opens a genuinely new branch |
| `expected_pruning_power_bonus` | little pruning expected | can prune/rank one local family | can prune/rank several downstream worlds |

The UCB-like score is:

```text
ucb_bonus = exploration_constant * sqrt(log(parent_visits + 1) / (node_visits + 1))
selection_score = raw_value + ucb_bonus
```

For runs with thesis-trajectory checkpoints, the next scorecard must also record:

```text
thesis_trajectory_feedback
```

This feedback is positive when the last thesis snapshot improved self-contained monograph
trajectory or closed a named thesis-blocking gap, zero when it had no material effect, and negative
when the run produced local artifacts without thesis movement. The controller must explain how this
feedback changed branch ranking or why it did not.

Default values:

```text
exploration_constant: 2
parent_visits: prior research operations in the chapter/problem family, with tick rows as
  subordinate evidence only
node_visits: prior selected research operations for this node, with tick rows as subordinate
  evidence only
```

Run-specific weights may be changed only by a written scoring-parameter certificate that explains
why the default would misallocate search effort. A selected-node artifact must record
`raw_value`, `ucb_bonus`, `selection_score`, `node_visits`, `parent_visits`, and the scorecard
justifications.

Hard scoring caps and guards:

- If `evidence_availability == 0`, the node can be selected only for evidence acquisition or
  source-access certification, not proof, correction, or promotion claims.
- If `overclaim_risk == 3`, selection requires claim-demotion language and critic review before
  any acceptance.
- If `local_completion_risk == 3`, selection requires an explicit chapter-package delta or
  `.mod` badge delta before the node may consume budget.
- A node cannot be selected merely because it is easy. It must improve at least one of:
  chapter-package readiness, diagnostic `.mod` promotion evidence, hypothesis-world pruning, or
  executable tool-design requirements.

Anti-drilling budget law:

- No chapter/problem family may consume more than 40 percent of a run's research operations unless
  a concentration certificate states the dependency unlock, expected thesis value, why this is not
  local overfitting, and the stop condition.
- At least 25 percent of selected research operations in a serious run must go to underexplored
  nodes with plausible chapter value unless all such nodes are unsafe, unavailable, or dominated by
  a written veto.
- Every five research operations, recompute the frontier and force at least one exploration pick
  unless the stop certificate proves no safe high-uncertainty candidate remains.
- A node that fails twice to improve chapter readiness, `.mod` badge evidence, hypothesis pruning,
  or tool-design requirements must split into child nodes, be pruned, or be parked with a precise
  stop reason.

Serious-run budget guidance:

- A governance smoke run may use 10-15 operation records or a small tick ledger explicitly labeled
  as non-serious smoke evidence.
- A serious overnight research run must declare a research-operation budget and may also maintain a
  subordinate tick ledger. The BGS frontier requires both width and depth, but neither width nor
  depth is certified by tick-row counts alone.
- Budget exhaustion is not frontier exhaustion. If safe high-value nodes remain after a serious
  run, the stop certificate must say `budget_exhausted_frontier_open` and list the next frontier.

## Canonical Stop-Reasonableness And Master-Drift Guard

This section closes the honest-under-spend and premature-stop failure. Truthful labels, clean
ledgers, complete manifests, stop certificates, and Claude artifact-quality acceptance are
necessary audit evidence only. They do not prove that stopping is reasonable.

Default controller assumption:

```text
stopping_is_invalid_until_proven_valid
```

Before any final answer, final stop certificate, Phase 10 synthesis, or "next best move" handoff,
the controller must answer:

```text
If I were not allowed to stop, what concrete safe operation would I execute next?
```

If the answer identifies a safe operation that can add source evidence, derivation/proof evidence,
chapter-readiness delta, diagnostic `.mod` badge evidence, hypothesis-world pruning, or executable
tool-design requirements, stopping is invalid. "Next frontier" rows are queue entries to execute,
not suggestions to hand back to the user.

Premature-under-spend veto:

```text
if valid_operations_completed < declared_operation_budget
and safe_frontier_open
and not catastrophic_blocker
and not explicit_user_pause:
    stop_validity = invalid_premature_under_spend
```

In that state `budget_not_honestly_spent` is allowed only as an internal checkpoint, crash/recovery
state, supervisor-escalation state, or human-requested interim synthesis label. It is not a valid
final closeout and must not by itself trigger Phase 10 final synthesis.

Valid stop proof requires one of:

- declared operation budget honestly exhausted;
- safe frontier exhausted under the approved scope;
- true veto, `requires_human_decision`, or `scope_invalid` certificate;
- explicit user pause or status-only request;
- accepted target artifact plus proof that no safe higher-value in-scope operation remains for the
  declared run objective.

Every serious-run stop certificate must include:

```text
declared_operation_budget:
valid_operations_completed:
safe_frontier_open:
safe_frontier_nodes:
safe_next_operation_available:
next_safe_operation_if_not_stopping:
catastrophic_blocker:
explicit_user_pause:
current_target_class:
right_review_target_completed:
stop_class:
stop_validity:
required_controller_action:
```

Allowed `required_controller_action` values are:

```text
continue_current_node
split_node
switch_to_higher_value_node
valid_stop
```

The following are invalid standalone outcomes: writing a nicer stop certificate, summarizing the
next best move, accepting honest under-spend, polishing a local dossier, or assembling Phase 10
only because the output label is honest.

Master-goal drift guard:

Every five to ten research operations, and before any closeout, the controller must record:

```text
master_goal:
current_node:
current_activity:
artifact_created_or_updated:
target_chapter:
chapter_readiness_delta:
mod_badge_delta:
hypothesis_pruning_delta:
tool_design_delta:
same_node_repetition_count:
local_completion_risk:
log_compilation_risk:
reason_this_serves_master_program:
drift_verdict:
required_controller_action:
```

If two consecutive controller intervals produce no chapter-readiness delta, no `.mod` badge delta,
no hypothesis-pruning delta, and no tool-design delta, the controller must `split_node`,
`switch_to_higher_value_node`, or precisely prune/park the node. Continuing the same local artifact
requires a concentration certificate that proves the next operation is still the best route to the
master program goal.

Claude or any independent critic reviewing serious-run closeout must include target class:

```text
controller_stop_validity_and_master_drift
```

That target reviews the controller's intention and stop/switch/split/synthesis decision. It is
separate from artifact quality, honest-label review, `research_depth_and_duration`,
`postdoc_substance`, `node_execution`, `chapter_package`, `mod_candidate_promotion`, and
`final_thesis_artifact`. Acceptance under any one of those targets cannot substitute for
`controller_stop_validity_and_master_drift`.

Tool-design requirement: the cross-MCP orchestrator/controller must eventually provide
`controller_reasonableness_validator(stop_state, frontier_state, recent_delta_state,
master_goal_state)`. A regression fixture with 34 valid operations out of a declared 150-operation
budget, safe frontier open, safe next operation available, no catastrophic blocker, and no explicit
user pause must return `invalid_premature_under_spend` with required action
`continue_current_node`, `split_node`, or `switch_to_higher_value_node`.

## Canonical Research-Operation Budget Law

This section closes the UCB150 atomized tick / packet-row substitution failure. The artifact-
producing tick law remains necessary, but a `tick_row` is not the serious-run budget unit. The
budget unit for serious BGS AI-postdoc runs is a sustained `research_operation`.

A serious-run operation must be a distinct source-reading, witness-comparison, derivation/proof,
MathDevMCP proof-obligation, diagnostic `.mod`, `.mod` badge, data/measurement contract,
chapter-writing, hypothesis-world pruning, tool-design harvesting, or critic-revision act. A
single compact packet table may contain many tick rows, but it counts as one operation unless each
row maps to a distinct operation id with separate evidence, derivation, diagnostic, chapter, or
tool-design work.

Every serious run must maintain a `research_operation_manifest` with:

```text
operation_id:
selected_node:
primary_node:
operation_type:
research_question:
started_at_or_elapsed:
sources_or_tools_used:
work_performed:
artifact_paths:
tick_rows_supported:
new_evidence_or_derivation:
claim_status_delta:
chapter_readiness_delta:
mod_badge_delta:
hypothesis_world_delta:
tool_requirement_delta:
review_target:
why_this_is_sustained_research:
packet_row_substitution_check:
```

Allowed `operation_type` values are:

```text
source_witness_operation
primitive_derivation_operation
proposition_proof_operation
mathdev_proof_obligation_operation
diagnostic_mod_operation
mod_badge_operation
data_measurement_contract_operation
chapter_writing_operation
hypothesis_world_pruning_operation
candidate_model_documentation_operation
tool_design_harvesting_operation
critic_revision_operation
```

At least one delta field must be nonempty. A complete tick ledger, a complete manifest, or an
honestly labeled artifact is necessary audit evidence only; none of them alone certifies sustained
research depth, serious-budget expenditure, chapter-package readiness, or thesis-useful substance.

Elapsed wall-clock time is subordinate evidence only. Elapsed time cannot certify serious research
budget expenditure unless paired with sustained research operations. A long run with thin operation
evidence fails the same way as a short run with atomized rows.

Packet-row substitution is forbidden:

- `tick_row` records are subordinate evidence, not the budget unit;
- a 25-row artifact packet from one compact writing pass counts as one packet operation;
- the same artifact path can support multiple operations only when each operation has a distinct
  operation id, research question, work performed, delta, and packet-row-substitution check;
- a run that claims 150 valid rows from six packet tables but cannot show distinct sustained
  operations must be demoted to `atomized_packet_batch` or `budget_not_honestly_spent`.

Deterministic stop-certificate demotion is mandatory:

- Use `budget_exhausted_frontier_open` only when the declared operation budget is honestly spent
  or the unspent portion is precisely justified by safe frontier exhaustion or true veto.
- Use `atomized_packet_batch` when many ledger rows come from compact packet slicing rather than
  distinct operations.
- Use `substance_shortfall` when operation evidence exists but is too thin for the declared
  serious-run budget or chapter-package objective.
- Use `budget_not_honestly_spent` when the declared budget was not materially spent and no stronger
  stop label is justified.

Claude or any independent critic reviewing a serious run must include target class
`research_depth_and_duration` or `postdoc_substance` in addition to the relevant artifact target.
Ledger/manifest conformance is necessary but insufficient. If `research_depth_and_duration` or
`postdoc_substance` fails, serious-run completion is rejected even when tick rows are complete and
labels are honest.

Tool-design requirement: the cross-MCP orchestrator must eventually validate
`research_operation_manifest` records, operation-to-tick mapping, packet-row-substitution checks,
and stop-label demotion. A regression fixture that claims 150 rows from six packet tables but only
six operation ids must fail as `atomized_packet_batch`.

## Canonical Artifact-Producing Tick Law

This section closes the UCB100 thin-synthesis failure. A controller tick is not an accounting
label, a prose paragraph, or a summarized round. A tick counts only if it creates or materially
updates at least one concrete research artifact.

Valid tick artifacts include:

- source witness packet with citation lines, page/line anchors, and reliability classification;
- primitive derivation or proposition/proof packet;
- MathDevMCP proof obligation result or explicit missing-assumption certificate;
- diagnostic `.mod` candidate, no-mod certificate, or badge evidence update;
- static/dynamic diagnostic result that is allowed by scope;
- hypothesis-world ledger update that rejects, admits, ranks, or expands worlds with evidence;
- chapter section draft with notation, assumptions, claims, proof status, and citations;
- data/measurement contract update with fields, evidence paths, and blocked gates;
- executable tool-design requirement with owner, schema/API need, motivating artifact, and
  proposed acceptance test;
- Claude/Codex review record that inspects an actual artifact and causes acceptance, demotion,
  patching, pruning, or requeue.

Invalid tick artifacts include:

- summaries of prior work with no new claim status, proof, witness, diagnostic, or chapter delta;
- scorecard-only updates;
- stop certificates, run manifests, or controller logs unless paired with a concrete research
  artifact from the same tick;
- rewritten prose that does not add citations, derivations, claim demotions, or chapter substance;
- Claude acceptance of honest labeling when the reviewed artifact adds no new research substance.

Every tick record must include:

```text
tick_id:
selected_node:
artifact_created_or_updated:
artifact_type:
new_evidence_or_derivation:
claim_status_change:
chapter_readiness_delta:
mod_badge_delta:
hypothesis_world_delta:
tool_requirement_delta:
why_this_tick_counts:
```

At least one of `new_evidence_or_derivation`, `claim_status_change`, `chapter_readiness_delta`,
`mod_badge_delta`, `hypothesis_world_delta`, or `tool_requirement_delta` must be nonempty. If all
are empty, the tick is invalid and cannot count toward the budget.

Depth-before-width law for serious runs:

- A serious research run should select at most five primary nodes by default unless the declared
  operation budget and breadth certificate justify wider search.
- Each primary node should receive sustained research operations before the controller widens the
  frontier, unless the node is accepted, pruned, parked, or vetoed earlier. Tick rows can document
  sub-results, but they cannot substitute for operation depth.
- Selecting more than five primary nodes requires a breadth certificate explaining why breadth has
  higher expected chapter value than deeper work and listing the artifact-producing deliverable for
  each extra node.
- A run that spends most ticks producing cross-node summaries rather than node-deep artifacts must
  be labeled `thin_synthesis_batch`, not `serious_research_run`.
- Claude review target for serious runs must include `research_depth_and_duration` or
  `postdoc_substance`; honesty of labels is necessary but not sufficient for acceptance.
- A final stop certificate for a serious run must report valid ticks, invalid attempted ticks,
  research operations, invalid or atomized attempted operations, artifact count by type, primary
  nodes selected, depth reached per node, operation-to-tick mapping, packet-row-substitution checks,
  and concrete research deltas. Budget exhaustion without enough sustained operation evidence is
  `budget_not_honestly_spent`, `atomized_packet_batch`, or `substance_shortfall`.

## Canonical Target-Class Review Law

Every critic review must declare exactly one target class:

```text
plan_governance
node_execution
chapter_package
mod_candidate_promotion
final_thesis_artifact
```

Acceptance is valid only inside the declared target class:

```text
node_execution_ACCEPT != chapter_package_ACCEPT
chapter_package_ACCEPT != final_thesis_artifact_ACCEPT
mod_candidate_promotion_ACCEPT != thesis_grade_ACCEPT
plan_governance_ACCEPT != research_success
```

`ACCEPT with limitations` triggers continued research, demotion, or a precise stop certificate
unless the declared target class is explicitly limited and the artifact label preserves that
limitation. A final artifact review must inspect the assembled document. A chapter-package review
must inspect the chapter package. A node review must not be used to certify either.

## Canonical `.mod` Promotion-Badge Law

Diagnostic `.mod` candidates are allowed before final correctness. They are instruments for
declared hypothesis worlds. Promotion beyond diagnostic status requires explicit badge evidence:

```text
parse:
count:
timing:
residual:
steady_state:
determinacy:
OBC_runtime:
data_contract:
likelihood_readiness:
```

Each badge must be one of `pass`, `fail`, `blocked`, `not_applicable`, or `not_attempted`, with an
evidence path and claim limit. A branch may be ranked for next-test value without being promoted.
No `.mod` file may be called `implementation_ready_candidate` unless the relevant badges pass or
are explicitly `not_applicable` with justification.

A no-mod certificate is valid only when no honest diagnostic candidate world is sufficiently
specified. It must list the missing equations, closures, assumptions, normalizations,
data/measurement objects, and child nodes needed to make a diagnostic candidate possible.

## Canonical Tool-Design Harvesting Law

Every failure observed in the BGS pilot must become an executable tool-design requirement, not only
a prose lesson. Each requirement record must include:

```text
original_failure:
attempted_remedy:
result_of_remedy:
remaining_failure:
owner_mcp_or_skill:
schema_or_api_need:
motivating_case_artifact:
proposed_acceptance_test:
```

Examples of valid owners include ResearchAssistant, MathDevMCP, DynareMCP, a future DataMCP, a
cross-MCP orchestrator, or a reusable Codex/Claude skill. A final Phase 9 or Phase 10 process
report must reject any new tool gap that lacks owner, schema/API need, motivating artifact, and
acceptance test.

## Why This Governance Exists

The current Phase 10 LaTeX artifact improved over the earlier machine-log bundle, but it still
failed the user's true standard: a self-contained academic thesis/monograph with complete model
exposition, derivations, citations, alternative hypotheses, and implementation-readiness logic.

That failure is a governance failure, not a LaTeX failure. The agent optimized locally against the
previous bad artifact ("better than a log bundle") instead of optimizing globally against the
absolute thesis-grade requirement. This document overrides weaker acceptance language in the BGS
master program, Phase 10 subplan, forensic reconstruction procedure, and monograph auto-writing
plan.

## Non-Negotiable Laws

### Law 1: Absolute Standard Beats Relative Improvement

No artifact may be accepted because it is "better than before." Acceptance is measured only against
the thesis-grade rubric below. A 38-page readable draft can still be a failed thesis artifact.

### Law 2: The Current Report Is A Failed Draft, Not A Baseline

The existing `final_bgs_forensic_reconstruction_report.pdf` may be used as scaffolding, outline, or
evidence index. It must not be treated as substantially meeting the final requirement.

### Law 3: Review Debt Blocks Thesis Acceptance

`review_debt` is allowed as a claim status, but a chapter or report containing material review debt
cannot be marked `accepted` or `thesis_grade`. It can only be marked:

- `draft_with_review_debt`;
- `blocked_pending_derivation`;
- `blocked_pending_evidence`;
- `blocked_pending_human_judgment`.

Review debt is honest, but it is not completion.

### Law 4: Missing Substance Triggers Research Work, Not Prose Smoothing

If a chapter lacks a primitive derivation, citation, page crop, equation table, data contract, or
implementation gate, the next action is to create and execute the missing research/proof/evidence
task. The agent must not replace missing substance with polished summary prose.

### Law 5: Independent Critic Veto Is Mandatory

A thesis-grade claim requires an independent adversarial review pass. Preferred reviewer:
Claude Code or another independent model/agent instructed to act as a skeptical dissertation
examiner. If such a reviewer is unavailable, the artifact must be marked `unreviewed_draft`, not
`thesis_grade`.

The critic has veto power. A veto means the author must revise, add evidence, run derivations, or
mark the chapter blocked. The author cannot overrule the critic by saying the artifact improved.

### Law 6: Claim Registry Before Prose

No new monograph drafting pass may begin until the claim registry maps every planned substantive
claim to:

- source witness or derivation target;
- proof/citation/diagnostic/conjecture/blocked status;
- chapter destination;
- reviewer status;
- implementation implication.

### Law 7: Proof Obligations Are First-Class Work Items

Every equation-level doubt must create a proof obligation. A proof obligation must include:

- economic object;
- paper expression and location;
- YAML/code/data/literature witnesses;
- assumptions and symbol mappings;
- proposition;
- derivation/proof plan;
- alternative worlds;
- rejection tests;
- status.

### Law 8: Monograph Completion Requires A Model Atlas

A thesis-grade report must contain a self-contained model atlas before anomaly discussion. The atlas
must explain households, firms, banks, central bank/QE policy, government/asset markets, shocks,
measurement, estimation target, timing, units, normalizations, and state/observable objects.

### Law 9: Implementation Readiness Is A Separate Gate

Dynare, TFP, likelihood/filter, data, and posterior claims must be separately gated. Passing a
source parse, a diagnostic `.mod`, or a row-level CSV check never implies implementation readiness.

The report must not say "no `.mod` is possible" when diagnostic candidates exist. It must document
the `.mod` candidate portfolio and explain why each candidate is diagnostic, reduced, source-parity,
OBC-fixture, blocked, or implementation-ready.

### Law 10: Blocked Is Better Than Fake Completion

If the evidence does not support a thesis-grade final monograph, the correct output is a blocked
thesis dossier with exact missing derivations, citations, evidence, and human decisions. It is not a
thin report labelled final.

This law does not forbid a `partial_thesis_candidate`. When the research budget has produced
coherent partial derivations, source witnesses, candidate worlds, and implementation diagnostics,
the correct output is not silence and not fake completion. The correct output is the strongest
truthful candidate label, with explicit limits and a next research queue.

### Law 11: The LaTeX Phase Is A Research-Writing Program, Not Formatting

The LaTeX phase must not be treated as "turn logs into prose." It is a full scholarly production
program. If the evidence base is missing a model atlas, proof obligation, citation packet,
equation-status table, data-contract explanation, alternative-world map, or implementation-candidate
portfolio, the LaTeX phase must create or explicitly block that work package before claiming
completion.

### Law 12: No Label-Only Exposition

Internal labels such as `C.75`, `C.76`, `OBC`, `YAML parity`, or `review_debt` are index keys, not
academic explanation. The report must translate every label into the economic object, mathematical
statement, source witness, competing interpretations, and implementation consequence. A reader must
not need the chat transcript, JSON logs, or branch file names to understand the argument.

### Law 13: The Dynare Candidate Portfolio Is Necessary But Not Sufficient

The `.mod` candidate portfolio is one required part of the thesis dossier. It cannot substitute for
the original-model atlas, mathematical derivations, source/citation audit, data/measurement
contract, likelihood/TFP readiness analysis, and tool-design lessons. Conversely, the report cannot
claim "no Dynare path" without documenting the candidate portfolio and the exact tests that would
rank, prune, or promote each candidate.

### Law 14: Audit Is Admission Control, Not A Post-Hoc Label

The thesis audit must decide whether material may enter the monograph as accepted scholarship. It is
not enough to write a thin chapter, run an audit, label the result `draft_with_review_debt`, and
move on. Any failed audit creates mandatory research/proof/evidence work packages and sends the
chapter back to the author loop.

Failed material may appear only in a blocked-work docket or appendix with a clear non-acceptance
label. It must not be integrated into the main monograph as if it were a completed chapter.

### Law 15: Thin Chapters Are Non-Chapters

A substantive chapter with only a few pages of prose fails admission by default. Page count is not
the scholarly target, but extreme shortness is evidence that the chapter probably lacks model
background, definitions, equation tables, derivations, citations, alternative worlds, implementation
implications, or review history.

Each substantive chapter must contain a minimum chapter package:

- reader-facing research question and chapter thesis;
- model-block exposition before issue labels;
- notation, timing, unit, and normalization definitions used in the chapter;
- equation/status table for the block or an explicit reason the block is not equation-based;
- claim registry entries and support status for all substantive statements;
- proposition/proof or derivation sections for mathematical claims;
- source/citation packet for paper, code/YAML, data, documentation, or literature witnesses;
- alternative-world analysis when competing interpretations survive;
- implementation implications and forbidden claims;
- critic review and author response history.

For any substantive chapter shorter than roughly 8 PDF pages or 3,000 words excluding tables,
appendices, and bibliography, the critic must veto unless the chapter is explicitly classified as
front matter, a brief index, or a blocked-work docket. A short chapter can be kept as a work package;
it cannot be counted as thesis-grade scholarship.

### Law 16: Independent Critic Has Hard Veto Power

The independent critic is an examiner, not an advisor. A critic veto is binding. The author agent
must not overrule, ignore, relabel, or average away a veto. The only valid responses are:

- add evidence;
- add or repair derivations;
- clarify definitions and model exposition;
- demote claims to conjecture/review debt/blocked;
- split or expand the chapter package;
- mark the chapter blocked with exact missing evidence or human decision.

An unresolved critic veto blocks chapter acceptance, final monograph integration, and any
`thesis_grade_candidate` label.

### Law 17: Minimum Ten-Round Author/Critic Loop

Before any report can be labelled `thesis_grade_candidate`, the author/critic process must complete
at least ten logged revision-audit rounds across the monograph. The ten rounds are a lower bound,
not a target. If gates still fail after round 10, the author continues until all gates pass or a
true stop condition fires.

Each round must have an artifact directory or log entry with:

- round number;
- chapters or work packages reviewed;
- critic vetoes and required tasks;
- author response;
- evidence/proof work performed;
- gates passed/failed;
- remaining blockers;
- decision to continue, block, or request human judgment.

Stopping before ten rounds is allowed only for a true impossibility: unavailable private evidence,
permission boundary, irreducible contradictory sources that require principal-investigator judgment,
or technical build failure that cannot be locally fixed. "The draft is better" and "the audit
failed" are not stop conditions.

### Law 18: Claude Code Meta-Review Must Accept The Governing Plans

At the end of any execution that claims the BGS pilot plans, Phase 9/10 handoff, or completion
standard are ready, Codex must run an independent Claude Code review of the governing documents:

- `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`;
- `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md`;
- `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md`;
- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`;
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`;
- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`.

Claude Code reviews as an independent skeptical examiner of the program design, not as a copyeditor.
It must assess whether the plans prevent local optimization, enforce thesis-grade standards, keep
the BGS work framed as a tool-design/research-salvage experiment, preserve the hard-veto critic
loop, and make the completion standard executable.

Claude Code has hard veto power over the plan-completion standard. Codex must audit Claude's
review, but Codex cannot overrule a Claude veto. The valid Codex responses are:

- accept the critique and patch the plans;
- show evidence that a critique is already satisfied, then ask Claude to re-review;
- narrow an ambiguous critique into an explicit plan patch and ask Claude to re-review;
- stop as `blocked_pending_claude_plan_acceptance` after the maximum loop count.

Codex must loop until Claude Code returns an explicit acceptance or until ten meta-review iterations
are exhausted. If Claude has not accepted by iteration 10, the execution is blocked and no plan,
Phase 10 output, report, or completion standard may be called accepted.

### Law 19: Substantive Rounds Require Measurable Delta

A review or revision round counts only when it changes the state of knowledge, gates, or blockers.
For the ten-round author/critic loop, a counted round must do at least one of:

- close at least one failed thesis gate with evidence;
- add at least one new proof, derivation, source witness, data-contract artifact, diagnostic
  artifact, or implementation-readiness artifact;
- convert at least one ambiguous concern into a concrete work package, blocked decision, or
  human-decision item;
- reject at least one alternative world with an explicit test;
- promote, demote, or prune at least one Dynare/TFP/data readiness claim with evidence.

Empty reviews, copyediting-only passes, restatements of known blockers, or rebuttal-only responses
do not count toward the ten-round minimum.

For the Claude Code plan meta-review loop, a vetoed iteration counts only if Codex produces either:

- a concrete plan-file patch that addresses at least one Claude concern; or
- a cited demonstration that the concern is already satisfied in the governing documents, followed
  by a re-review request.

Rebuttal-only Codex responses do not count as meta-review iterations.

### Law 20: Tool-Design Objective Controls Work-Package Priority

This pilot is a tool-design and research-salvage experiment, not a BGS repair project. Every Phase 9
handoff item, Phase 10 chapter work package, missing-substance task, and review-round response must
include:

```text
objective_class: tool_design | research_salvage | local_bgs_repair
objective_rationale:
```

Definitions:

- `tool_design`: directly improves requirements, schemas, prompts, MCP behavior, orchestration, or
  future-paper workflow.
- `research_salvage`: improves the governed decision about whether the economic idea/model is
  salvageable, implementable, or worth further evaluation.
- `local_bgs_repair`: mainly fixes or deepens BGS-specific paper/code/model content without
  materially improving the pilot decision or tool-design lessons.

Items classified only as `local_bgs_repair` are forbidden unless the user separately approves a
BGS-repair objective. When several safe tasks are available, prioritize tasks that advance both
thesis gates and `tool_design`/`research_salvage`. Deprioritize tasks that merely beautify,
lengthen, or deepen BGS-specific repair.

If the Claude Code meta-review loop reaches ten iterations without acceptance, Codex must write
`04_model_note/monograph_work/claude_plan_meta_review/final_unresolved_meta_review_matrix.md`
with one row per remaining concern: concern, Claude iteration, Codex response, patches attempted,
evidence, current status, and exact reason acceptance was not reached.

### Law 21: Research Dossiers Before Monograph Assembly

The final LaTeX monograph must not be written directly from raw logs, partial ledgers, or a
last-minute synthesis pass. Every substantive chapter must be backed by a Phase 10a research dossier
that has passed the research/write/audit loop or is precisely blocked.

The required loop is:

```text
research -> think -> collect evidence -> derive -> write dossier -> audit -> revise
```

Phase 10 may assemble admitted dossiers and precisely blocked dossier summaries. It may not invent
missing primitive derivations, page/source packets, model-atlas exposition, or implementation
readiness logic during final prose integration. If a needed dossier is missing or not admitted,
Phase 10 must return that work to Phase 10a.

Each dossier must contain the economic object, witness packet, notation/timing, equation inventory,
assumptions, competing hypotheses, derivation targets, propositions/proofs, diagnostic tests,
rejected and surviving worlds, implementation implications, forbidden claims, objective class,
critic review, author response, and admission decision.

## Thesis-Grade Rubric

A final report may be marked `thesis_grade_candidate` only if all gates pass:

1. **Reader self-containment gate**
   - A macro-finance reader can understand the paper, model, notation, evidence, and doubts without
     reading chat logs or JSON ledgers.

2. **Model atlas gate**
   - The original model is reconstructed block by block before anomalies are discussed.
   - Variables, timing, units, transformations, steady-state ratios, and normalizations are defined.

3. **Equation completeness gate**
   - Every equation/block relevant to the candidate implementation is listed, sourced, and assigned
     a status: accepted, corrected candidate, branch-dependent, rejected, or blocked.

4. **Proof/citation gate**
   - Mathematical claims have propositions and proofs.
   - Empirical/data/source claims have citations, hashes, paths, page references, or code witnesses.
   - Diagnostic claims state exactly what the diagnostic does and does not prove.

5. **Alternative-world gate**
   - Surviving worlds are explicit.
   - Rejected worlds have exact rejection tests.
   - No conclusion relies on guessed author intent.

6. **Implementation gate**
   - Dynare, TFP, data, likelihood/filter, and posterior readiness are separately classified.
   - Candidate `.mod` files are included and classified when they exist.
   - Each candidate has pros, cons, assumptions, diagnostics, blocked tests, next tests, and
     forbidden claims.
   - Branch reports without `.mod` files state why no file was generated.
   - "Not implementation-ready" is not collapsed into "no `.mod` exists."

7. **Human-intervention precision gate**
   - Human decisions are precise academic decisions: page crop, sign convention, primitive
     assumption, branch choice, reduced-model approval, data policy, or runtime permission.

8. **Adversarial-review gate**
   - Independent critic review passes.
   - No unresolved critic veto remains.
   - If the critic identifies missing derivation/evidence, the chapter is not accepted.
   - At least ten logged author/critic revision-audit rounds have completed before the final
     thesis-grade claim.

9. **Build and usability gate**
   - LaTeX builds.
   - Cross-references resolve.
   - Appendices are navigable.
   - The report's main text is not a rendered log.

10. **Chapter admission gate**
    - Every substantive chapter passed the minimum chapter package.
    - No thin substantive chapter is counted as accepted scholarship.
    - Failed chapters are represented as work packages or blocked dockets, not as completed
      monograph chapters.

11. **Claude Code plan meta-review gate**
    - Claude Code reviewed the master program, Phase 9, Phase 10, thesis governance, monograph
      plan, and consistency audit.
    - Codex audited Claude's comments, patched valid concerns, and reran Claude review.
    - Claude explicitly accepted the governing plan set, or the status is
      `blocked_pending_claude_plan_acceptance`.
    - No acceptance claim is made after ten failed meta-review iterations.
    - Every counted meta-review iteration has a concrete patch or cited evidence response.
    - If acceptance is not reached, the final unresolved meta-review matrix exists.

12. **Objective-alignment gate**
    - Every Phase 9/10 work package and review-round response has `objective_class` and
      `objective_rationale`.
    - No `local_bgs_repair`-only item is executed without separate approval.
    - Work-package priority favors tool-design and research-salvage evidence over local BGS repair.

13. **Research-dossier admission gate**
    - Every substantive monograph chapter maps to an admitted or precisely blocked Phase 10a
      research dossier.
    - No final prose substitutes for missing research, derivation, citation, or evidence work.
    - The research dossier acceptance matrix exists before Phase 10 assembly.

## Author/Critic Workflow

Use a strict loop for each chapter or block:

1. **Author plan**
   - Define chapter purpose, reader prerequisites, claims, equations, witnesses, proofs, and
     implementation implications.

2. **Pre-draft critic review**
   - Critic checks whether the plan could meet thesis standard.
   - If the plan lacks evidence/proof targets, stop drafting and create research tasks.

3. **Evidence/proof work**
   - Collect page crops, citations, YAML/code witnesses, data evidence, or literature evidence.
   - Run MathDevMCP/DynareMCP/ResearchAssistant checks as appropriate.

4. **Draft chapter**
   - Write human exposition first, machine ledgers in appendices.

5. **Critic review**
   - Critic reviews as a dissertation examiner, not a copyeditor.
   - The critic must list unsupported claims, missing definitions, missing proofs, overclaims,
     unclear worlds, missing citations, and implementation risks.

6. **Revision or research loop**
   - If prose is unclear, revise prose.
   - If substance is missing, create proof/evidence task and execute it.
   - If no allowed task can close the gap, mark the chapter blocked.
   - Continue for at least ten logged author/critic rounds before any thesis-grade label can be
     considered; after ten rounds, continue until all gates pass or a true stop condition fires.

7. **Acceptance**
   - `accepted` only if all gates pass.
   - `draft_with_review_debt` is not accepted.
   - `blocked` is acceptable as an honest outcome but not as thesis completion.
   - Plan/report acceptance also requires the Claude Code meta-review gate when the execution
     reaches Phase 9/10 closure or completion-standard claims.

## Critic Review Schema

Each review must be written as structured text:

```text
chapter:
reviewer:
review_round:
reader_self_containment: pass/fail
model_atlas_completeness: pass/fail
claim_registry_alignment: pass/fail
unsupported_claims:
missing_definitions:
missing_proofs:
missing_citations:
weak_or_missing_evidence:
unclear_alternative_worlds:
implementation_overclaims:
local_optimization_flags:
required_research_tasks:
required_text_revisions:
objective_class:
objective_rationale:
veto: yes/no
acceptance_decision: accepted/revise/blocked
```

The `veto` field is binding. If `veto: yes`, `acceptance_decision` cannot be `accepted`, and the
author must create a new revision round or a precise blocked-work package.

## Claude Code Meta-Review Schema

Each Claude Code plan meta-review must be saved as structured text:

```text
meta_review_iteration:
reviewer: Claude Code
scope:
  - master program
  - Phase 9 subplan
  - Phase 10 subplan
  - thesis governance
  - monograph execution plan
  - consistency audit
completion_standard_executable: pass/fail
hard_veto_loop_enforced: pass/fail
ten_round_loop_enforced: pass/fail
thin_chapter_gate_enforced: pass/fail
phase9_handoff_sufficient: pass/fail
phase10_acceptance_gates_sufficient: pass/fail
anti_drift_controls_sufficient: pass/fail
tool_design_objective_preserved: pass/fail
unsupported_completion_paths:
missing_or_ambiguous_requirements:
local_optimization_risks:
required_plan_patches:
veto: yes/no
acceptance_decision: accepted/revise/blocked
```

Codex must write a response for each iteration:

```text
meta_review_iteration:
codex_audit_of_claude_review:
accepted_critiques:
critiques_already_satisfied_with_evidence:
plan_patches_made:
remaining_disagreements_sent_back_to_claude:
next_iteration_required: yes/no
```

## Local Optimization Detectors

The critic must flag local optimization if any of the following appear:

- the report says "improved" without proving it meets the thesis rubric;
- a chapter summarizes logs instead of teaching the model;
- an equation label is used without economic explanation;
- a `review_debt` item is treated as pass;
- LaTeX build success is used as evidence of scholarly adequacy;
- a diagnostic branch is described as a candidate implementation;
- missing proof is replaced by narrative confidence;
- the agent chooses a clean-looking artifact over a messy but honest derivation/evidence task.

## Required New Work Before Another Final Claim

Before another artifact is called final, at least these work packages must either pass or be
explicitly blocked with evidence:

1. Full original-model atlas and economic-mechanism exposition.
2. Notation, timing, unit, normalization, and measurement dictionary.
3. Equation-by-equation Appendix C.5 status table.
4. Appendix A data/measurement contract chapter.
5. Claim registry mapping every substantive statement to proof, citation, diagnostic evidence,
   conjecture, review debt, or blocked status.
6. Source-to-chapter and source-to-claim map covering paper, appendix, YAML/code, data scripts,
   public documentation, and related literature.
7. Household primitive derivation work package.
8. Real-side primitive derivation work package.
9. C.71 banking equation derivation/review package.
10. Full C.76 old-banker law derivation package.
11. C.77 branch decision package.
12. OBC/complementarity runtime-semantics package.
13. Alternative-world tree and branch-pruning dossier.
14. Dynare candidate/blocked status package.
    - This must include the full `.mod` candidate portfolio, not only a blocked-status summary.
15. TFP/likelihood/data readiness package.
16. Human-intervention checklist with precise academic decisions and decision consequences.
17. Tool-design and MCP-requirements chapter tied to observed pilot evidence.
18. Independent critic review record and author response log.
19. Ten-round author/critic loop log with all vetoes, author responses, proof/evidence work,
    gate decisions, and remaining blockers.
20. Claude Code plan meta-review loop log with up to ten iterations, Codex audit responses, plan
    patches, and final Claude acceptance or blocked status.
21. Final unresolved meta-review matrix if Claude does not accept within ten iterations.
22. Objective-class ledger for Phase 9/10 work packages and review-round responses.
23. Research dossier acceptance matrix mapping every substantive chapter to an admitted or
    precisely blocked dossier.

## Output Status Labels

Allowed final labels:

- `thesis_grade_candidate`: all gates pass and independent critic does not veto.
- `draft_with_review_debt`: readable draft, but one or more thesis gates fail.
- `blocked_thesis_dossier`: honest long-form dossier with exact blockers.
- `implementation_ready`: only if the separate Dynare/TFP/data gates pass.
- `blocked_pending_claude_plan_acceptance`: Claude Code has not accepted the governing plan set
  after available review iterations.

Forbidden labels unless all gates pass:

- `final thesis`;
- `corrected BGS model`;
- `implementation-ready report`;
- `complete annotated paper`;
- `TFP-ready reconstruction`.

## Research Corpus Integration Gate

For post-run thesis snapshots, the thesis-standard rubric includes
`research_corpus_integration_gate`.

A candidate cannot be called improved merely because it has a semantic body delta, more governance
prose, a compiled PDF, or preservation of the previous best draft. It must preserve or explicitly
supersede the best prior thesis substance and integrate named research-corpus findings into the
reader-facing chapters.

Each substantive chapter must include a `research_corpus_integration_delta` table or be referenced
by a global matrix with:

```text
source_artifact_path
finding_integrated
chapter_location
claim_status_change
reader_facing_value
remaining_blocker
```

The critic must reject progress when research artifacts remain outside the thesis chapters. If the
corpus exists but is not integrated, the artifact label is:

```text
synthesis_failure_research_corpus_not_integrated
```

## Quantitative Artifact-Disposition Thesis Gate

The thesis-standard rubric now includes
`quantitative_artifact_disposition_gate`. This gate closes the Snapshot 04
failure, where qualitative Claude acceptance masked weak quantitative dominance
over Snapshot 03.

Required files for any post-corpus thesis snapshot:

```text
research_artifact_disposition_ledger.md
disposition_fulfillment_audit.md
quantitative_substance_delta_gate.md
human_disagreement_docket.md, if Codex and Claude disagree
final_dominance_verdict.md
```

Default floors:

```text
reviewed artifacts >= 200, or all relevant artifacts if fewer than 200
integrated artifacts >= 20
visible thesis-body deltas >= 20
new math/proof/table units >= 10
new or materially strengthened propositions/negative results >= 5
```

Category floors:

```text
banking >= 5
household >= 4
real side >= 3
data/OBC/likelihood >= 3
Dynare/mod >= 2
tool design >= 2
```

The disposition ledger must state the relevant-corpus denominator and the
artifact selection method. If fewer than 200 relevant artifacts exist, the
ledger must review all relevant artifacts and provide the denominator.
Category floors are hard floors for progress-bearing snapshots. If category
floors are not met, the snapshot must be labeled
`failed_substantive_thesis_dominance_or_only_marginal_reauthorship` unless a
human PI explicitly overrides the gate in writing.

Every artifact must receive one disposition:

```text
integrate_now
reject_not_useful_this_round
defer_blocked
duplicate_or_superseded
disputed_needs_human_decision
```

Rejection, deferral, duplicate/superseded status, and dispute status require
individual reasons. Batch rejection is forbidden.

Every `integrate_now` artifact must produce a visible thesis-body delta. Valid
deltas are paragraph, displayed equation, proposition/lemma/negative result,
proof or derivation step, table, or claim-status change. Counting must not be
atomized: splitting one paragraph or one table into many tiny rows does not
create many deltas.

Claude qualitative acceptance cannot override failure of the quantitative gate.
A human PI may override only by writing an explicit decision. Without such a
decision, a failed quantitative gate requires:

```text
failed_substantive_thesis_dominance_or_only_marginal_reauthorship
```

`final_dominance_verdict.md` is mandatory. It must state:

```text
quantitative_gate_verdict
corpus_integration_verdict
objective_output_contract_verdict
human_override_status
final_label
blocking_rationale
next_required_action
```

Missing `final_dominance_verdict.md` blocks progress-bearing synthesis.
