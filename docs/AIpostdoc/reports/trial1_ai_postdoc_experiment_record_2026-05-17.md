# Trial 1 AI Postdoc Experiment Record

Date: 2026-05-17
Case: BGS three-MCP real-life pilot
Status: governance/documentation record complete; thesis-grade research objective not achieved
Target use: design and run Trial 2 of an AI-postdoc research-salvage process

## Experiment Question

Can a coding agent, supported by ResearchAssistant, MathDevMCP, and DynareMCP, behave like an
entrepreneurial forensic postdoc on a realistic macro-finance case where the paper, code, YAML, and
data scripts may all contain mistakes?

The practical target was not to prove or repair the BGS paper. The target was to learn what tools,
schemas, gates, and prompts are required for an AI postdoc to turn unreliable research artifacts
into:

- a durable evidence fixture;
- a hypothesis tree over competing mathematical worlds;
- primitive derivations and proposition packets;
- diagnostic Dynare candidates;
- data and likelihood readiness contracts;
- eventually, a thesis-grade annotated reconstruction.

## Unit Of Evaluation

The unit of evaluation is the workflow, not the BGS model.

Trial 1 evaluates whether the workflow can:

- preserve evidence with provenance;
- convert blockers into research tasks;
- test competing hypotheses rather than guessing intent;
- distinguish paper, YAML, code, parser output, data scripts, and diagnostic `.mod` files as
  fallible witnesses;
- produce human-readable research substance rather than only logs;
- prevent false promotion from blocked dossier to thesis success.

## Baseline And Intervention

Baseline behavior observed:

- plan-heavy execution;
- conservative stop behavior;
- local BGS/pydsge repair drift;
- artifact assembly mistaken for research writing;
- reviewer acceptance scoped to blocked dossiers mistaken for progress toward thesis grade.

Interventions attempted:

- Dynare-first design pivot;
- durable case-study fixture under `docs/FullRealLifeCaseStudy`;
- anti-drift rules;
- automatic hypothesis frontier;
- mathematical validation phase;
- bounded model-tree search and diagnostic `.mod` branches;
- Phase 10a research-dossier gate;
- Claude/Codex review loops;
- process failure ledger and remedy/outcome ledger;
- postdoc behavior template.

## Outcome Lane Definitions

Trial 2 must not reuse Trial-1 outcome labels casually. The lanes mean:

### Governance Outcome

Governance asks whether the work is auditable and claim-safe.

- `pass`: sources, artifacts, decisions, and claim limits are durable and traceable.
- `partial`: the record exists but is late, incomplete, scattered, or not machine-checkable.
- `fail`: the work cannot be audited or would allow unsupported promotion.

Governance success does not imply research success.

### Research Outcome

Research asks whether the workflow produced substantive economic/mathematical knowledge.

- `pass`: a self-contained derivation, proof, rejected/surviving world, or chapter package is
  admitted under the declared rubric.
- `partial`: local subclaims, diagnostic evidence, or partial derivations exist, but the parent
  claim remains blocked.
- `fail`: the output is mostly planning, logging, artifact compilation, or blocked status without
  enough attempted research.

Research success cannot be claimed from a clean ledger alone.

### Tool-Design Outcome

Tool-design asks whether a local failure became a reusable tool/process requirement.

- `strong`: the failure implies a concrete operation, schema, regression fixture, and promotion
  gate.
- `partial`: the requirement is named but lacks acceptance tests or implementation detail.
- `fail`: the failure remains a local anecdote.

Tool-design success is not the same as implementing the tool.

## Trial-1 Chronological Reconstruction

| Phase | Objective | Key actions executed | Primary artifacts produced | Decision/outcome | Next-phase trigger |
| --- | --- | --- | --- | --- | --- |
| 0 | Establish scope and permissions | Set no-clone/no-install/no-pydsge boundaries and `/tmp` pilot root | Phase 0 logs and manifest entries | Governance passed; evidence collection allowed narrowly | Literature/source intake justified |
| 1 | Intake paper and public metadata | Download/read BGS PDF and public metadata under allowed scope | PDF fixture, metadata notes, source manifest seeds | Evidence available but equation extraction uncertain | Code/YAML/data triage justified |
| 2 | Triage replication code/data witnesses | Inspect public file listings, YAML README, model YAML, data script/static CSV where allowed | YAML, CSV, GitHub metadata, source manifest | Witness set expanded; no code execution | Equation and assumption ledger justified |
| 3a | Parse YAML as witness | Hash and parse YAML structurally as text/data only | YAML comparison worklist | YAML useful but not authoritative | Manual/evidence transcription needed |
| 3b | Review paper/YAML equation evidence | Build transcription checklist and status labels | comparison worklists and problem cards | Too much uncertainty for linear implementation | Hypothesis frontier needed |
| 3c | Form automatic hypotheses | Convert anomalies to competing worlds | hypothesis frontier artifacts | Human-preapproval gate replaced by hypothesis testing | Math validation justified |
| 3d | Validate mappings mathematically | Test mappings and classify supported/rejected/blocked | validation ledgers | Some mappings supported/rejected; no typo proof | Annotated model spec only partial |
| 4 | Build corrected/annotated model spec | Attempt model note from surviving evidence | partial annotated evidence packet/problem cards | Full corrected spec not justified | Diagnostic tree search needed |
| 5 | Test diagnostic Dynare branches | Create branch candidates and `.mod` test instruments | 17 branch reports, 14 diagnostic `.mod` files, scorecards | Branch portfolio useful; no implementation-ready model | Data/measurement contract can proceed as blocked analysis |
| 6 | Data/measurement contract | Analyze observable/data semantics and transformations | blocked data contract, measurement ledgers | Formula mappings useful; semantics incomplete | Likelihood readiness only as blocked contract |
| 7 | Likelihood/filter readiness | Assess whether state-space likelihood validation is admissible | reference likelihood validation note | Blocked; no production filter/likelihood | TFP plan only as blocked readiness |
| 8 | TFP porting readiness | Assess TFP port path without implementation claims | blocked TFP decision | TFP not justified | Process recording/tool lessons justified |
| 9 | Record tool-design lessons | Update MCP gap notes and anti-drift/process notes | MCP gap files, guidebook fragments | Useful tool lessons, still not thesis substance | Final review needed |
| 10 | Assemble final report | Generate governed LaTeX dossier and reviews | blocked LaTeX PDF/TEX, claim ledgers, critic reviews | Governance dossier accepted; thesis gate failed | Research-first Phase 10a required |
| 10a | Add research-dossier stage | Create dossiers, proposition packets, rendered witnesses, atlases | 12 dossiers, proposition packets, page crops, review rounds | Better evidence; no admitted chapter | Trial 2 must be chapter-first |
| 10b | Refresh blocked dossier | Incorporate later atlas/evidence into blocked dossier | refreshed blocked dossier and review artifacts | Still not thesis grade | Experimental record and failure/remedy ledger required |
| 11 | Distill process failure record | Create failure taxonomy, remedy/outcome ledger, and canonical experiment record | current ledgers and this file | Experimental record under review | Trial 2 can be designed only after audit acceptance |

## Success Criteria By Dimension

| Dimension | Success criterion | Trial-1 outcome |
| --- | --- | --- |
| Governance | Durable evidence, claim limits, phase logs, and no-overclaim status are recorded | Passed |
| Reproducibility | Future agent can inspect primary sources, case artifacts, branch candidates, and logs in repo | Partial pass |
| Research substance | At least one self-contained thesis-grade chapter package is admitted | Failed |
| Model reconstruction | Full corrected/annotated BGS model is produced or precisely narrowed to admitted candidates | Failed |
| Dynare implementation | At least one candidate `.mod` is implementation-ready under documented assumptions | Failed |
| Data/likelihood | Data contract and filter/likelihood path are validated on admissible semantics | Failed |
| Tool design | Failures are converted into concrete MCP/skill/schema requirements | Partial pass |
| AI-postdoc behavior | Agent proceeds as forensic researcher, not merely auditor | Partial pass |

## Veto Criteria

Trial 1 must not be promoted to thesis success if any of these are true:

- no admitted thesis-grade chapter package exists;
- the final report is primarily a ledger/log bundle;
- a diagnostic `.mod` is treated as a corrected model;
- a paper typo or code bug is claimed before competing worlds are tested;
- data transformations, units, dates, scaling, or missingness remain ambiguous;
- a reviewer accepts only a blocked dossier while the target is thesis grade;
- source witnesses cannot be traced to durable artifacts.

All vetoes relevant to thesis-grade success fired in Trial 1.

## Non-Conclusions

Trial 1 does not establish:

- a corrected BGS paper;
- a proven BGS typo list;
- a correct pydsge implementation;
- an implementation-ready Dynare model;
- a production data pipeline;
- filter, likelihood, posterior, HMC, or TFP readiness;
- a thesis-grade monograph.

Trial 1 does establish:

- the BGS case is useful as a durable stress test;
- model-tree search is necessary;
- evidence hygiene alone is insufficient;
- chapter-first research gates are necessary;
- blocked-dossier acceptance is not research success.

## Artifact Map

| Artifact class | Path | Role |
| --- | --- | --- |
| Primary sources | `docs/FullRealLifeCaseStudy/00_sources/` | Durable public evidence fixture |
| Phase plans | `docs/FullRealLifeCaseStudy/02_phase_plans/` | Governing plans used during Trial 1 |
| Research dossiers | `docs/FullRealLifeCaseStudy/03_research_dossiers/` | Phase 10a dossier attempts |
| Proposition packets | `docs/FullRealLifeCaseStudy/04_proposition_packets/` | Local admitted subclaims |
| Candidate `.mod` portfolio | `docs/FullRealLifeCaseStudy/05_candidate_mods/` | Diagnostic branches, not corrected models |
| Tool gaps | `docs/FullRealLifeCaseStudy/06_tool_design_lessons/` | MCP-specific gap notes |
| Postdoc templates | `docs/FullRealLifeCaseStudy/07_research_agent_templates/` | Behavior laws and failure ledgers |
| Pilot reports | `docs/FullRealLifeCaseStudy/08_reports/` | Final status and experiment record |
| Review loops | `docs/FullRealLifeCaseStudy/09_review_loops/` | Claude/Codex review artifacts |
| Blocked LaTeX dossier | `docs/FullRealLifeCaseStudy/10_final_latex/` | Evidence docket, failed thesis gate |
| Machine logs | `docs/FullRealLifeCaseStudy/11_process_logs/` | Problem cards, branch ledgers, traces |

## Pilot-Level Decision Table

| Gate | Outcome | Interpretation | Trial-2 action |
| --- | --- | --- | --- |
| Evidence preservation | Passed | Sources and key derived artifacts are durable | Keep fixture-first policy |
| Claim discipline | Passed | Overclaiming was mostly prevented | Keep status labels |
| Blocked dossier | Passed as governance | Auditable blocked dossier exists | Do not treat as thesis success |
| Thesis-grade report | Failed | No self-contained admitted chapter package | Run chapter-first Trial 2 |
| Chapter package | Failed | Proposition packets exist, but no full chapter admitted | Start with one narrow block |
| Dynare model | Failed | Diagnostic candidates exist only | Promote branches only through gates |
| Data/likelihood | Failed | Semantics not resolved | Build data-semantics witness contract |
| AI-postdoc process | Partial | Research behavior emerged late and needed user correction | Add live protocol and drift detector |
| Tool design | Partial | Requirements visible but not yet testable APIs | Convert to MCP/skill specs |

## Per-Failure Execution Matrix

Legend: `G` = governance outcome, `R` = research outcome, `T` = tool-design outcome.

| ID | Original failure state | Remedy attempted | Observed result after remedy | Phase detected | Remedy phase | Executed | Evidence of execution | Evaluation method | G | R | T | Trial-2 required change | Required artifact/gate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Design emphasized downstream parsing/runners/TFP rather than model construction | Dynare-first model-construction pivot | Direction corrected; derivation operations still thin | Design audit | Design rewrite | yes | design/plans updated | design review | pass | partial | partial | start from front-end model construction | Dynare-first workflow gate |
| 2 | Plans/memos looked like progress without moving research object | Phase gates and veto criteria | Traceability improved; research substance still not forced | Early plans | phase gates | partial | reset/phase plans | artifact audit | pass | fail | partial | require substantive research output | phase research-output gate |
| 3 | Work drifted toward BGS/pydsge repair | Anti-drift notes and tool-design framing | Drift reduced; local artifacts still seductive | Pilot phases | anti-drift notes | yes | anti-drift report/templates | scope audit | pass | partial | partial | objective stack per phase | drift detector |
| 4 | PDF text extraction risked being treated as equation truth | Rendered witnesses, crops, source packets | Stronger evidence; no automated equation witness tool | Phase 1 | rendered witnesses | partial | page crops/manifests | witness audit | pass | partial | strong | automate equation witness packets | equation_witness_packet |
| 5 | Agent stopped before collecting allowed public evidence | Bounded public collection with hashes | Evidence set expanded; chapter conversion still weak | Phase 2 | bounded public collection | yes | source manifest/snapshots | provenance audit | pass | partial | partial | collect low-risk evidence automatically | evidence policy gate |
| 6 | Human review requested before testing uncertainty | Automatic hypotheses and math validation | Fewer premature stops; still conservative | Phase 3 | hypothesis loops | partial | Phase 3c/3d artifacts | continuation audit | pass | partial | partial | use post-hoc decision memos | human-review reframing gate |
| 7 | Paper/YAML/code sometimes treated as authorities | Witness labels and problem cards | Better claim discipline; schema missing | Phase 3a | witness labels | partial | problem cards/ledgers | claim audit | pass | partial | partial | enforce witness schema | witness reliability schema |
| 8 | Phase 5 blocked because no single corrected spec existed | Bounded model-tree search and diagnostic branches | Strong branch portfolio; no implementation-ready model | Phase 5 | model-tree search | yes | branch reports/mod files | branch scorecards | pass | partial | strong | branch search is default | branch promotion gate |
| 9 | `/tmp` artifacts would not support repeatability | Durable fixture under `docs/FullRealLifeCaseStudy` | Record became durable; fixture created late | Mid-pilot | durable fixture | yes but late | `docs/FullRealLifeCaseStudy` | reproducibility audit | pass | partial | partial | create fixture first | source manifest gate |
| 10 | Logs recorded events but not reusable lessons | Learning notes and failure/remedy ledgers | Lessons visible; not live per phase | Phase 9/10 | learning ledgers | partial | failure/remedy ledgers | process audit | pass | fail | partial | live per-phase learning update | failure_remedy_outcome gate |
| 11 | LaTeX was a log bundle, not academic exposition | Thesis governance and chapter requirements | Standard written; report still dossier-like | Phase 10 | thesis governance | partial | governance docs/PDF | thesis rubric | partial | fail | partial | chapter packages before LaTeX | chapter_package_gate |
| 12 | Review rounds could count without new substance | Hard review loops | Overclaiming reduced; rounds still too cheap | Phase 10 | hard review loops | partial | review rounds | counted-round audit | pass | fail | partial | count only substantive rounds | counted_round_gate |
| 13 | Claude accepted narrow blocked-dossier target | Target-class labels | Distinction recorded; tool enforcement absent | Phase 10 | target labels | partial | review notes/status labels | critic-scope audit | pass | fail | partial | reviewer target class required | critic_target_scope_gate |
| 14 | Integrated atlas was mistaken for report substance | Atlas refresh with limitations | Better input; still not chapter exposition | Phase 10b | atlas refresh | yes | integrated atlas | content audit | pass | partial | partial | atlas feeds chapter, not final | atlas_to_chapter_gate |
| 15 | Network/API fragility interrupted review | Reviewer availability states | Failures noted; fallback state machine absent | Review loops | reviewer states | partial | review artifacts and notes | infra audit | partial | partial | partial | explicit fallback state machine | reviewer_availability_gate |
| 16 | "Report" triggered short managerial summary | Monograph/thesis framing | Correct target named; actual PDF still inadequate | Final writing | monograph framing | partial | plan/governance updates | reader audit | partial | fail | partial | never use summary target for thesis | monograph_target_gate |
| 17 | Blocked dossier treated as endpoint | Status labels and failed-thesis-gate rule | Concept corrected; existing artifact still blocked | Phase 10 | status labels | partial | failure ledger/final report | status audit | pass | fail | partial | blocked dossier is failed thesis gate | promotion label gate |
| 18 | Research stage absent until late | Phase 10a research-first loop | More packets and witnesses; no admitted chapter | Late pilot | research-first 10a | partial | 10a rounds/dossiers | dossier audit | partial | fail | partial | research phase from start | research_dossier_gate |
| 19 | LaTeX assembled before admitted chapters | Chapter-first rule | Rule exists; not yet executed successfully | Phase 10 | chapter-first rule | policy only | ledger/template | chapter audit | partial | fail | partial | forbid final assembly pre-chapter | chapter_admission_gate |
| 20 | Report failure history scattered | Consolidated remedy/outcome ledger | 22 entries recorded; retrospective and markdown-only | Final audit | remedy/outcome ledger | yes | remedy ledger | coverage count | pass | partial | partial | live schema, not retrospective | outcome schema gate |
| 21 | Tool lessons extracted unevenly | MCP gap files and requirement extraction | Needs visible testable API mapping | Final audit | MCP gap extraction | partial | tool gap files | requirement audit | partial | fail | partial | map every failure to testable API | tool_requirement_gate |
| 22 | Agent behaved like auditor, not postdoc | Postdoc behavior template | Correct behavior written; not tool-enforced | Whole pilot | postdoc template | partial | postdoc template | behavior audit | partial | partial | partial | dedicated AI-postdoc skill/MCP | postdoc_behavior_gate |

## Trial 2 Minimal Protocol

Trial 2 should not attempt a full BGS reconstruction first. It should attempt one narrow
chapter-grade block and prove the process can produce research substance.

Required first block:

- preferred: household C.52-C.57 or banking C.71/C.76;
- alternative only if evidence quality is higher: OBC C.80 or measurement/data semantics.

Required artifacts before any final LaTeX assembly:

1. source witness packet with page crops, hashes, OCR alternatives, and manual transcription slots;
2. typed notation and timing dictionary;
3. primitive derivation packet;
4. hypothesis tree with rejected and surviving worlds;
5. proposition/proof packet;
6. diagnostic Dynare branch, if the block is implementable in isolation;
7. local claim registry with claim status;
8. chapter package draft;
9. critic review explicitly scoped to `chapter_package_candidate`;
10. live failure/remedy/outcome entry.

Hard gates:

- no Phase 10 final monograph until at least one chapter package is accepted;
- a review round counts only if it adds source evidence, derivation, proof, rejected/surviving
  world, diagnostic branch evidence, or chapter text;
- blocked status is allowed only after attempted research is recorded;
- critic acceptance must name target class;
- every failure must produce a tool/process requirement.

## Trial 2 Chapter Gate Contract

| Gate | Required evidence | Pass condition | Fail condition | Allowed status labels |
| --- | --- | --- | --- | --- |
| Source witness gate | PDF crops/hashes, text/OCR alternatives, manual transcription, source manifest links | Every equation/claim used in the chapter has a durable witness and confidence label | Any consequential equation relies only on unverified OCR/text | `source_witness_pass`, `source_witness_partial`, `source_witness_blocked` |
| Notation/timing gate | Typed symbol dictionary, timing incidence, normalization conventions | All chapter symbols and lags/leads used in derivation are typed or explicitly conjectural | Timing or normalization is silently assumed | `notation_pass`, `notation_partial`, `notation_blocked` |
| Primitive derivation gate | Objective/constraints, assumptions, derivation steps, proof obligations | Target equations are derived or demoted to explicit conjectures/worlds | A target equation is asserted without proof/citation/status | `derived`, `cited`, `conjecture`, `blocked_after_attempt` |
| Hypothesis tree gate | Competing worlds, tests, rejected/surviving branches | At least one surviving world or a precise blocked set exists with rejected alternatives recorded | Ambiguity is collapsed to one guessed interpretation | `world_survived`, `world_rejected`, `world_blocked` |
| Diagnostic branch gate | Optional `.mod`, assumptions, closure, diagnostics | Diagnostic branch is clearly labeled and results are traceable; no implementation claim overpromoted | Diagnostic `.mod` is called corrected/implementation-ready without gates | `diagnostic_only`, `implementation_candidate`, `implementation_blocked` |
| Chapter writing gate | Human-readable chapter with background, derivations, propositions, evidence, limitations | A reader can understand the block without reading raw logs | Chapter is primarily tables, logs, or artifact lists | `chapter_package_candidate`, `chapter_package_rejected`, `chapter_package_accepted` |
| Critic scope gate | Review prompt and target label | Reviewer judges the declared target and cannot accept a lower target as higher success | Blocked dossier acceptance is treated as thesis/chapter acceptance | `critic_scope_valid`, `critic_scope_invalid` |
| Failure/remedy live gate | Live entry with failure, remedy, execution, outcomes, tool requirement | Entry is complete before phase close | Failure is noted only as prose or omitted | `outcome_entry_complete`, `outcome_entry_incomplete` |

## Minimal Trial 2 Prompt Contract

Use this as the core of the next prompt:

```text
Run Trial 2 as a chapter-first AI-postdoc experiment. Pick one narrow model block. Do not assemble a
final monograph. Produce a source witness packet, notation/timing dictionary, primitive derivation,
hypothesis tree, proposition/proof packet, optional diagnostic Dynare branch, chapter package, critic
review, and live failure/remedy/outcome entry. Treat blocked dossier acceptance as a failed thesis
gate. Stop only for true safety, permission, destructive action, or unsupported final-claim vetoes.
```

## Tool Requirements Extracted From Trial 1

| Requirement | Required operation | Purpose | Minimum acceptable output | Failure output | Promotion gate supported | Regression fixture |
| --- | --- | --- | --- | --- | --- | --- |
| Evidence witness tooling | `create_equation_witness_packet` | Make paper equations auditable | crops, hashes, OCR alternatives, manual transcription slots, confidence labels | `source_witness_blocked` with missing page/crop reason | source witness gate | BGS pages 49, 50, 54-57 |
| Witness reliability | `score_witness_claim` | Prevent paper/YAML/code from becoming ground truth | reliability grade, allowed claim type, competing witnesses | `claim_unscored` with missing witness class | claim promotion gate | C.57, C.77, C.80 cards |
| Hypothesis management | `expand_anomaly_to_world_tree` | Turn ambiguity into testable worlds | worlds, assumptions, tests, expected failures, rejected/surviving labels | `world_tree_blocked` with missing discriminating evidence | hypothesis tree gate | C.75/C.76/C.77 branch set |
| Primitive derivation | `derive_standard_dsge_block` | Produce research substance from primitives | derivation packet, assumptions, proof obligations, equation mapping | `derivation_blocked_after_attempt` with exact missing primitive | primitive derivation gate | household C.52-C.57 |
| Branch diagnostics | `create_diagnostic_dynare_branch` | Test candidate worlds without overclaiming | `.mod`, symbol/timing diagnostics, residual status where admissible, branch report | `diagnostic_blocked` with closure/calibration gap | diagnostic branch gate | iter06/iter07 candidates |
| Chapter gate | `audit_chapter_package` | Separate evidence docket from chapter | accept/reject under thesis rubric with missing obligations | `chapter_package_rejected` with failed gate list | chapter writing gate | first Trial-2 chapter |
| Review scope | `enforce_critic_target_class` | Stop narrow review acceptance from being overpromoted | valid/invalid target-class decision | `critic_scope_invalid` | critic scope gate | blocked dossier vs thesis review |
| Outcome ledger | `update_failure_remedy_outcome` | Preserve experimental learning live | complete row with phase, remedy, evidence, G/R/T outcomes, next gate | `outcome_entry_incomplete` | per-phase closure gate | all Trial-2 phases |
| Drift detection | `detect_auditor_behavior_drift` | Detect auditing instead of researching | drift warning plus required research action | `drift_unresolved` | AI-postdoc behavior gate | Phase 10a blocked gate |

## Reconstruction Instructions

To reconstruct Trial 1:

1. Read this file.
2. Read `docs/FullRealLifeCaseStudy/README.md`.
3. Inspect sources and hashes in `docs/FullRealLifeCaseStudy/00_sources/source_manifest.md`.
4. Read the final status in `docs/FullRealLifeCaseStudy/08_reports/final_pilot_report.md`.
5. Read the failure taxonomy and remedy ledger in:
   - `docs/AIpostdoc/learning_notes/ai_postdoc_process_failure_ledger_2026-05-17.md`;
   - `docs/AIpostdoc/learning_notes/ai_postdoc_remedy_outcome_ledger_2026-05-17.md`.
6. Inspect candidate `.mod` branches in `docs/FullRealLifeCaseStudy/05_candidate_mods/`.
7. Inspect Phase 10a dossiers and review loops in:
   - `docs/FullRealLifeCaseStudy/03_research_dossiers/`;
   - `docs/FullRealLifeCaseStudy/09_review_loops/`.
8. Treat `docs/FullRealLifeCaseStudy/10_final_latex/` as a blocked evidence dossier, not a
   thesis-grade report.
