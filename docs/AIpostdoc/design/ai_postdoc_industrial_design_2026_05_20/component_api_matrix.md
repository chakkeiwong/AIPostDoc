# Component And API Matrix

Program: `ai_postdoc_industrial_design_2026_05_20`
Date: 2026-05-20

## Reader Contract

This matrix specifies buildable component contracts for a future AI-PostDoc
application. It does not claim these components are implemented in the current
repository unless explicitly marked as existing. Most are proposed services or
orchestrator modules derived from Trial-1 failures.

## Component Matrix

| Component | Status | Primary owner | Inputs | Outputs | Key states | Failure mode addressed | Acceptance test | Integration point |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Objective stack manager | Proposed orchestrator module | Codex/orchestrator | user goal, master program, phase plan, non-goals | active objective stack, promotion criterion, non-claim list | draft, active, revised, blocked | local planning mistaken for progress | phase close fails if artifact does not address active criterion | every phase start/end |
| Frontier controller | Proposed orchestrator module | Codex/orchestrator | node ledger, objective stack, evidence state, budget | selected node, child nodes, stop certificate, scoring update | select, expand, execute, review, requeue, stop | premature stopping and breadth-only search | no final response without valid stop certificate when frontier/budget remains | research execution loop |
| Stop-certificate state machine | Proposed orchestrator module | Codex/orchestrator | frontier state, permissions, budget, review status | success/blocked/paused certificate | success, budget exhausted, frontier empty, unsafe, review unavailable, user pause | chat-style handoff after naming next move | final stop rejected unless certificate names valid stop reason | final response and phase close |
| Reviewer-target router | Proposed orchestrator module | Codex/orchestrator | artifact class, requested verdict, review target | validated review prompt or rejection | valid, invalid, unavailable | Claude target drift | prompt rejected if target class cannot certify requested claim | every Claude Code call |
| Review availability recorder | Proposed orchestrator module | Codex/orchestrator | review command, stdout/stderr, exit status, timeout | review attempt record, fallback label | accepted, blocked, timeout, auth/network failure, internal-only | unrecorded reviewer fragility | every required review has named attempt artifact | review directory |
| Claim registry manager | Proposed tool/module | Orchestrator/author | manuscript text, artifact links, witness map, review records | claim table with support class and status | proved, cited, diagnostic, conjecture, review debt, blocked | ground-truth confusion and loose claims | substantive paragraph without claim mapping is rejected | chapter drafting and final review |
| Evidence fixture manager | Proposed ResearchAssistant-adjacent module | ResearchAssistant | source URLs/paths, files, hashes, permissions | source manifest, witness registry, no-source-needed certificate | collected, hashed, unavailable, permission-blocked | ephemeral `/tmp` evidence | deep run blocked until durable fixture or certificate exists | case-study initialization |
| Equation witness packet generator | Proposed ResearchAssistant tool | ResearchAssistant | PDF/page image, equation id, crop coordinates, OCR text | rendered crop, OCR alternatives, manual transcription slot, hash | complete, partial, no-witness | OCR text treated as equation truth | disputed equation requires image witness or no-witness certificate | source intake and derivation nodes |
| Witness reliability scorer | Proposed ResearchAssistant/DynareMCP module | ResearchAssistant + DynareMCP | paper/code/YAML/data/parser/runtime witnesses | reliability grades and conflict edges | consistent, conflict, weak, absent | treating witnesses as authorities | claim registry records witness class and conflicts | evidence-to-claim pipeline |
| Typed DSGE derivation service | Existing concept/proposed extension of MathDevMCP | MathDevMCP | primitives, assumptions, target equation, notation dictionary | derivation packet or missing-assumption certificate | derived, rejected, missing assumptions, unsupported | coefficient match substituted for derivation | target equation gets primitive derivation or exact blocker | research node execution |
| Equation provenance graph | Proposed cross-tool module | ResearchAssistant + DynareMCP | paper equations, YAML rows, `.mod` branches, runtime traces | graph of witnesses, transformations, conflicts | graph complete, partial, conflict, absent | hidden equation witness conflicts | every core equation has paper/YAML/branch/runtime witness status | model atlas and claim registry |
| Diagnostic `.mod` portfolio manager | Proposed DynareMCP module | DynareMCP | hypothesis world, branch assumptions, model source | diagnostic branch, branch report, promotion blockers | diagnostic, syntactic-pass, runtime-pass, blocked, retired | missing final correctness blocked diagnostics | branch cannot become implementation-ready without separate gates | DynareMCP branch testing |
| Source-value trace emitter | Proposed DynareMCP tool | DynareMCP | model branch, parameters, symbol list | symbol/value/source map or typed absence certificate | traced, transformed, absent, conflict | source-calibrated values missing | emits value/source/confidence or no-value certificate | branch and calibration review |
| Solved-state manifest generator | Proposed DynareMCP tool | DynareMCP | model branch, parser output, solved objects | ordered states, controls, shocks, helpers, leads/lags | complete, helper-blocked, no-manifest | data loading promoted to observation readiness | rejects hidden helper dependencies | data/likelihood gate |
| Observation matrix generator | Proposed DynareMCP + ResearchAssistant tool | DynareMCP + ResearchAssistant | solved-state manifest, observables, data contract | observation rows, blocked rows, measurement limits | draft, complete, blocked | CSV/YAML subset mistaken for likelihood readiness | row-by-row observable-to-state map with units/covariance roles | likelihood readiness gate |
| Artifact-to-chapter integrator | Proposed authoring module | Orchestrator/author | node artifacts, chapter plan, claim registry | insertion plan, appendix routing, gap matrix | main text, table/proof, appendix, blocked | artifacts failed to become prose | artifact cannot enter final package without chapter role | thesis/document synthesis |
| Thesis snapshot compiler | Proposed orchestrator module | Codex/orchestrator | current thesis source, operation range, artifacts | snapshot `.tex`, PDF, build log | built, failed, no-base | late discovery of thesis drift | 50+ operation run cannot stop without snapshot package | long research runs |
| Thesis trajectory evaluator | Proposed critic/orchestrator module | Claude Code + orchestrator | thesis snapshot, gap matrix, claim delta | trajectory review, scoring feedback | improved, weak, failed, direction-reset | local artifact optimization | two weak snapshots force score/direction reconsideration | checkpoint review |
| Requirement extractor | Proposed orchestrator module | Codex/orchestrator | blocker, failure note, phase log | requirement, no-requirement certificate, regression fixture | requirement, no-tool-needed, duplicate | tool lessons stayed anecdotal | phase close fails if blocker lacks requirement disposition | phase close and final report |
| Human PI checkpoint router | Proposed governance module | Orchestrator + human PI | evidence memo, unresolved judgment, risk class | PI question, recommendation, options, deferred note | ask, defer, blocked | asking humans too early or too late | human question requires evidence memo unless safety/permission issue | high-level judgment gates |

## Minimal API Schemas

### Review Target Router

```yaml
review_request:
  artifact_paths: []
  artifact_class: string
  requested_verdict: string
  target_class: string
  allowed_verdicts: []
  forbidden_promotions: []
  reviewer_role: string
  stop_if_unavailable: boolean
```

Acceptance: reject if `requested_verdict` is stronger than `target_class`.

### Claim Registry Entry

```yaml
claim:
  claim_id: string
  text_location: string
  support_status: proved|cited|diagnostic|conjecture|review_debt|blocked
  witness_classes: []
  source_paths: []
  derivation_paths: []
  reviewer_targets: []
  forbidden_promotions: []
```

Acceptance: every substantive design or research claim in main text maps to a
registry entry or is explicitly marked as non-claim/background.

### Stop Certificate

```yaml
stop_certificate:
  stop_type: success|budget_exhausted|frontier_empty|unsafe|out_of_scope|review_unavailable|user_pause
  active_objective: string
  frontier_status: string
  required_artifacts: []
  missing_artifacts: []
  review_status: string
  next_smallest_unblocker: string
```

Acceptance: final response is invalid if `stop_type` is absent while executable
frontier nodes remain.

## Implementation Priority

1. Thin orchestrator schemas: objective stack, review router, stop certificate,
   claim registry, and requirement extractor.
2. Authoring/trajectory tools: artifact-to-chapter integrator and thesis
   snapshot package generator.
3. Evidence tools: source fixture manager and equation witness packets.
4. Domain tools: typed DSGE derivation, provenance graph, diagnostic `.mod`
   portfolio, solved-state manifest, and observation matrix generator.

The priority order favors low-cost controls that prevent Trial-1 proxy-success
failures before deeper domain automation.
