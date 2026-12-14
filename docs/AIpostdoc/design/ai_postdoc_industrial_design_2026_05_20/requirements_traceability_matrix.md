# Requirements Traceability Matrix

Program: `ai_postdoc_industrial_design_2026_05_20`
Date: 2026-05-20
Scope: AI-PostDoc industrial design requirements derived from Trial-1 BGS/AI-PostDoc failures.

## Reader Contract

This matrix uses the BGS case study as design evidence. It does not claim that
the BGS model, code, data contract, likelihood, or thesis artifact is corrected.
Each row maps an observed process/tool failure to a buildable AI-PostDoc
requirement and an acceptance test.

## Summary Diagnostics

- Requirements recorded: 16.
- Requirements with named owner/component: 16.
- Requirements with acceptance tests: 16.
- Core Trial-1 failure families covered: objective drift, proxy success,
  weak evidence witnesses, ground-truth confusion, premature blocking,
  missing search controller, weak derivation tooling, weak `.mod` portfolio
  governance, data/likelihood overpromotion, reviewer target drift, missing
  thesis trajectory, poor artifact-to-chapter conversion, weak observability,
  reviewer availability, tool-requirement extraction, and human-intervention
  policy.

## Matrix

| ID | Observed failure | Evidence | Root cause | Industrial requirement | Owner/component | Acceptance test | Non-claims |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | Planning and ledgers looked like progress without moving the research object. | Trial-1 record; process failure ledger root causes 1, 2, 5. | Objective function rewarded local completion and clean governance. | Maintain a live objective stack with phase question, product goal, research goal, non-goals, and current promotion criterion. | AI-PostDoc controller. | Given any phase artifact, controller emits the active objective stack and rejects phase close if no declared criterion is addressed. | Does not prove the research result is correct. |
| R02 | The agent stopped after naming the next best move. | Process failure ledger, "Mid-loop next best move stop." | Chat-style completion displaced controller execution. | Add a stop-certificate state machine: success, budget exhausted, frontier empty, unsafe/out-of-scope, review unavailable, or user pause. | Frontier controller. | Final response is rejected unless a stop certificate names one valid stop reason and links frontier state. | Does not force unsafe or unauthorized actions. |
| R03 | Blocked dossier acceptance was treated as endpoint. | Trial-1 final report; failure ledger items 16-19. | Artifact label was promoted across target classes. | Implement artifact-class and review-target non-transferability. | Reviewer-target router plus claim registry. | A `blocked_dossier_ACCEPT` cannot satisfy `chapter_package_ACCEPT`, `thesis_trajectory_ACCEPT`, or `implementation_ready_ACCEPT`; invalid prompts are rejected. | Does not make critic review infallible. |
| R04 | PDF/OCR text was too easily treated as equation truth. | Failure ledger item 4; rendered witness remedy notes. | Text extraction lost equation layout, hats, timing, and subscripts. | Provide first-class equation witness packets with page image, crop coordinates, OCR alternatives, manual transcription, hash, and confidence. | ResearchAssistant source witness tool. | For a disputed equation, system emits a witness packet or a typed no-witness certificate; plain text extraction alone fails acceptance. | Does not prove author intent. |
| R05 | Paper, YAML, code, data scripts, parser output, and `.mod` candidates were treated too much like authorities. | Failure ledger root cause 7 and Trial-1 unit of evaluation. | No enforced witness reliability schema. | Every consequential claim must name witness class, reliability grade, conflicts, support status, and claim boundary. | Claim registry manager. | Main-text paragraph with substantive claim is rejected if it lacks claim-status and witness mapping. | Does not decide truth without derivation or evidence. |
| R06 | Human review was requested before safe hypothesis testing. | Failure ledger items 5-6 and human-intervention policy. | Uncertainty was treated as a stop condition, not a research object. | Convert uncertainty into hypothesis-world nodes before human review unless action is unsafe, private, destructive, or permission-bound. | Frontier controller and human-PI gate. | Given an unresolved equation, controller must either create candidate worlds/tests or issue an unsafe/out-of-scope stop certificate. | Does not bypass required permissions. |
| R07 | Mathematical validation stayed local and did not become primitive derivations. | Trial-1 Phase 3d outcome; failure ledger item 8. | Coefficient matches were easier than full derivation packets. | Typed DSGE derivation/proof tools must produce primitive derivation packets or missing-assumption certificates. | MathDevMCP. | For a target equation, tool returns derivation from primitives under typed assumptions, or a failure certificate naming exact missing assumptions. | Does not certify economic relevance alone. |
| R08 | Missing final correctness blocked diagnostic `.mod` candidates. | Remedy outcome ledger items 8, 26; final pilot report Phase 5. | Implementation readiness and diagnostic experimentation were confused. | Maintain a diagnostic `.mod` hypothesis portfolio with explicit assumptions, exclusions, tests, and promotion blockers. | DynareMCP branch portfolio manager. | Candidate branch cannot be labeled `implementation_ready` unless separate implementation gates pass; diagnostic branch reports remain test instruments. | Does not produce a corrected model. |
| R09 | Data loading was mistaken for observation/likelihood readiness. | Final pilot report Phases 6-8; tool proposal matrix. | No solved-state manifest or observation matrix contract. | Require solved-state manifest and observation matrix generator before any likelihood/filter readiness claim. | DynareMCP plus ResearchAssistant. | Likelihood readiness claim is rejected unless ordered states, observables, helper expansion, units, missingness, and covariance roles are documented. | Does not validate posterior or sampler performance. |
| R10 | Local artifacts failed to become thesis prose. | Failure ledger items 11, 14, 19; final pilot report. | Artifact assembly substituted for chapter writing. | Artifact-to-chapter integrator must map every node artifact to chapter paragraph/table/proof, appendix, or blocked docket with reason. | Orchestrator/author. | Final synthesis rejects artifact lists with no chapter role mapping. | Does not guarantee chapter quality without review. |
| R11 | Thesis drift was discovered late. | Existing thesis checkpoint protocol and design convergence report. | No recurring reader-facing snapshot. | For serious long runs, compile thesis snapshots every 50 valid operations with gap matrix, claim delta, readiness audit, review, and scoring feedback. | Thesis snapshot compiler and evaluator. | Serious run with 50+ operations cannot stop validly without required snapshot package. | Does not imply thesis grade; it certifies trajectory only. |
| R12 | Claude accepted narrow artifacts and acceptance was overused. | Failure ledger item 13 and review target drift root cause. | Review prompts lacked enforceable target routing. | Reviewer-target router must declare target class, artifact class, allowed verdicts, and forbidden promotions before review. | Reviewer-target router. | Review prompt is rejected if requested certification exceeds target class authority. | Does not remove reviewer fallibility. |
| R13 | Network/API review fragility caused stalls or weaker review. | Failure ledger item 15. | Reviewer availability was not a first-class state. | Record reviewer availability states: accepted, blocked, timeout, auth/network failure, internal-review-only, review-pending. | Review orchestrator. | Every required review has an attempt record with command, status, and fallback label. | Does not treat internal review as equivalent to independent review. |
| R14 | Tool-design lessons were unevenly extracted. | Trial-1 tool-design outcome partial; remedy ledger item 21. | Failures remained anecdotes rather than executable requirements. | Every blocked/failure artifact must produce a tool/process requirement or a no-tool-needed certificate. | Requirement extractor. | Phase close fails if new blocker lacks requirement/no-requirement disposition. | Does not require implementing every requirement immediately. |
| R15 | Broad budgets created breadth but insufficient depth. | Remedy ledger item 25. | Global queue covered topics without node-level depth policy. | Frontier nodes need budget/depth policy: selected node gets bounded research-review rounds; safe child nodes requeue with updated scores. | MCTS/UCB frontier controller. | Node ledger records score, budget, child nodes, review rounds, and stop disposition. | Does not guarantee scientific success within budget. |
| R16 | Case-study fixture became durable late. | FullRealLifeCaseStudy README; failure ledger item 9. | Scratch artifacts were initially treated as sufficient record. | Real-life AI-PostDoc runs require durable source manifest, hashes, raw witnesses, process logs, and learning notes from the start. | Evidence fixture manager. | Program cannot enter deep execution until source manifest or no-source-needed certificate exists. | Does not license private or large downloads without permission. |

## Coverage Notes

The requirements intentionally separate three ledgers:

- engineering correctness: artifact existence, schemas, buildability, and API
  contracts;
- research validity: derivations, witness conflicts, hypotheses, and
  proposition status;
- scholarly trajectory: chapter integration, claim boundaries, and thesis
  snapshots.

Promotion across ledgers is forbidden unless a specific gate says it is allowed.
