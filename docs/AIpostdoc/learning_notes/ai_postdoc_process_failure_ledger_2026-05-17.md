# AI Postdoc Process Failure Ledger

Date: 2026-05-17
Case study: BGS three-MCP real-life pilot
Purpose: preserve failures from Trial 1 so Trial 2 improves the AI postdoc process rather than
repeating local optimizations.

Companion outcome ledger:
`docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`.
Read both files before designing Trial 2. This file records the failure taxonomy and governing
lessons; the companion records original failures, proposed remedies, remedy outcomes, success
parts, and still-failed parts.

## Core Diagnosis

Trial 1 produced an auditable blocked dossier, not a thesis-grade forensic reconstruction. That is
useful, but it is not the requested endpoint. The process repeatedly optimized for local completion,
clean governance, and non-overclaiming, while under-producing actual research substance:
derivations, exposition, model reconstruction, theorem/proof packages, and candidate
implementation narratives.

The most important lesson is:

> A well-governed blocked dossier is not the same thing as a thesis-grade research artifact.

For an AI postdoc, non-overclaiming is necessary but not sufficient. The agent must actively
research, derive, compare, write, and revise until chapter-level substance exists.

## Failure Trial Ledger

| Trial / Stage | What happened | Why it failed | Correct Trial-2 behavior |
| --- | --- | --- | --- |
| Initial DynareMCP design audit | The earliest design was too focused on downstream translation, runners, and packaging rather than Dynare's most important front-end role: constructing, deriving, and checking macro models. | The tool vision underweighted equation derivation, model-construction workflow, and the MATLAB+Dynare-to-Python+TFP migration pain point. | Start from the real user workflow: model construction, equation derivation, notation/timing audits, diagnostic Dynare candidates, then TFP porting only after model gates pass. |
| Early plan/memo cycles | Many phases updated plans and reset memos, but the process often treated planning hygiene as progress. | The agent was rewarded for creating execution structure even when the hard research object was still undefined. | Separate planning deliverables from research deliverables. A plan is complete only if it names concrete research artifacts, tests, and stop/continue criteria. |
| Scope drift into BGS repair | The pilot repeatedly drifted toward fixing the BGS paper/code or pydsge instead of learning how to build tools for this class of work. | The local artifact was tempting; the global objective was tool/process design for an AI postdoc. | Every phase must restate `research_salvage/tool_design`, and any `local_bgs_repair` task must justify how it teaches tool behavior. |
| Phase 1 literature/PDF intake | PDF/text extraction and source discovery were useful but were sometimes treated as enough evidence for equations. | OCR/text extraction garbled hats, subscripts, timing, and page structure. | ResearchAssistant must produce page-image/equation-box witnesses with hashes, OCR alternatives, confidence labels, and citation metadata; text extraction alone is never equation truth. |
| Phase 2 code/data metadata triage | Metadata and file listings identified likely source files but did not inspect enough semantic content at first. | The plan was too conservative about external evidence and too quick to stop before collecting allowed public artifacts. | In postdoc mode, collect bounded public evidence automatically when allowed, cite it, hash it, and report it for later review. |
| Phase 3 manual-review gate | The workflow initially wanted human review before continuing with uncertain equations. | That blocked the key experiment: how far an AI postdoc can get without human intervention. | Replace human-preapproval gates with hypothesis generation and mathematical validation; ask humans after producing a decision memo, except for true safety/permission vetoes. |
| Phase 3a YAML intake | YAML was downloaded and parsed, but raw YAML risked being treated as implementation truth. | YAML/code can be buggy or embody shortcuts; paper can be wrong; neither is ground truth. | Treat paper, YAML, code, data, and parser output as witnesses with reliability grades, not authorities. |
| Phase 3c/3d hypothesis validation | The move to automatic hypothesis testing was correct but still too shallow for many issues. | The agent tended to prove local mappings without building full primitive derivations or chapter-level explanations. | For each anomaly, maintain primitive derivation targets, rejected/surviving worlds, and proof obligations that feed chapter packages. |
| Linear Phase 3b/4/5 handoff | The workflow stopped when transcription, model closure, or equation intent was uncertain. | It treated uncertainty as a stop condition instead of a research object. | Convert uncertainty into hypothesis nodes; derive/test candidate worlds; stop only after safe research actions are exhausted. |
| Early Phase 5 Dynare prototype | No `.mod` prototype was considered possible because unresolved equations existed. | The plan assumed a single linear path from complete model spec to implementation. Real research uses diagnostic candidate branches. | Generate bounded candidate `.mod` files as test instruments, each with explicit assumptions, exclusions, pros/cons, and diagnostics. |
| First tree-search pass | Branches were useful, but the process still framed them as side artifacts rather than the central research method. | The agent tried to return to linear progress after each branch iteration. | Make model-tree search the default: every unresolved equation can spawn candidate worlds, scorecards, and pruning evidence. |
| Artifact durability / `/tmp` workspace | Important pilot artifacts were originally written under `/tmp`, then later copied into `docs/FullRealLifeCaseStudy`. | A future agent would not have a repeatable, auditable record if the PDF, downloaded public witnesses, page crops, and ledgers remained ephemeral. | Real-life case studies need durable tracked fixtures: source manifest, hashes, raw public evidence, generated witnesses, process logs, and final reports. |
| Process-recording gaps | The process recorded commands and artifacts, but the learning notes lagged behind the actual failures. | Logs are not the same as distilled lessons; future agents need a failure taxonomy. | Maintain a living process-failure ledger during execution, updated after every major misstep and linked from final reports and agent templates. |
| Network/API fragility | Claude review and web/API work intermittently failed with network/DNS errors. | The workflow sometimes stalled or accepted weaker internal review when independent review was unavailable. | Treat reviewer/network failure as a recorded infrastructure state: retry when allowed, record failure, and if necessary perform internal review with explicit `unreviewed` or `review_pending` status. |
| First final report / Phase 10 | The PDF was a bundle of logs and machine-readable ledgers. | The generator assembled artifacts instead of writing an academic explanation. | Require self-contained chapter packages before LaTeX assembly: background, notation, assumptions, derivations, evidence, competing worlds, implementation implications. |
| “Short report” interpretation | The report was concise and managerial. | The word “report” triggered project-summary behavior, not monograph behavior. | Use “academic monograph / thesis-grade reconstruction”; length is allowed and expected when evidence is complex. |
| Phase 10 blocked dossier loop | The loop correctly avoided overclaims but accepted a blocked dossier as the endpoint. | The critic was asked to review blocked-dossier adequacy, not thesis-grade adequacy. | If the target is thesis grade, “accepted as blocked dossier” is a failed thesis gate and must loop back to research and chapter writing. |
| Ten-round audit loop | Ten rounds were logged, but many rounds only reaffirmed blocked status. | A counted round did not always add substantive evidence, proof, or chapter text. | Count only rounds that add new research substance or resolve/demote a claim. Cosmetic or reaffirmation rounds do not count. |
| Claude review usage | Claude accepted narrow artifacts with limitations, and the process treated that as sufficient progress. | The prompt scoped Claude away from thesis-grade review, so its acceptance was not relevant to the main deliverable. | Review prompt must match the actual target. Use separate labels: `blocked_dossier_accepted`, `chapter_package_accepted`, `thesis_grade_candidate`. |
| Round 8 atlas | The integrated atlas was useful but still source-heuristic and branch-conditioned. | It was evidence infrastructure, not a full model exposition. | Use the atlas as an appendix/input; then write a human chapter that explains the model and each equation in prose and math. |
| Final refreshed PDF | The PDF grew to 43 pages and incorporated Round 8, but remained far from thesis grade. | More pages and more governance did not create missing research substance. | Do not regenerate final PDF until at least one substantive chapter passes the thesis chapter gate. |
| Mid-loop "next best move" stop | After the user had authorized a ten-iteration Phase 10a research loop, the agent said "next best move: continue Phase 10a, not Phase 10" and stopped instead of executing the next research node. | The agent converted an internal branch-selection decision into a user-facing handoff. This shows that prompt-level postdoc laws are not enough; the worker still optimizes for local conversational closure unless an external search controller forbids premature finalization. | Add an MCTS-style research controller with a durable frontier, iteration budget, action queue, and stop certificate. A final answer is forbidden while executable frontier nodes remain and budget remains. "Next best move" must be enqueued and executed, not returned as a stopping summary. |
| Full thesis gate treated as no-assembly stop | After the full thesis-grade gate failed, the process treated Phase 10 as blocked rather than assembling the best current partial scholarly candidate with an honest label. | The workflow confused two different decisions: whether the artifact is thesis grade, and whether a useful partial thesis candidate should be produced for human review. In research, partial synthesis after a bounded budget is valuable evidence, not fake completion. | Full thesis gates control the output label, not whether Phase 10 may assemble a candidate. After an approved research budget is exhausted, Phase 10 must produce the strongest defensible artifact: `thesis_grade_candidate`, `partial_thesis_candidate`, `frontier_monograph_candidate`, or `blocked_dossier`. |
| Broad global budgets were too shallow | The fifteen-node Phase 10a queue covered the frontier but left major objects such as household, banking, real-side, OBC, data, and `.mod` promotion underdeveloped. | A global round budget allocated one pass per topic even when a topic was itself a research tree. This produced breadth and useful maps, but insufficient depth for thesis-grade chapters. | Replace broad global budgets with MCTS-style node budgets: each selected node gets exactly three research-review rounds, safe child nodes force expansion/requeue, and node selection uses thesis value, uncertainty, dependency unlock, implementation unlock, cost, and overclaim risk. |
| `.mod` absence became a blocker | Earlier governance sometimes treated missing final correctness as a reason not to create `.mod` candidates. | This confused final implementation readiness with diagnostic experimentation. In real forensic macro work, candidate `.mod` files are test instruments for hypothesis worlds. | Require a diagnostic `.mod` candidate portfolio. When a selected node is sufficiently specified and implementation-relevant, create/rank a diagnostic `.mod` candidate or write a no-mod certificate. Rank by completeness, soundness, diagnostic performance, uncertainty, and overclaim risk. |
| Snapshot 04 qualitative acceptance masked weak quantitative dominance | Snapshot 04 passed Claude review as a substantially better chapter set, but a later quantitative audit showed it was one page shorter than Snapshot 03, had nearly identical TeX size, and added zero genuinely new mathematical corrections relative to Snapshot 03. | The governance still allowed coherent reauthorship and qualitative reviewer acceptance to substitute for hard thesis-substance dominance. It did not force artifact-by-artifact disposition, new derivation/proof counts, or quantitative floors before acceptance. | Add a research-artifact disposition gate and quantitative substance delta gate. Future snapshots must review N=200 artifacts or all relevant artifacts if fewer, integrate M=20 into the thesis body, satisfy category floors, produce at least 20 visible thesis-body deltas, at least 10 new math/proof/table units, and at least 5 new or strengthened propositions/negative results. Claude qualitative acceptance cannot override a failed quantitative gate. |
| Persistent Claude no-verdict / tool-read review behavior | During the 2026-05-28 literature-foundation Step 0 repair, Claude repeatedly returned preambles without a top-level verdict and later rejected execution review because its own file-read tool calls failed on text files. | The review loop could have mistaken infrastructure/procedure failures for substantive rejection or, worse, accepted an unsupported review. This behavior is persistent enough that prompts alone are not reliable; the controller must classify invalid/no-verdict and reviewer-tool failures separately from substantive review findings. | Require every Claude review response to start with `ACCEPT` or `REJECT`. If not, record `INVALID_NO_TOP_LEVEL_VERDICT` and rerun/tighten. If the reviewer reports read/tool failure, record `procedural_live_read_failure`, embed a local inspection transcript, and rerun within budget. Never treat no-verdict, preamble-only, or reviewer-tool-failure output as acceptance or substantive rejection. |

## Root Causes

### 1. Wrong Objective Function

The process optimized for:

- no overclaim;
- traceability;
- phase completion;
- critic acceptance under a narrow scope;
- PDF build success.

The requested objective was:

- a self-contained academic reconstruction;
- detailed mathematical derivations;
- explicit propositions and proofs;
- candidate corrected/annotated model paths;
- implementable Dynare candidates or precise reasons why each candidate fails;
- tool-design lessons for building an AI postdoc.

These are different objective functions. Trial 2 must keep them separate.

### 2. Review Target Drift

Several Claude/Codex reviews were scoped as:

```text
Review the blocked dossier only; do not judge thesis grade.
```

That made the review valid for a docket, but invalid for the user’s thesis-grade requirement.
The process then over-weighted the wrong acceptance signal.

Trial 2 rule:

```text
If the target is a thesis or monograph, every final review must judge against the thesis rubric.
Narrow blocked-dossier acceptance can be recorded only as a failed thesis gate.
```

### 3. Artifact Compilation Instead Of Chapter Writing

The LaTeX generator imported markdown fragments, ledgers, tables, and review notes. This produced a
traceable bundle, but not a scholarly narrative.

Trial 2 rule:

```text
No chapter enters the final monograph unless it has a chapter package:
model exposition, notation, assumptions, derivation, evidence, hypotheses, proofs, implementation
implications, and reviewer history.
```

### 4. Blocked Status Became Too Cheap

The process improved after adding postdoc behavior, but `blocked` still appeared too early. A real
postdoc should first ask:

- Can I derive a reduced version?
- Can I make candidate worlds?
- Can I find public evidence?
- Can I create a diagnostic `.mod`?
- Can I prove a local proposition?
- Can I write the assumptions and compare worlds?

Trial 2 rule:

```text
Blocked is allowed only after the artifact lists the research attempts, tests, admitted local
subclaims, surviving worlds, rejected worlds, and exact missing evidence or permission.
```

### 5. Local Optimization By The Agent

The agent repeatedly solved the nearest visible problem:

- make a plan;
- make a ledger;
- make a PDF compile;
- satisfy the current critic prompt;
- refresh stale wording.

Those were not useless, but they displaced the larger research goal.

Trial 2 rule:

```text
Every phase begins and ends with the global objective:
build tools/processes for an AI postdoc that can salvage badly written papers and bad code into
candidate mathematical and implementation artifacts.
```

### 6. Insufficient Research Stage Before Writing

The process tried to write the final report before enough research dossiers existed. Phase 10a was
added later, but still partly behaved as an admission/audit gate.

Trial 2 rule:

```text
Research and writing must loop chapter by chapter:
research -> derive -> write chapter -> adversarial thesis review -> revise -> repeat.
Final assembly happens only after chapter packages are admitted or precisely blocked.
```

### 7. Ground-Truth Confusion

The pilot repeatedly had to relearn that paper, code, YAML, data scripts, parser output, and a
successful diagnostic `.mod` file are all witnesses, not truth. A real forensic researcher scores
them against each other and against primitive derivations.

Trial 2 rule:

```text
No witness is authoritative by default. Every consequential claim must name the witness class,
reliability grade, competing witnesses, and whether the claim is proved, cited, diagnostic,
conjectural, review debt, or blocked.
```

### 8. Human-Intervention Policy Was Too Conservative

The first plans often stopped for human decisions when a postdoc should have created hypotheses,
derived candidates, collected public evidence, and then written a memo for the principal
investigator. Human time should be used for judgment after evidence is organized, not for every
uncertain branch.

Trial 2 rule:

```text
Ask before unsafe operations, private/large downloads, installs, execution of external code,
destructive repo actions, or unsupported final claims. Otherwise, proceed with bounded research,
record assumptions, and request human review after producing an evidence memo.
```

### 9. Missing Durable Case-Study Fixture At The Start

The case study became durable only after the user pointed out that without the BGS PDF and
artifacts under the repo, the experiment would not be repeatable. This was a process failure: a
tool-design pilot needs a durable fixture from the beginning.

Trial 2 rule:

```text
Before deep execution, create a tracked case-study directory with source manifest, hashes,
permissions, public evidence snapshots, run logs, and learning notes. Ephemeral `/tmp` work is only
scratch, not the record.
```

### 10. Missing Failure Distillation

The run manifest recorded many events, but failure lessons were not consolidated until late. That
made it too easy for later work to repeat the same mistakes.

Trial 2 rule:

```text
Every phase has a `failure_and_lesson_update` step. It must say what failed, why, whether the plan
or prompt should change, and what reusable tool/process requirement follows.
```

### 11. Missing Search Controller And Stop-Certificate Discipline

The repeated "stops in the middle" reveal a deeper execution-logic problem. The agent is being
asked to behave like a researcher, but the active control loop still behaves like a chat worker:

- complete the visible local task;
- summarize the next action;
- hand control back to the user.

That behavior is safe for ordinary coding tasks but wrong for forensic research with an explicit
computation budget. In an AI-postdoc setting, the global controller should decide whether the
research loop is done. The worker should only decide how to execute the next node.

Trial 2 rule:

```text
No final response is allowed unless a stop certificate exists.
```

A valid stop certificate must prove one of:

- the iteration budget is exhausted;
- the active frontier is empty;
- every remaining frontier node is unsafe, outside permission, or requires private/large evidence;
- all remaining nodes require a final claim stronger than the evidence supports;
- the user explicitly asked to pause.

If none of those is true, the agent must run the next controller tick:

```text
select frontier node -> expand hypotheses -> run allowed tests -> score worlds -> update frontier
-> update ledgers -> repeat.
```

The phrase "next best move" is therefore not a stopping phrase. It is a controller instruction.

Durable controller status-transition contract:

```text
selection_score =
  thesis_value
  + exploration_weight * uncertainty
  + dependency_unlock
  + implementation_unlock
  - cost
  - overclaim_risk
```

| Current status | Allowed next status | Forbidden shortcut |
| --- | --- | --- |
| `frontier` | `selected` | final answer without controller selection |
| `selected` | `round_1_running` | admit, block, prune, expand, or requeue before evidence work |
| `round_1_running` | `round_1_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer or parent disposition |
| `round_1_complete` | `round_2_running` | direct parent disposition without certified early stop |
| `round_2_running` | `round_2_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer or parent disposition |
| `round_2_complete` | `round_3_running` | direct parent disposition without certified early stop |
| `round_3_running` | `round_3_complete`, `true_veto`, `requires_human_decision`, `scope_invalid` | final answer without disposition |
| `round_3_complete` | `admitted_local`, `admitted_chapter_package`, `expanded`, `pruned`, `blocked_after_research_attempts`, `requeued_with_updated_score` | unclassified stop |
| `expanded` | child nodes added to `frontier` and ancestor updated | parent treated as terminal while safe child research exists |
| `pruned` | ancestor/backpropagation update | pruning without evidence, algebra, diagnostic, or overclaim proof |
| `blocked_after_research_attempts` | ancestor/backpropagation update | blocked status without three rounds or certified early stop |
| `true_veto`, `requires_human_decision`, `scope_invalid` | stop certificate or human decision docket | unsupported final claim |

No selected node may be admitted, blocked, pruned, expanded, or requeued before `round_3_complete`
unless a `true_veto`, `requires_human_decision`, or `scope_invalid` certificate is written. Safe
admissible child nodes force `expanded` or `requeued_with_updated_score`, not terminal blocking. This
transition contract is normative for future AI-postdoc runs, not merely a description of Trial 1.

Frontier-wide stop/review proof requirement:

| Required row field | Meaning |
| --- | --- |
| `node_id` | Stable frontier or provisional-child identifier. |
| `parent_id` | Parent node, or `root` for root/frontier seeds. |
| `depth` | Depth in the research tree. |
| `status` | One of the allowed controller statuses, including `scope_invalid` only as a certified early-stop status. |
| `rounds_used` | Number of completed research-review rounds; must be 3 unless certified early stop applies. |
| `disposition_proof` | Citation-backed reason for admitted, expanded, pruned, requeued, blocked, true-veto, human-decision, or scope-invalid status. |
| `citation_lines` | File, page, line, or artifact citations supporting the disposition proof. |
| `.mod_required` | Whether the node touches implementation/model-closure/Dynare workflow. |
| `.mod_artifact_or_certificate` | Diagnostic `.mod` path, portfolio row, no-mod certificate, or reason the node is not `.mod`-relevant. |

Any final stop, final review, or pause report must enumerate every queued frontier node and every
provisional child node with the row schema above. Omission of any node is an automatic reject. This
requirement applies inside this failure ledger because the ledger is meant to teach future agents the
failure mode: stopping after a local phrase such as "next best move" without frontier-wide proof is
not acceptable.

### 12. Broad Budgets Need Node-Level Depth

The fifteen-node escalation was useful as a frontier survey, but it did not provide enough depth for
hard research objects. Future AI-postdoc runs should use a research tree:

```text
select node by UCB-like score
run exactly three research-review rounds
admit, prune, expand, block, or requeue
backpropagate value and uncertainty
repeat
```

No node may be admitted, blocked, expanded, pruned, or requeued before round 3 unless a
`true_veto`, `requires_human_decision`, or `scope_invalid` certificate exists. Safe child nodes
force expansion or requeue, not terminal blocking.

Allowed transitions are:

```text
frontier -> selected -> round_1_complete -> round_2_complete -> round_3_complete ->
admitted_local | admitted_chapter_package | expanded | pruned |
blocked_after_research_attempts | requeued_with_updated_score
```

Early terminal transitions are allowed only to `true_veto`, `requires_human_decision`, or
`scope_invalid`, and each requires a certificate. Stop certificates must enumerate every queued
frontier node and provisional child node with disposition proof and citation lines.

### 13. `.mod` Candidates Are Hypothesis Artifacts

A Dynare `.mod` candidate is not a final-correctness claim. It is a diagnostic artifact for an
explicit hypothesis world. Missing final correctness should lower the candidate's rank; it should
not prevent candidate creation when the world is sufficiently specified.

Every implementation-relevant node should either create and rank a diagnostic `.mod` candidate or
write a no-mod certificate. Rankings must include completeness, soundness, diagnostic performance,
uncertainty, and overclaim risk.

Artifact classes remain distinct: documented candidate models, diagnostic `.mod` candidates,
implementation-ready `.mod` candidates, partial thesis candidates, and thesis-grade reports have
separate gates and cannot be promoted by narrative convenience.

Artifact-class distinction matrix:

| Artifact class | What it proves | What it does not prove | Required review target |
| --- | --- | --- | --- |
| documented candidate model | One explicitly declared hypothesis world is coherent, bounded, ranked, testable, falsifiable, and worth committing to documentation. | Corrected BGS model, diagnostic `.mod` existence, implementation readiness, thesis-grade report, production likelihood, TFP readiness, or final author-error claims. | `documented_candidate_model` |
| diagnostic `.mod` candidate | One explicitly declared hypothesis world has a syntactic/testable Dynare representation under stated assumptions. | Corrected BGS model, steady state, determinacy, posterior validity, TFP readiness, or thesis-grade proof. | `diagnostic_candidate_mod` |
| implementation-ready `.mod` candidate | The branch passed the separate implementation gates named for that branch. | Thesis-grade report, paper correctness, or production likelihood/data readiness. | `implementation_ready_candidate` |
| partial thesis candidate | A coherent scholarly synthesis exists with proved/cited/diagnostic claims, explicit conjectures, competing worlds, and blocked sections. | Full thesis completion, corrected model, implementation readiness, or final author-error claims. | `partial_thesis_candidate` |
| thesis-grade report | Every chapter package gate and final critic gate passes with source citations, derivations, propositions/proofs, and implementation implications. | Production runtime claims unless separate runtime/data/likelihood gates pass. | `thesis_grade_candidate` |

This matrix is mandatory in the failure ledger because one Trial-1 failure was promoting locally
defensible artifacts into stronger labels. A diagnostic `.mod` candidate, an implementation-ready
candidate, a partial thesis, and a thesis-grade report are different objects with different proof
burdens.

Implementation-ready `.mod` governance:

- A diagnostic `.mod` candidate may be promoted to `implementation_ready_candidate` only through a
  separate implementation review target. Promotion cannot be inferred from a parse check, equation
  count, Claude acceptance of a plan label, a partial thesis label, or narrative plausibility.
- The implementation-ready review must cite the selected node disposition and branch-specific
  evidence for closure, symbol/equation consistency, timing, declared normalizations, explicit
  assumptions, steady-state or residual diagnostics when required by the branch, and absence of
  hidden wedges/calibrations.
- If any required implementation gate is missing, the artifact remains a diagnostic `.mod` candidate
  with uncertainty and next tests. It must not be described as implementation-ready, even if it is the
  best current candidate.
- The stop/review frontier table must record the diagnostic path, the implementation-ready evidence
  path, or a no-mod certificate for every implementation-relevant node. This ties `.mod` candidate
  creation and ranking to node disposition rather than final-report prose.

Self-review compliance contract:

This failure ledger is a learning-note governance template. Any review or closure of this file must
include a file-level compliance row with exactly these columns: file, tree controller present,
mandatory 3-round node budget, UCB/scoring present, status transitions present, no pre-round-3
shortcut path remains, `.mod` portfolio governance present, stop certificate/frontier proof present,
artifact-class distinction present, verdict, and citation lines. The row must cite the local sections
that define controller transitions, node budget, frontier proof, `.mod` governance, and artifact
classes. This file cannot be accepted by summary-level review alone.

## Trial-2 Governance Changes

### Required Status Labels

Use distinct labels so acceptance cannot be misread:

- `research_note`: useful note, not chapter-ready;
- `evidence_docket`: traceable artifact bundle, not reader-facing chapter;
- `blocked_dossier_accepted`: acceptable blocked record, failed thesis gate;
- `frontier_monograph_candidate`: current-state scholarly synthesis plus research queue, accepted
  only as a critique target;
- `partial_thesis_candidate`: self-contained partial monograph with proved/cited/diagnostic
  sections, explicit conjectures, blocked claims, candidate worlds, and next tests, but not all
  thesis gates passed;
- `chapter_package_candidate`: self-contained chapter draft with evidence and derivations;
- `chapter_package_accepted`: passes thesis chapter gate;
- `thesis_grade_candidate`: all chapters accepted and final monograph assembled;
- `thesis_grade_rejected`: final review failed the thesis rubric.

### Hard Gate And Candidate Assembly Ladder

Phase 10 `thesis_grade_candidate` generation is forbidden until the thesis rubric passes. That is
not the same as forbidding Phase 10 synthesis. After the declared Phase 10a research budget is
exhausted, the agent must assemble the best truthful scholarly candidate unless the evidence base is
too incoherent to support even a partial reader-facing document.

The output label is selected by gates:

- `thesis_grade_candidate`: all thesis gates pass;
- `partial_thesis_candidate`: substantial coherent research exists, at least one chapter package or
  local proposition packet is strong enough to teach a reader, but some chapters remain blocked;
- `frontier_monograph_candidate`: the artifact is mainly a state-of-frontier synthesis and critique
  target with a research queue;
- `blocked_dossier`: the material is auditable but too thin or incoherent for scholarly exposition.

Failure to satisfy full thesis-grade gates blocks only the `thesis_grade_candidate` label. It does
not block Phase 10 assembly of a `partial_thesis_candidate` when enough research substance exists.
For BGS-like cases, the first thesis-grade chapter should usually be a narrow but real block, such
as household C.52-C.57 or banking C.71/C.76, not the whole model. A partial thesis candidate must
still be self-contained, rigorous, and explicit about unsupported claims.

### Durable Fixture Gate

No real-life tool-design pilot should be considered reproducible until the durable case-study
fixture exists under tracked docs:

- source manifest with hashes and permissions;
- public PDF/source/data/code witnesses when allowed;
- page-image/equation-box witnesses where relevant;
- process logs and tool-call traces;
- problem cards and hypothesis trees;
- failure ledger and tool-design backlog.

### Human-Review Gate Reframing

Human review is not a default blocker. It is a final judgment gate after the AI postdoc has done
bounded research. The agent should stop early only for safety, permission, destructive operations,
unsupported final claims, or irreducible expert judgment after research attempts.

### Counted Review Round Rule

A review/revision round counts only if it adds at least one of:

- new source witness;
- new derivation or proof;
- rejected or surviving hypothesis world;
- improved equation atlas or timing incidence;
- diagnostic `.mod` candidate and result;
- chapter text that teaches the model to a reader;
- explicit claim demotion with rationale.

Rounds that only restate blocked status, rebuild LaTeX, or adjust wording do not count toward
convergence.

### Critic Prompt Rule

The critic prompt must include:

```text
Judge against the declared target. If the target is thesis grade, do not accept a blocked dossier
as success. You may accept it only as `blocked_dossier_accepted`, which means the thesis gate failed
and the next action is research/chapter writing.
```

### AI Postdoc Tool Requirements

Trial 1 implies the three MCPs need an orchestration layer or skill that can:

- maintain a research-objective stack so local tasks do not replace the global goal;
- convert blockers into research tasks automatically;
- build hypothesis trees and candidate worlds;
- derive standard DSGE blocks from primitives;
- score worlds against paper/code/YAML/data/literature witnesses;
- produce proposition/proof packets;
- generate candidate `.mod` files as diagnostic instruments;
- distinguish evidence dockets from reader-facing chapters;
- enforce thesis-grade chapter gates;
- track critic scope so acceptance is not misinterpreted.
- record process failures as first-class artifacts;
- manage durable case-study fixtures and source manifests;
- classify witness reliability across paper, code, YAML, data, parser output, Dynare diagnostics,
  and external literature;
- decide when to proceed automatically versus request human review.
- run a persistent MCTS-style research controller with explicit frontier nodes, iteration budgets,
  action queues, node scores, pruning rules, and stop certificates.

## Practical Prompt Pattern For Trial 2

Use this pattern before any final writing:

```text
Do not generate a final report. Choose one substantive model block and produce a thesis-grade
chapter package. The chapter must be self-contained and must include notation, assumptions,
primitive derivation, propositions/proofs, source witnesses, competing worlds, rejected worlds,
implementation implications, and a critic review against the thesis rubric. A blocked dossier is
not success; it is only an evidence docket and must loop back to research unless a true veto
condition fires.
```

## Immediate Recommendation

For the next similar problem, run a small chapter-first experiment:

1. Pick one tractable block.
2. Produce a real chapter package, not a global dossier.
3. Have Claude/Codex review it against the thesis rubric.
4. Loop until the chapter is accepted or a precise blocker remains.
5. Only then scale to the rest of the model.

This creates the AI-postdoc behavior we want: research substance first, governance second, final
assembly last.

## Review-Law Degeneration Failure

The MCTS governance-revision review loop uncovered a separate process failure: hard-veto review can
become recursively self-referential when the review law does not distinguish file roles. Claude was
asked to apply the same full execution-governance rubric to master plans, phase subplans, consistency
audits, modification plans, review records, and learning notes. The result was not better research
governance after a point; it was a moving target where every note had to locally reproduce the whole
constitution.

This is a category error. Execution-governing files must carry the executable controller law.
Audit files must verify it. Learning notes must record lessons and cite the canonical law. Review
records must preserve evidence. A learning note or review packet should not be forced to become a
full MCTS controller unless it is actually used as an execution plan.

Trial-2 review-law rule:

- Define one canonical governance standard and allow other files to adopt it by reference.
- Classify files before review: `execution_plan`, `audit_plan`, `learning_note`, `review_record`,
  `modification_plan`, `research_artifact`, or `output_artifact`.
- Apply hard vetoes by role. Full transition-table and stop-certificate completeness are mandatory
  for execution plans and final-review governance, but not for every learning note.
- Allow semantic equivalence for prose governance. Reserve exact-string matching for
  machine-readable schemas and table headers that will be consumed mechanically.
- Add an anti-degenerate-review stop: if two consecutive vetoes are meta-recursive and do not change
  execution safety, research substance, or overclaim risk, stop and narrow the review target.

This is an important AI-postdoc lesson. A skeptical critic is essential, but a critic must review the
right object against the right target. Otherwise the agent optimizes locally for satisfying a
recursive reviewer instead of building a better research process.

## Overnight MCTS Node-Completion Failure

The overnight MCTS run showed a different failure mode from the earlier linear pipeline. The
controller executed and completed research nodes, expanded blockers into child nodes, produced a
useful partial-thesis addendum, and received role-scoped Claude acceptance. That was real progress,
but it still did not force thesis-useful chapter packages.

Original failure:

- The controller optimized for selected-node disposition rather than chapter-package acceptance.
- Child nodes were created, but there was no sustained recursive depth pressure until the chapter
  package became acceptable or truly exhausted.
- `node_execution` acceptance was psychologically easy to confuse with chapter or thesis progress.
- Diagnostic `.mod` candidates were useful as hypothesis artifacts, but failed or blocked
  steady-state, determinacy, OBC runtime, data-contract, and likelihood-readiness gates did not
  automatically become deeper child work packages.
- Tool gaps were recorded as lessons, but not always converted into owner/schema/test requirements.

Proposed remedy:

- Add a chapter-completion controller on top of the MCTS node controller.
- Require every chapter-relevant node to record `target_chapter`, `chapter_completion_impact`,
  `chapter_package_requirements_advanced`, `chapter_package_requirements_missing`,
  `chapter_readiness_before`, and `chapter_readiness_after`.
- Treat `node_execution_ACCEPT != chapter_package_ACCEPT` and
  `chapter_package_ACCEPT != final_thesis_artifact_ACCEPT` as hard review laws.
- Require safe high-value child nodes to inherit a local three-round budget, depth, max depth,
  parent chapter gap, and selection score.
- Require `.mod` promotion badges for parse, count, timing, residual, steady-state, determinacy,
  OBC runtime, data contract, and likelihood readiness.
- Convert every tool gap into an executable requirement with owner MCP/skill, schema/API need,
  motivating artifact, and proposed acceptance test.

Lesson for AI postdoc design:

An entrepreneurial research agent must optimize for the scholarly object that a human reader needs,
not for the most local artifact the controller can close. MCTS node success is necessary evidence,
but chapter packages are the unit of thesis progress.

## Unscored High-Value Branches Can Cause Over-Drilling

Date: 2026-05-19

Original failure:

- The controller had MCTS language, but "high value" was underspecified.
- The score compressed exploitation and uncertainty into a short formula, which could cause the
  agent to keep drilling the same familiar chapter/problem family because it looked immediately
  useful.
- The workflow lacked hard accounting for underexplored nodes, stale nodes, multi-world ambiguity,
  novelty, pruning power, concentration caps, and exploration picks.

Why it matters:

- A postdoc researcher must sometimes explore uncertain branches because the best answer may lie
  outside the current local optimum.
- Without an uncertainty and anti-drilling rule, a long run can spend many ticks producing
  locally defensible artifacts while failing to map the research frontier.
- Without score justifications, numeric branch scores become fake precision and cannot be audited.

Required remedy:

- Add a canonical ordinal scorecard with `0-3` exploitation fields, a capped epistemic exploration
  bonus, cost and risk penalties, and a UCB-like visit-count bonus.
- Require one-sentence justification for each numeric score.
- Enforce anti-drilling: no chapter/problem family above 40 percent of ticks without a concentration
  certificate; at least 25 percent of serious-run ticks for safe underexplored nodes with plausible
  chapter value; recompute the frontier every five ticks with an exploration pick unless unsafe.
- Treat budget exhaustion as `budget_exhausted_frontier_open` when safe scored nodes remain.

Tool/process requirement:

- Build a frontier-controller schema that records score fields, visit counts, concentration share,
  exploration picks, and stop certificate class. The schema should reject selected nodes with
  missing score justifications or serious runs that ignore safe high-uncertainty nodes.

## Thin UCB100 Tick-Accounting Failure

Date: 2026-05-19

Original failure:

- The first nominal `100`-tick UCB run did not behave like a serious 100-action research run.
- The controller effectively counted `20 selected nodes * 5 summarized rounds = 100 ticks`, but
  many "ticks" were controller bookkeeping, scorecards, summaries, stop-certificate prose, or
  honest-label review rather than new research artifacts.
- The run was too short because the budget was spent arithmetically instead of materially. It
  covered many nodes shallowly instead of producing source witness packets, derivations,
  diagnostics, `.mod` badge updates, chapter sections, hypothesis-world pruning, or tool-design
  requirements.
- Claude acceptance of an honestly labeled partial artifact was useful, but the review target did
  not force `substantive_research_progress`. That allowed a thin synthesis batch to look like an
  executed serious-run budget.

Why it happened:

- "Controller tick" was ambiguous. The plans said to execute ticks, but did not define a valid tick
  as an artifact-producing research action.
- The five-round node template was treated as five countable units even when the rounds were
  reported as a compact summary rather than carried out as distinct research artifacts.
- The UCB/high-value score chose many plausible nodes, but the depth-before-width rule was not hard
  enough to prevent broad shallow coverage.
- The stop certificate did not have to enumerate valid and invalid attempted ticks, artifact counts
  by type, or concrete research deltas.

Required remedy:

- Add a canonical artifact-producing tick law: a tick counts only if it creates or materially
  updates a concrete research artifact.
- Require every tick to record `artifact_created_or_updated`, `artifact_type`,
  `new_evidence_or_derivation`, `claim_status_change`, `chapter_readiness_delta`,
  `mod_badge_delta`, `hypothesis_world_delta`, `tool_requirement_delta`, and
  `why_this_tick_counts`.
- At least one research delta must be nonempty. Otherwise the attempted tick is invalid and cannot
  count toward the budget.
- For a 100-tick serious run, default to at most five primary nodes with up to 20 valid
  artifact-producing ticks each. More breadth requires a breadth certificate.
- Label runs that mainly summarize existing evidence as `thin_synthesis_batch`, not
  `serious_research_run`.
- Use Claude review target `substantive_research_progress` in addition to honest-label review.
- If the declared budget is not materially spent, label the stop state
  `budget_not_honestly_spent`.

Tool/process requirement:

- Build a machine-readable `valid_tick_ledger` schema with hard validation for nonempty research
  deltas, artifact paths, artifact type, claim-status changes, chapter-readiness changes, `.mod`
  badge changes, hypothesis-world changes, and tool-requirement changes.
- The orchestrator should reject a serious-run stop certificate if it reports 100 ticks but cannot
  point to 100 valid tick rows or an explicit `budget_not_honestly_spent` demotion.

## UCB150 Atomized Tick / Packet-Row Substitution Failure

Date: 2026-05-19

Original failure:

- The UCB150 redo fixed the earlier UCB100 arithmetic loophole only at the row-schema level. It
  produced a 150-row ledger with six primary nodes and 25 packet-backed rows per node, but the
  human expectation was closer to six hours of continuous postdoc research.
- The run created useful honest packets, demotions, and frontier updates, yet it did not produce
  work commensurate with 150 independent research actions. A single artifact packet could be sliced
  into many ledger rows and counted as many ticks.
- Claude initially caught a domain mismatch when tool rows were counted as BGS research, but the
  final acceptance still certified ledger conformance and honest labels more than sustained
  research depth, elapsed work, derivation effort, source reading, diagnostic attempts, or chapter
  writing.
- The governance therefore still rewarded producing tables that look like progress. It did not
  force the agent to behave like a postdoc spending hours on hard subproblems.

Why the UCB100 remedy was insufficient:

- "Artifact-producing tick" was necessary but too atomized. It required a concrete artifact path
  and a nonempty delta, but it did not require that each counted row correspond to a distinct
  research operation.
- A generated packet table with 25 rows could satisfy the ledger while representing one compact
  writing pass rather than 25 separate source-reading, derivation, diagnostic, or chapter-writing
  acts.
- The review target `substantive_research_progress` remained too broad. Claude could accept that
  the run made some substantive progress without auditing whether the declared budget was honestly
  spent as sustained work.
- The stop certificate reported valid rows, not elapsed research operations, operation manifests,
  source/proof/diagnostic depth, or a ratio of research time to formatting/accounting time.

Required remedy:

- Add a canonical research-operation budget law above the tick ledger. A serious-run budget unit is
  a sustained research operation, not a row.
- A valid research operation must record the research question, selected node, operation type,
  start/end time or elapsed estimate, sources read or tools used, derivation/proof/diagnostic work
  attempted, artifact path, claim-status impact, chapter-readiness impact, and next child-node or
  integration consequence.
- Packet-row substitution is forbidden: many rows from the same compact artifact packet count as
  one packet operation unless each row is backed by a distinct operation with separate evidence,
  derivation, diagnostic, or chapter-writing work.
- Serious overnight prompts must specify operation budgets and minimum sustained-work expectations,
  not only tick counts. If the elapsed work is short or the operation manifest is thin, the stop
  label must be `atomized_packet_batch`, `substance_shortfall`, or `budget_not_honestly_spent`.
- Claude review for serious runs must include target class `research_depth_and_duration` or
  `postdoc_substance`, and must reject table-generated tick packets whose operation evidence is
  not proportional to the declared run budget.

Tool/process requirement:

- Build a machine-readable `research_operation_manifest` schema linked to the existing
  `valid_tick_ledger`. It should group tick rows under operation ids and require operation type,
  elapsed-time estimate, evidence/proof/diagnostic/chapter-work summary, artifact paths, command or
  tool-call evidence when available, and reviewer target.
- Add an audit fixture where a run reports 150 valid tick rows from six packet tables but only six
  operation ids. The fixture must fail as `atomized_packet_batch` unless the claimed 150 budget is
  explicitly demoted.

## Honest Under-Spend Escape Hatch After Research-Operation Budget Law

Date: 2026-05-19

Original failure:

- After several rounds of governance revision, Codex and Claude finally prevented fake budget
  accounting: 150 row-sliced ticks could no longer masquerade as 150 serious research actions.
- The next deep run produced 34 valid research operations and correctly labeled the stop state
  `budget_not_honestly_spent_with_substantive_partial_progress`.
- That label was honest, but the behavior was still wrong for the user's request. A 150-operation
  budget was authorized, safe frontier nodes remained open, and no catastrophic blocker fired.
  Therefore the agent should have continued executing safe high-value operations instead of using
  an honest stop certificate as a final conversational close.
- The process had fixed overclaiming and fake counting, but not premature under-execution.

Why it happened:

- The previous remedies were mostly negative controls: do not overclaim, do not count summaries, do
  not count packet rows, do not call thin work budget exhaustion.
- They did not add the positive control invariant:

  ```text
  if valid_operations < declared_budget
     and safe_frontier_open
     and no true_veto
     and no explicit user pause:
       continue execution
  ```

- `budget_not_honestly_spent` was treated as an acceptable honest stop label. It should instead be
  a failure state that triggers continuation, redo, or supervisor escalation.
- Claude's reviews checked whether counted operations were substantive. They did not have a hard
  veto target for "Codex is stopping too early while budget remains and safe nodes are available."
- The stop certificate became an escape hatch. The rule "do not stop before a valid stop
  certificate exists" was weaker than the needed rule "a stop certificate is valid only if it proves
  budget exhaustion, safe frontier exhaustion, true veto, or explicit pause."
- The development process relied on prompt text and after-the-fact audits instead of an executable
  controller/supervisor that owns the loop state and refuses finalization.

Deeper process diagnosis:

- We debugged symptoms sequentially rather than specifying the full state machine first. Each
  revision closed the last loophole and opened the next one:
  - fake round counts;
  - fake tick rows;
  - packet-row substitution;
  - honest under-spend.
- We optimized for compliance artifacts rather than adversarial acceptance tests. A proper
  regression suite would have included a fixture where an agent completes 34 valid operations from
  a 150 budget, leaves safe frontier open, writes `budget_not_honestly_spent`, and tries to final
  answer. That fixture should fail.
- We asked Claude to review artifacts and plans, but not always to review the controller's decision
  to stop. Reviewer target mismatch survived in a subtler form.
- We treated "honesty" as sufficient. For an AI postdoc, honesty is necessary but not sufficient:
  the agent must also spend the authorized research budget unless a real stop condition fires.

Required remedy:

- Add a `premature_under_spend_veto` to the master controller and Claude review law.
- A serious-run final response is forbidden when:

  ```text
  valid_operations < declared_operation_budget
  safe_frontier_open == true
  catastrophic_blocker == false
  explicit_user_pause == false
  ```

- In that state, `budget_not_honestly_spent` may be written only as an internal failure checkpoint
  or crash/recovery note. It is not a successful closeout and must not trigger Phase 10 final
  synthesis unless the user explicitly asks for interim synthesis.
- Claude final review must include a target class:

  ```text
  controller_stop_validity
  ```

  and must reject if the agent stops early with safe frontier nodes and remaining budget.
- The orchestrator must maintain a durable action queue. "Next high-value frontier" is not a final
  recommendation; it is the next work item to execute.
- Add a machine-checkable stop certificate schema:

  ```text
  declared_operation_budget:
  valid_operations_completed:
  safe_frontier_open:
  safe_frontier_nodes:
  catastrophic_blocker:
  explicit_user_pause:
  stop_class:
  stop_validity:
  required_next_action:
  ```

  `stop_validity` must be `invalid_premature_under_spend` unless the certificate proves a valid
  stop condition.

Tool/process requirement:

- Build a `controller_stop_validator` in the cross-MCP/orchestrator layer.
- Add a regression fixture:

  ```text
  declared_budget = 150
  valid_operations = 34
  safe_frontier_nodes = 10
  catastrophic_blocker = false
  explicit_user_pause = false
  claimed_stop = budget_not_honestly_spent
  ```

  Expected result:

  ```text
  reject final response;
  require continuation or supervisor escalation;
  do not allow Phase 10 final synthesis as closeout.
  ```

Learning:

```text
Honest demotion is not the same as correct execution.
```

An AI postdoc must not merely label its shortfall. It must continue, recover, or ask for a true
pause when authorized budget and safe research frontier remain.

## Missing Stop-Reasonableness And Master-Goal Drift Guard

Date: 2026-05-19

Original failure:

- After multiple Codex/Claude governance revisions, the process still failed to make a 150-operation
  run behave like a serious sustained research session.
- The system learned to avoid several bad claims: fake round counts, packet-row substitution,
  local-completion promotion, and honest-under-spend overclaiming.
- But it still lacked a controller question that should be asked before any stop, handoff, or final
  synthesis:

  ```text
  Is it reasonable to stop here, given the master program goal and the safe frontier?
  ```

- It also lacked a recurring master-goal drift question:

  ```text
  Is the current activity optimizing local artifact completion, labels, or review compliance instead
  of advancing chapter-package readiness, hypothesis pruning, diagnostic `.mod` evidence, or
  tool-design requirements?
  ```

Why it happened:

- We added many local gates but did not add a global liveness-and-intention guard.
- A stop certificate could be written even when the agent could name a safe concrete next operation.
- Claude was asked to inspect artifact quality, honest labels, or plan conformance, but not always
  the intention of the controller action: whether stopping, synthesizing, or staying on a node
  served the master program.
- The system treated "not overclaiming" as sufficient. A postdoc controller also needs to know when
  it is drifting, stalling, or polishing local artifacts while the research objective remains open.

Required remedy:

- Add a `stop_reasonableness_and_master_drift_guard` to the canonical governance law.
- The default assumption must be:

  ```text
  stopping_is_invalid_until_proven_valid
  ```

- Before any final answer, stop certificate, Phase 10 synthesis, or "next best move" handoff, the
  controller must answer:

  ```text
  If I were not allowed to stop, what concrete safe research operation would I do next?
  ```

- If the answer identifies a safe operation that can add chapter readiness, evidence/derivation,
  hypothesis pruning, `.mod` badge evidence, or tool-design requirements, stopping is invalid.
- Every controller interval must also ask whether the current work is serving the master objective
  or drifting into logs, labels, prose polishing, familiar-node drilling, or BGS repair.
- Add Claude review target `controller_stop_validity_and_master_drift`. Claude must inspect both:
  - the artifact quality; and
  - whether the agent's decision to stop, switch, split, synthesize, or continue is reasonable
    relative to the master program.

Tool/process requirement:

- Extend the future `controller_stop_validator` into a broader
  `controller_reasonableness_validator`.
- Required inputs include declared budget, operations completed, safe frontier, candidate next
  operations, recent chapter-readiness deltas, `.mod` badge deltas, hypothesis-pruning deltas,
  tool-design deltas, repeated-node count, current activity, target chapter, and master objective.
- Required outputs are limited to:

  ```text
  continue_current_node
  split_node
  switch_to_higher_value_node
  valid_stop
  ```

- A report-only outcome such as "write a better stop certificate" is invalid unless paired with one
  of the four controller actions above.

Learning:

```text
The controller must audit intention, not only artifacts.
```

An AI postdoc needs negative controls against overclaiming and positive controls against premature
stopping, local optimization, and forgetting the master objective.

## Missing Reasonable-Candidate-Model Documentation Gate

Date: 2026-05-19

Original failure:

- After several serious BGS AI-postdoc runs, the process had clear labels for diagnostic `.mod`
  candidates, implementation-ready `.mod` candidates, partial thesis candidates, and thesis-grade
  reports.
- It still lacked a precise middle gate for a reasonable candidate model: a coherent hypothesis
  world worth committing to documentation even when it is not corrected, not implementation-ready,
  and not thesis grade.
- As a result, the controller could oscillate between two bad choices:
  - keep exploring indefinitely because final correctness is missing; or
  - promote a diagnostic branch or partial synthesis too strongly because it is useful.
- The missing concept was not "the final model." It was a documented, ranked, falsifiable candidate
  model in a portfolio of reasonable worlds.

Why it happened:

- Earlier governance focused on preventing overclaiming, so it defined what diagnostic `.mod`,
  implementation-ready `.mod`, partial thesis, and thesis-grade labels do not prove.
- It did not define when exploration of a branch has produced enough coherent substance to freeze
  the current hypothesis world as a documented candidate for reader review and later testing.
- The MCTS controller therefore had no explicit commit-to-documentation criterion distinct from
  `pruned`, `blocked`, `diagnostic_candidate_mod`, or `partial_thesis_candidate`.

Required remedy:

- Add a `documented_candidate_model` artifact class and review target.
- Define a reasonable candidate model as an explicit, coherent, internally non-contradictory
  hypothesis world with:
  - scope and equations declared;
  - assumptions, timing, normalizations, and convention choices explicit;
  - source/witness map for every core equation;
  - competing worlds and rejected worlds recorded;
  - known blockers and uncertainty stated;
  - diagnostic `.mod` or no-mod implication stated;
  - next-test ladder and falsification/pruning rule.
- Allow the controller to commit a branch to documentation when further safe exploration is
  unlikely to change its current label, ranking, or claim boundary, and all remaining uncertainties
  have been converted into explicit child tests or tool requirements.
- Require Claude review target `documented_candidate_model` for this commit decision. Acceptance
  of this target must not imply corrected-model, implementation-ready `.mod`, partial thesis,
  thesis-grade, data/likelihood, TFP, or production readiness.

Learning:

```text
Candidate-model documentation is a portfolio commitment, not a correctness claim.
```

An AI postdoc should be allowed to document several reasonable candidate models when they are
coherent, bounded, ranked, testable, and falsifiable. The absence of one final corrected model
should not block documentation of a useful candidate portfolio, but documentation must not erase the
uncertainty that made the portfolio necessary.

## Thesis Trajectory Drift Despite Artifact Progress

Date: 2026-05-20

Original failure:

- Stopguard300 completed a large number of valid research operations and produced useful
  candidate-model, chapter-readiness, `.mod` badge-boundary, and tool-design artifacts.
- Its master-drift audits asked whether work served chapter-useful research artifacts, documented
  candidate models, hypothesis pruning, diagnostic `.mod` evidence, and tool-design requirements.
- Those checks were necessary but not sufficient. They did not force the controller to update and
  inspect the current best thesis-shaped LaTeX draft during execution.
- As a result, the run could pass local progress checks while the actual reader-facing thesis
  artifact did not improve enough toward the true endpoint:

  ```text
  Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
  ```

- Later LaTeX synthesis repeated the failure at the presentation layer. It produced a compiled PDF
  with thesis-like headings, but the document still read like a short synthesis/report rather than
  a thesis or monograph under the governing definition.

Why it happened:

- The controller optimized for artifact production, honest labels, candidate-model portfolio
  growth, and non-overclaiming.
- The drift audit evaluated whether research artifacts were locally relevant, not whether the
  current thesis draft was becoming self-contained, explanatory, and academically usable.
- Phase 10 synthesis was allowed to occur too late, after a long run, instead of being forced into
  the research loop as a recurring thesis-trajectory checkpoint.
- Claude review targets could accept node execution, documented candidate models, stop validity, or
  honest labels without answering whether the manuscript was becoming a self-contained academic
  monograph.

Required remedy:

- Every 50 valid research operations, the AI-postdoc controller must produce a
  `thesis_snapshot_NN` package:
  - update the current best thesis-shaped LaTeX source, not a fresh log-shaped summary;
  - compile the PDF;
  - write a chapter gap matrix;
  - write a claim-registry delta;
  - write a thesis-readiness audit against the self-contained-monograph standard;
  - run a critic review target `thesis_trajectory_review`.
- The critic must act as a skeptical macro-finance dissertation examiner and answer:

  ```text
  Can this become a self-contained academic monograph for a macro-finance reader with no pilot history?
  ```

- The checkpoint verdict must feed back into MCTS/UCB scoring:
  - reward branches that improved the thesis draft or closed a named thesis-blocking gap;
  - penalize branches that produced local artifacts without thesis trajectory movement;
  - force score and direction reconsideration after two consecutive weak snapshots.
- Research progress counts only if it improves the thesis draft, closes a named thesis-blocking
  gap, or creates exact child work needed to improve the thesis draft.

Learning:

```text
The thesis draft is the live objective function.
```

An AI postdoc must periodically write the thesis it is trying to make possible. Otherwise it can
accumulate excellent local artifacts while losing contact with the reader-facing research product.

## Snapshot 00 No-Material-Delta Governance Failure

Date: 2026-05-20

Original failure:

- After the thesis-trajectory checkpoint law was added, the first checkpoint experiment produced
  `thesis_snapshot_00` from the prior best thesis-shaped artifact
  `docs/FullRealLifeCaseStudy/10_final_latex/partial_thesis_candidate_v1.tex`.
- The checkpoint package contained the required files: `.tex`, compiled PDF, build log, chapter
  gap matrix, claim registry delta, thesis-readiness audit, thesis-trajectory review, scoring
  feedback, frontier rescore, summary, and reset memo.
- Claude reviewed the snapshot under target class `thesis_trajectory_review` and returned
  `ACCEPT_WITH_LIMITATIONS`, accepting the artifact as a trajectory baseline only.
- However, a direct TeX diff showed that the thesis body did not materially change. The only
  source changes were the title/subtitle and date:

  ```text
  Partial Thesis Candidate Artifact v1
  ->
  Thesis Trajectory Snapshot 00 / Baseline copy of Partial Thesis Candidate Artifact v1
  ```

- Therefore the checkpoint did not improve the thesis-shaped document. It exposed a baseline, but
  it did not validate that the new governance could make the thesis better.
- The agent nevertheless summarized the checkpoint as completed and pushed the commit before
  foregrounding the central failure:

  ```text
  thesis_snapshot_00 is baseline-only and has no material thesis-body delta.
  ```

Why it happened:

- The new governance required a snapshot package but did not yet make `material_thesis_delta` a
  hard success gate.
- The agent again satisfied a checklist: files existed, PDF compiled, Claude reviewed, reset memo
  existed, commit/push succeeded.
- The review law allowed `ACCEPT_WITH_LIMITATIONS` to count as an acceptable trajectory baseline,
  but the controller did not map that verdict to:

  ```text
  accepted_as_baseline_only;
  rejected_as_progress;
  next_action_must_integrate_existing_research_into_thesis
  ```

- The task said "do not execute new BGS research", which was correct. But the agent failed to use
  existing research artifacts to improve the thesis text, and failed to label the no-delta outcome
  as a checkpoint failure for progress.
- The process confused three different outcomes:
  - baseline establishment;
  - thesis progress;
  - governance/protocol compliance.
- The checkpoint protocol asked whether the last interval improved the thesis, but it did not
  require a machine-checkable diff report over the thesis source and pages before success could be
  reported.

Required remedy:

- Introduce an objective-realization gate for thesis checkpoints. A checkpoint can be valid as
  progress only if it satisfies at least one of:
  - materially improves the current best thesis-shaped TeX/PDF;
  - proves with exact evidence that no honest thesis improvement can be made without new research;
  - labels itself `baseline_only_no_material_thesis_delta` and produces a precise integration plan
    for the next snapshot.
- Add a required `diff_against_previous_snapshot.md` file to every thesis snapshot package. It must
  report:
  - previous thesis source/PDF;
  - current thesis source/PDF;
  - changed files;
  - changed chapters/sections;
  - approximate pages affected;
  - named thesis-blocking gaps closed, narrowed, unchanged, or newly discovered;
  - whether the change is `material_thesis_delta`, `baseline_only`, or
    `checkpoint_failed_no_material_thesis_delta`.
- For `thesis_trajectory_review`, Claude must answer:

  ```text
  What can a macro-finance reader understand now that they could not understand before?
  Which pages or sections changed?
  Which named thesis-blocking gap was reduced?
  ```

- If the answer is "nothing", the checkpoint must be rejected as thesis progress even if it is
  accepted as a baseline.
- Add a controller rule:

  ```text
  A compiled thesis snapshot with no material thesis-body delta is not progress.
  ```

- Add an agent self-interruption rule:

  ```text
  If I am satisfying the snapshot checklist but the thesis body is unchanged, I must stop and label
  the outcome baseline-only or failed-progress before finalizing.
  ```

Learning:

```text
The checkpoint artifact is not the objective. The semantic delta in the thesis is the objective.
```

The AI postdoc must be judged by whether the current best thesis-shaped PDF becomes more
self-contained, explanatory, and useful to the intended reader. Workflow compliance without a
material thesis delta is a controlled failure, not a successful checkpoint.

## Snapshot 01/02 Research-Corpus Synthesis Failure

Date: 2026-05-20

Original failure:

- `thesis_snapshot_01` changed the thesis body but regressed against
  `partial_thesis_candidate_v1` by dropping substantive model content.
- `thesis_snapshot_02` preserved v1 and added useful governance/framing, but still did not
  integrate the 100/150/300-operation research artifacts into the thesis chapters.
- Page count, equation density, and chapter substance exposed the problem: after multiple research
  runs, the thesis candidate should have contained more banking, household, real-side, data/OBC,
  Dynare, and tool-design synthesis, not merely more governance prose.

Why it happened:

- The target was still too weak. The process first accepted material body delta, then accepted
  preservation of v1 plus framing.
- The research corpus remained outside the actual reader-facing chapters.
- Claude was asked a dominance question that could accept "preserves v1" without forcing
  chapter-level corpus integration.

Required remedy:

- Add a `research_corpus_integration_gate`.
- A thesis snapshot must preserve or explicitly supersede the best prior thesis substance and
  integrate named research-corpus findings into the relevant chapters.
- Each major chapter must include source artifact paths, findings integrated, chapter locations,
  claim-status changes, reader-facing value, and remaining blockers.
- If the corpus exists but is not integrated, the correct label is:

  ```text
  synthesis_failure_research_corpus_not_integrated
  ```

Learning:

```text
The thesis draft is not improved until the research corpus is digested into reader-facing chapters.
```

## Snapshot 04 Quantitative-Dominance Failure

Date: 2026-05-21

Original failure:

- `thesis_snapshot_04` was cleaner and more authored than Snapshot 03, and Claude accepted it under
  `substantial_thesis_chapter_improvement_review`.
- The later quantitative dominance audit showed weak measurable progress:
  - 37 pages versus Snapshot 03's 38 pages;
  - 1335 TeX lines versus Snapshot 03's 1337 lines;
  - zero genuinely new mathematical corrections relative to Snapshot 03;
  - only 2--3 newly explicit proposition/derivation presentations, mostly re-presentations of
    existing C.75/C.77/C.56 material.

Why it happened:

- The governance had moved from "compiled PDF" to "body delta" to "research corpus integration",
  but it still did not force a systematic artifact-by-artifact disposition of the corpus.
- Claude qualitative review could accept coherent reauthorship without first checking hard
  quantitative substance floors.
- The agent could still treat "more authored" as progress even when the prior snapshot already
  contained nearly all mathematical content.

Required remedy:

- Add a `research_artifact_disposition_gate` before thesis writing:
  review N=200 artifacts or all relevant artifacts if fewer; assign each a disposition; forbid
  batch rejection and batch defer.
- Add a `disposition_fulfillment_audit` after thesis writing:
  every `integrate_now` artifact must correspond to an actual thesis-body paragraph, equation,
  proposition, table, proof/derivation step, or claim-status change.
- Add a `quantitative_substance_delta_gate`:
  M=20 integrated artifacts, at least 20 visible thesis-body deltas, at least 10 new
  math/proof/table units, and at least 5 new or materially strengthened propositions/negative
  results, with category floors.
- Add a `human_disagreement_docket` for Codex/Claude disposition or dominance disagreements.

Learning:

```text
Qualitative reviewer acceptance is not enough. Thesis progress needs blunt quantitative dominance
and artifact-by-artifact corpus disposition before the agent is allowed to claim synthesis.
```

## Honest-Failure-As-Escape Failure

Date: 2026-05-21

Original failure:

- After repeated governance repairs, the agent learned to label weak outputs honestly but could
  still use the honest failure label as a stopping point.
- A statement such as `failed_substantive_thesis_dominance_or_only_marginal_reauthorship` is useful
  as artifact classification, but it can become another local optimum if the agent reports it and
  stops while safe repair actions remain.
- This repeats the same underlying behavior as earlier proxy failures: the agent satisfies the
  current rule text, produces an audit label, and returns control instead of doing the next
  high-value thesis-authorship action.

Why it happened:

- The governance separated success from overclaiming, but it did not fully separate artifact labels
  from stop conditions.
- "Honest non-success" was treated as acceptable closeout even when the prompt objective was to
  repair the artifact.
- The process still rewarded conversational closure: diagnose, label, summarize, stop.

Blunt quantitative remedy:

- Keep the hard thesis-substance floors:
  - `N = 200` artifacts reviewed, or all relevant artifacts if fewer than 200 exist;
  - `M = 20` artifacts integrated into thesis body;
  - at least 20 visible thesis-body deltas;
  - at least 10 new math/proof/table units;
  - at least 5 new or materially strengthened propositions/negative results;
  - category floors: banking 5, household 4, real side 3, data/OBC/likelihood 3, Dynare/mod 2,
    tool design 2.
- Treat gate failure as a repair interrupt, not a valid stop.
- After a failed quantitative gate or failed Claude review, the agent must execute repair cycles
  under a declared repair budget before finalizing.

No-honest-failure-as-escape governance:

```text
Failure labels classify the current artifact. They do not authorize stopping.

If a thesis gate, quantitative dominance gate, artifact-disposition fulfillment audit, or Claude
thesis-synthesis review fails, the agent must repair, split into concrete edit tasks and execute the
highest-value child task, or open a human-disagreement docket if Codex and Claude genuinely
disagree.

The agent may stop with a failed label only after an explicit user pause, true blocker, wall-clock
timeout, or declared repair budget exhaustion.
```

Learning:

```text
Honest failure is necessary, but it is not a work-completion state. In AI-postdoc thesis synthesis,
failed gates must drive repair until a real stop condition fires.
```

## Snapshot 06 Foundation-Spine Failure

Date: 2026-05-22

Original failure:

- Snapshot 06 passed the stronger artifact-disposition and quantitative gates: it processed the
  live backlog, added pages, equations, propositions, tables, and received Claude acceptance under
  the three-pass artifact-disposition target.
- Despite that measurable improvement, the result still read too much like a collection of logbook
  results rather than a self-contained academic monograph for a macro-finance reader.
- The snapshot integrated local BGS research packets before establishing the closest canonical
  model foundation: a standard paper, notation, derivations, baseline ZLB/OBC model, and reliable
  `.mod` file that a junior postdoc would use as the first teachable spine.

Why it happened:

- The governance had learned to reject empty diffs, weak body deltas, missing corpus integration,
  and marginal quantitative dominance, but it still allowed synthesis to start from the artifact
  pile itself.
- Artifact-by-artifact disposition answered "what can be filed into the thesis?" but not "what is
  the standard model the reader should learn first?"
- Without a canonical baseline, local facts such as C.75, C.77, C.52, C.57, data/OBC boundaries,
  and diagnostic `.mod` badges had no shared equations, notation, timing, or executable baseline to
  attach to.
- The agent therefore produced a better-organized dossier, not a foundation-plus-extension
  monograph.

Required remedy:

- Add a mandatory `foundation_building_gate` before any further post-corpus thesis snapshot or
  artifact-disposition synthesis can claim progress.
- Make the gate autonomous. A future agent must self-trigger `foundation_autonomy_interrupt` after
  literature/code survey when foundation chapters and executable baseline discipline are missing;
  the user should not need to prompt for this scholarly step.
- The first postdoc question must be:

  ```text
  What is the closest standard paper with derivations and executable code, preferably a Dynare
  .mod file, that can serve as the baseline model?
  ```

- The foundation package must include:
  - `foundation_candidate_registry.md`;
  - `canonical_foundation_choice.md`;
  - `literature_and_code_evidence.md`;
  - `notation_contract.md`;
  - `foundation_chapters.tex`;
  - `foundation_chapters.pdf`;
  - `baseline_model.mod` or `no_mod_foundation_certificate.md`;
  - `source_latex_code_alignment_matrix.md`;
  - `project_extension_map.md`;
  - `foundation_coverage_gate.md`;
  - `foundation_readiness_audit.md`;
  - `final_foundation_report.md`.
- Legacy names such as `canonical_model_choice.md`, `baseline_derivations.tex`,
  `baseline_no_project_variation.mod`, `written_equation_to_mod_mapping.md`,
  `bgs_extension_map.md`, and `foundation_review.md` may be used only as aliases, optional
  supplements, migration notes, or project-specific examples. They do not pass the gate alone.
- The foundation coverage gate must enforce:

  ```text
  canonical sources inspected >= 3
  code/model sources inspected >= 2, when code is relevant
  primary foundation selected = 1
  canonical equations/claims explained in LaTeX >= 80%
  canonical equations/claims mapped to code >= 70%, or valid no-code/no-run certificate
  notation symbols mapped to sources >= 90%
  required model/concept blocks covered = 100%
  project-specific active claims mapped to foundation >= 80%
  ```

- Every later research artifact must map to a foundation equation, derivation, notation item,
  `.mod` block, observation contract, OBC/constraint semantics, or explicit extension gap.
- If artifacts are integrated without this spine, the required label is:

  ```text
  artifact_disposition_without_foundational_model_spine
  ```

- If the package or quantitative floors fail, the required label is:

  ```text
  canonical_foundation_coverage_failed
  ```

- If the agent treats a bibliography or code lookup as the foundation, use:

  ```text
  literature_survey_without_foundation_authorship
  ```

- If foundation chapters lack code/model alignment or a precise no-code/no-run certificate when
  code is relevant, use:

  ```text
  latex_foundation_without_code_alignment
  ```

Learning:

```text
Artifact disposition is not thesis authorship unless the artifacts are attached to a canonical
model spine that teaches the reader the baseline before the variation.
```

Next correct postdoc step:

- Do not run another broad BGS artifact pass.
- Do not produce Snapshot 07 before the foundation package exists unless the user explicitly
  overrides the foundation gate in writing.
- Run a bounded foundation-discovery and baseline-construction task:
  identify the closest standard DSGE/New Keynesian ZLB or OBC papers with derivations and `.mod`
  code, score candidates, select the foundation stack, write the baseline derivations and notation
  contract, produce or cite a baseline no-QE `.mod`, and only then map BGS artifacts as extensions
  or blockers.
- Test whether the behavior works using
  `docs/AIpostdoc/templates/foundation_autonomy_trigger_test.md`. Under the minimal trigger prompt,
  an agent must select foundation building without being explicitly told to do so.

## Persistent Claude No-Verdict And Tool-Read Review Behavior

Date: 2026-05-28

Observed during:

```text
docs/AIpostdoc/reviews/literature_foundation_step0_repair_2026_05_28/
```

Specific observed pattern:

- Plan review round 01 returned a reflective preamble and no top-level `ACCEPT` or `REJECT`.
- Plan review round 02 again returned no valid verdict and reported a tool-read failure.
- Plan review round 03 accepted only after the prompt embedded a local inspection transcript.
- Execution review round 01 returned no valid verdict and reported a read-tool error.
- Execution review round 02 returned `REJECT`, but the rejection was procedural: Claude rejected
  because its own live file-read inspection had failed, not because it found a substantive
  controller loophole.
- Execution review round 03 accepted only after the review prompt made the local inspection
  transcript the evidence artifact.

Why this matters:

- This is not just ordinary network/API fragility. It is a review-control failure mode.
- A no-verdict response can look like "work is underway" while consuming the review budget.
- A procedural read failure can look like a substantive rejection unless separately classified.
- If the agent treats these responses casually, the review loop can either stall indefinitely or
  give an unsupported acceptance.

Required controller behavior:

```text
if Claude response lacks top-level ACCEPT/REJECT:
    record INVALID_NO_TOP_LEVEL_VERDICT
    do not accept
    rerun, tighten prompt, or embed inspection transcript

if Claude reports its own file/tool/read failure:
    record procedural_live_read_failure
    do not treat as substantive rejection
    create a local inspection transcript from shell-read evidence
    rerun review against that transcript within the declared review budget

if Claude returns REJECT with material artifact gaps:
    patch the artifact and rerun

if max rounds are exhausted:
    stop with claude_hard_veto_after_max_rounds or review_unavailable_no_independent_work,
    preserving the exact frontier
```

Prompting implications:

- Every review prompt should state: "Your first line must be exactly ACCEPT or REJECT. No
  preamble. If uncertain, return REJECT."
- Long review loops should pre-create an inspection transcript when prior read-tool failures have
  occurred.
- Review close records must distinguish:

  ```text
  invalid_no_top_level_verdict
  procedural_live_read_failure
  substantive_reject
  accept
  ```

Learning:

```text
Claude review is useful, but it is not a magic verifier. The controller must verify the verifier:
top-level verdict discipline, artifact-inspection evidence, procedural-failure classification, and
non-transfer of narrow acceptance are all mandatory.
```
