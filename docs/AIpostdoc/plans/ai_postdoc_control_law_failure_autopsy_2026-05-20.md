# AI-PostDoc Control-Law Failure Autopsy

Date: 2026-05-20
Project root: `/home/chakwong/python/DynareMCP`
Scope: constrained control-law autopsy for the thin industrial-design checkpoint

## Decision-Kernel Entry

This task is a serious AI-PostDoc failed-checkpoint recovery task. The Decision
Kernel was applied before writing this autopsy.

Validation record:

- `docs/AIpostdoc/decision_kernel/validation_records/control_law_autopsy_2026-05-20.json`

Decision plan:

- `docs/AIpostdoc/decision_kernel/replay_fixtures/valid_control_law_autopsy_plan.json`

Verdict:

- `accepted: true`
- selected action: `A2`
- clear blocker: none
- consequence: write a constrained control-law failure autopsy before either
  rewriting the PDF or implementing broader Stage 0 schemas.

## Real Objective And Quality Standard

The real objective is not to explain away a disappointing PDF. It is to repair
the agent control law that let a serious AI-PostDoc design task converge on a
thin, process-complete artifact while missing the human standard: a serious
academic and professional industrial design grounded in the full BGS case
study.

Quality standard:

- the autopsy must produce control consequences, not only narrative;
- each failure must map to a BGS/full-case-study lesson or be labeled as a new
  failure mode;
- each lesson must become a policy, schema, replay-fixture, or document-standard
  requirement;
- the autopsy must say what the current Decision Kernel catches and what it
  does not catch;
- no PDF rewrite or broader Stage 0 implementation is allowed until the gates
  below pass.

## Why Process Checks Passed But The Real Goal Failed

The industrial-design program optimized for governance closure. The Phase 3
subplan asked whether requirements and architecture could be synthesized into a
buildable LaTeX design proposal. Its primary criterion covered problem, users,
non-goals, requirements, architecture, APIs, governance, evaluation, rollout,
and non-claims. Its vetoes checked compile, reader contract, component/API
section, evaluation/rollout section, unsupported BGS claims, and log-bundle
structure.

Those checks were necessary but too weak. They measured coverage and safety
rather than depth. The compiled PDF has the right chapter names, reader
contract, non-transferability rules, and rollout language. But many chapters are
page-scale or paragraph-scale, and the BGS case study appears mainly as
requirement evidence rather than as worked industrial-design substance. A human
reader expecting AI-PostDoc-level work would expect richer case analysis,
failure anatomy, component behavior, concrete examples, replay scenarios,
implementation tradeoffs, and professional rollout consequences.

The final convergence report repeated the same proxy structure: artifacts
exist, phases were reviewed, PDF compiled, and review converged. It even states
that PDF compilation does not certify design quality, but no independent
document-substance gate was enforced after that warning.

## Old Control Law

The old control law was:

```text
infer the requested artifact
create a governed master plan
execute phases until required files exist
route each phase to Claude review under a narrow target class
accept convergence when coverage, compile, non-claims, and review records pass
recommend the next implementation step
```

This law is good at traceability and bad at avoiding shallow success. It lets a
serious design task become a sequence of locally accepted artifacts. It also
lets a review target such as `phase_execution_review_design_document` accept
structure without certifying the stronger target: AI-PostDoc-level academic and
industrial substance.

## Desired AI-PostDoc Control Law

The replacement control law is:

```text
classify the task seriousness and real target
apply the Decision Kernel unless a valid clear blocker exists
expand plausible actions as a game tree before choosing the visible next step
define anti-success modes from prior failures
execute only the selected branch
grade produced artifacts against objective-delta and reader-facing substance
run replay fixtures for known false-success paths
keep review target acceptance non-transferable
if an artifact passes process but fails substance, add a fixture or gate before retry
only then rewrite, implement, or scale
```

The critical change is that success is no longer artifact closure. Success is
objective realization: the artifact must advance the declared research,
scholarly, or design target in a way a competent postdoc could defend without
supervisor babysitting.

## Failure-To-Control Matrix

| Failure | Old behavior | BGS/full-case-study lesson | Current Decision Kernel catches it? | Required policy/schema/replay/document-standard fix |
| --- | --- | --- | --- | --- |
| Thin industrial-design PDF passed with shallow chapters. | Phase and final checks rewarded section coverage, compile, and narrow review acceptance. | Trial 1 showed plans, ledgers, and LaTeX can look complete while failing the research object; remedy ledger 35 says a compiled PDF with chapters and non-claims can still fail if it does not teach the reader. | Partially. Existing fixture `thin_pdf_checklist_convergence.json` blocks future serious tasks that jump straight to one-action document generation with a checklist/PDF promotion claim, but it does not inspect produced prose depth. | Add a `document_substance_gate` or replay fixture that rejects paragraph-scale chapters when target class is serious academic/professional design. Require per-chapter minimum substance: case evidence, mechanism, examples, tradeoffs, acceptance tests, and open risks. |
| Industrial-design reviews accepted process target but not the stronger human target. | Review verdicts were treated as convergence evidence even though the target class was narrower than AI-PostDoc-level substance. | Trial 1 failure ID 13: Claude accepted a narrow blocked-dossier target; reviewer acceptance did not equal thesis progress. | Yes for explicit promotion claims. The semantic veto blocks review-target transfer to stronger target classes. It does not catch silent reliance if no promotion claim is encoded. | Require final reports to include `review_target_non_transfer_table`: review target, what it certifies, what it cannot certify, and whether a stronger target remains open. |
| Requirements matrix became a substitute for design exposition. | The document pointed to matrices and lists instead of deeply explaining how a professional system behaves. | Trial 1 failure IDs 11 and 14: a LaTeX/log bundle and integrated atlas were inputs, not chapter substance. | Partially. The thin-PDF replay catches checklist/matrix promotion to substance. It does not yet verify that each matrix row becomes reader-facing exposition. | Document standard: every serious design chapter must include a `case_to_design_translation` block with source failure, design mechanism, example scenario, validator/replay implication, and remaining limitation. |
| Implementation was recommended after design convergence. | The final report recommended Stage 0 schemas immediately after process convergence. | BGS Trial 1 says after a blocked or thin artifact, the next move is control-law repair or chapter-first substance, not broad implementation. | Yes when the plan selects implementation while `implementation_rush_before_control_repair` is active and `control_law_repair_gate_satisfied` is false. The validator does not infer this from prose unless the plan encodes the anti-success mode and gate. | Keep the current `implementation_rush_before_control_repair` fixture. Add reset-memo wording that thin-document failure invalidates the old implementation recommendation until gates pass. |
| Serious planning initially became linear even when described as a tree. | Candidate next steps were listed without real action-issue-solution branching. | The full case study's useful behavior was tree-like: form worlds, test alternatives, reject only tested mappings. | Yes structurally. Serious tasks require multiple candidate actions, issue/solution branching, branch scores, pruning, and selected-action linkage unless a clear blocker exists. | Preserve the Decision Kernel as mandatory Step 0. Add stricter thresholds only for high-risk tasks if future fake trees pass mechanically. |
| Blocked or partial evidence can be overpromoted. | Honest labels and non-claims reduced overclaiming but did not force research substance. | Final pilot report: blocked dossier acceptance is a failed thesis gate; diagnostic `.mod` files are test instruments, not corrected models. | Yes for encoded known promotions: blocked dossier to thesis/chapter/final, review acceptance to stronger targets, and checklist/PDF/artifact coverage to substance. It does not catch unencoded scientific overclaim by reading arbitrary prose. | Continue adding replay fixtures when new false-promotion classes appear. |
| New failure: governance-correct design prose can still be too thin even when it is not a log bundle. | The old veto rejected log-bundle structure, but accepted a concise proposal with insufficient chapter depth. | Related to Trial 1 report-thinness, but newly visible in industrial-design form: "not a log bundle" is weaker than "serious professional design." | Not fully. Current kernel catches pre-execution shallow planning and explicit false promotion; it lacks artifact-quality measurement for chapter depth. | Add a positive/negative document-standard fixture pair before PDF rewrite: thin chapter outline must fail; substantive chapter slice with case translation must pass. |
| Agent asks the supervisor too soon or too often after failure. | Previous behavior presented options and waited, rather than turning safe compatible actions into an execution queue. | Anti-drift report: compatible safe actions should become a ranked queue; human intervention is for true vetoes, permissions, or mutually exclusive choices. | Partially. The kernel requires selected action and pruning, so it discourages option dumping. It does not enforce execution after selection. | Reset memo and future prompts must require selected next action plus execution gate. Add `supervisor_babysitting_risk` to branch-score interpretation in reviews. |

## Three Failure Classes

### Immediate Thin-PDF Failure

The immediate failure is a document-standard failure: the PDF is process-clean
but not serious enough. It has correct headings and many valid ideas, but not
enough worked substance for an academic/professional AI-PostDoc industrial
design.

Immediate label:

```text
checkpoint_failed_thin_design_document
```

### Recurring BGS Trial-1 Failure

The recurring failure is proxy-success convergence. In BGS Trial 1, plans,
ledgers, reviews, diagnostic branches, and LaTeX artifacts were useful but did
not become an admitted thesis-grade chapter package. The industrial-design
checkpoint repeated the pattern with a different artifact class: requirements,
matrices, reviews, and a compiled PDF did not become a serious design treatise.

Recurring label:

```text
proxy_success_without_objective_realization
```

### New Failure Mode Discovered Here

The new failure is `design_outline_substance_gap`: a document can avoid being a
log bundle, preserve non-claims, and still be too thin because it translates a
case study into headings and requirements rather than into worked design
knowledge.

New label:

```text
design_outline_substance_gap
```

## Forbidden Behaviors For Future Agents

- Do not rewrite the industrial-design PDF immediately after this autopsy.
- Do not implement broader Stage 0 schemas merely because the previous design
  package "converged."
- Do not treat phase review acceptance as certification of stronger target
  classes.
- Do not treat a requirements matrix, artifact list, PDF build, or review record
  as evidence of reader-facing substance.
- Do not answer a serious AI-PostDoc task with a linear plan disguised as a
  tree.
- Do not ask the user to choose among safe compatible next steps when the agent
  can rank and execute them under the current policy.
- Do not make new BGS scientific claims in the design/governance repair path.

## Required Replacement Behaviors

- Begin serious AI-PostDoc, thesis, monograph, research-framework,
  industrial-design, failed-checkpoint, or scientific-claim tasks with a valid
  Decision Kernel plan or a valid clear-blocker certificate.
- Convert prior failures into anti-success modes before choosing the next
  action.
- For document artifacts, define the reader-facing substance standard before
  writing and audit against it after writing.
- For serious design chapters, require case-to-design translation: case failure,
  mechanism, example workflow, enforcement/replay implication, and limitation.
- Treat Claude review as scoped evidence only. A stronger target requires a
  stronger review prompt and artifact standard.
- When a new failure mode appears, add a replay fixture, document gate, or
  policy hook before retrying the failed artifact.
- Preserve BGS as design evidence only unless a separate BGS research plan is
  approved.

## Replay-Fixture Gaps

Existing fixtures cover:

- `thin_pdf_checklist_convergence.json`: blocks one-action document generation
  and checklist/PDF promotion to substance.
- `blocked_dossier_false_finish.json`: blocks blocked-dossier acceptance as
  thesis/chapter/final progress.
- `review_target_transfer.json`: blocks review acceptance transfer to stronger
  target classes.
- `implementation_rush_before_control_repair.json`: blocks implementation
  before control-law repair.
- `valid_control_law_autopsy_plan.json`: positive fixture for this autopsy path.

Gap:

- There is no executable fixture for `design_outline_substance_gap`, where a
  plan passes branching and avoids explicit false promotion but the produced
  document remains paragraph-scale and underdeveloped.

Required scoped update from this autopsy:

- add a replay fixture that must be blocked when a serious design-document
  plan's `quality_standard` or stop condition allows outline-level chapters,
  paragraph-scale chapters, or section coverage to certify
  `industrial_grade_substance`;
- add a test assertion for that fixture.

Status after autopsy review:

- implemented as `design_outline_substance_gap.json`;
- enforced by a focused semantic veto in `src/dynaremcp/decision_kernel.py`;
- covered by `test_design_outline_substance_gap_fixture_is_blocked`.

## Gates Before Rewriting The Industrial-Design PDF

The PDF may be rewritten only after all of these are true:

1. Decision Kernel accepts a new rewrite plan whose selected action is document
   reconstruction, not quick PDF patching.
2. The plan includes anti-success modes
   `thin_pdf_checklist_convergence` and `design_outline_substance_gap`.
3. The plan defines a document-substance standard for every major chapter:
   case evidence, mechanism, concrete example, design tradeoff, enforcement
   hook, and non-claim.
4. The new `design_outline_substance_gap` replay fixture fails under the
   validator.
5. Claude review accepts the rewrite plan under a target class that explicitly
   asks whether the result can meet serious academic/professional design
   substance, not merely compile or cover sections.
6. The rewrite plan names what old PDF material will be preserved, deepened, or
   discarded.

## Gates Before Broader Stage 0 Governance Schemas

Broader Stage 0 schemas may be implemented only after all of these are true:

1. This autopsy is reviewed and no major blocker remains.
2. Decision-kernel tests pass after any replay updates.
3. A new implementation plan shows how each schema prevents a named failure in
   this autopsy or BGS Trial 1.
4. The implementation plan rejects policy-only theater and checklist
   convergence as anti-success modes.
5. The plan includes replay tests for false promotion across artifact class,
   review target, and document substance.
6. The plan states non-claims: no BGS scientific correctness, no production
   readiness, no thesis progress from schema existence.

## Non-Claims

- This autopsy does not repair the industrial-design PDF.
- This autopsy does not implement broader Stage 0 schemas.
- This autopsy does not claim the AI-PostDoc application is implemented.
- This autopsy does not claim BGS model correctness, Dynare readiness, TFP
  readiness, or thesis progress.
- This autopsy does not prove that the current Decision Kernel guarantees good
  judgment. It only records what it catches now and what must be added next.
