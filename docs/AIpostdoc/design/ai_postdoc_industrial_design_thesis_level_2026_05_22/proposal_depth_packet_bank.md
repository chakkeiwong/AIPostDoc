# Proposal-Depth Packet Bank

Date: 2026-05-22

Target class: `thesis_level_ai_postdoc_industrial_design_phase3_packet_bank`

Status: `phase3_packet_bank_candidate_pending_claude_review`

Inputs:

- accepted Phase 1 corpus ledger:
  `docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_21/corpus_disposition_ledger.md`;
- accepted Phase 2 standard and gate:
  `thesis_level_industrial_design_standard.md`;
- accepted Phase 2 replay gate:
  `phase2_replay_gate_evaluation.md`.

## Scope

This packet bank converts the accepted 200-row corpus ledger into design
mechanism candidates for the thesis-level industrial-design monograph. A packet
is not a fulfilled body integration. It becomes fulfilled only when a later
chapter develops the mechanism in reader-facing prose and the Phase 6 packet
fulfillment audit records body span, mechanism type, enforcement hook,
name-only rejection rationale, and local claim boundary.

## Acceptance Invariants

- Minimum packets: 25.
- Every packet names case evidence from the accepted ledger.
- Every packet contains failure anatomy, design mechanism, worked scenario,
  tradeoffs, enforcement hook, and claim boundary.
- Packets are distinct. Rewording the same governance idea under a new name
  does not count.
- No packet claims BGS scientific correctness, corrected model status,
  implementation readiness, production readiness, thesis progress, or
  monograph completion.

## Packet Index

| packet_id | mechanism | primary corpus families | target chapters |
| --- | --- | --- | --- |
| PDP-01 | Objective-output contract manager | failure ledger, final reports, old design artifacts | Ch. 1, 5, 16 |
| PDP-02 | Decision Kernel game-tree planner | planning records, run records, design artifacts | Ch. 5, 6 |
| PDP-03 | Clear-blocker certificate router | run records, branch reports, stopguard nodes | Ch. 6, 8 |
| PDP-04 | Execution Persistence frontier controller | remedy ledger, stop records, Phase 1 ledger | Ch. 6, 7, 16 |
| PDP-05 | Review-target router | Claude reviews, dossier reviews, final reports | Ch. 8, 17 |
| PDP-06 | Claim registry and support-status router | proposition packets, critic reviews, source manifest | Ch. 9, 10 |
| PDP-07 | Source witness packet service | source manifest, rendered witnesses, equation crops | Ch. 9 |
| PDP-08 | Typed notation and timing dictionary | notation tree, source dependencies, rendered witnesses | Ch. 9, 10 |
| PDP-09 | Primitive proof-obligation ledger | household, banking, real-side dossiers | Ch. 10 |
| PDP-10 | Diagnostic `.mod` candidate portfolio | branch scorecards, branch reports, Dynare gate packet | Ch. 11 |
| PDP-11 | Branch promotion firewall | candidate portfolio, broad branch, steady-vector gate | Ch. 11, 17 |
| PDP-12 | Hypothesis-world frontier scheduler | alternative worlds, SDF rankings, C.77 worlds | Ch. 7, 11 |
| PDP-13 | OBC semantic/runtime inspector | OBC dossiers, OBC deep nodes, runtime contract | Ch. 12, 13 |
| PDP-14 | Data and observation contract builder | data dossiers, CSV witness, observation packets | Ch. 12 |
| PDP-15 | Likelihood readiness gate | TFP readiness, state-order certificate, covariance limits | Ch. 12 |
| PDP-16 | Cross-MCP evidence-status schema | cross-MCP gaps, tool-design dossiers | Ch. 13 |
| PDP-17 | Tool-design requirement extractor | DynareMCP, MathDevMCP, ResearchAssistant gaps | Ch. 13 |
| PDP-18 | Artifact disposition and body-fulfillment integrator | Phase 1 ledger, Phase 2 gate | Ch. 14, 16 |
| PDP-19 | Chapter-package admission gate | dossier admissions, prototype sections | Ch. 15 |
| PDP-20 | Quantitative dominance and anti-padding gate | 36-page brief, Phase 2 standard | Ch. 16 |
| PDP-21 | Claim-boundary audit system | nonclaim certificates, review records | Ch. 16, 18 |
| PDP-22 | Human-PI intervention policy | review unavailability, permission rules, blocker taxonomy | Ch. 8, 17 |
| PDP-23 | Reset memo and run-manifest system | reset memos, run records, final reports | Ch. 17 |
| PDP-24 | Failure/remedy/outcome learning ledger | failure ledger, remedy ledger, run records | Ch. 3, 4 |
| PDP-25 | Thesis-level review protocol | Phase 2 gate, Claude reviews, repair plan | Ch. 17, 18 |

## PDP-01: Objective-Output Contract Manager

Case evidence: ART-001, ART-003, ART-005, ART-008, ART-009.

Failure anatomy: Trial 1 and the first industrial-design rewrites repeatedly
completed visible artifacts while missing the real target. A blocked dossier, a
compiled PDF, or a checklist-complete chapter was treated as local success even
when the reader-facing objective was a thesis-grade chapter or industrial
design monograph.

Design mechanism: every serious task begins with a typed
`objective_output_contract` containing output kind, intended reader, prior
state, required delta, fake-progress modes, validation target, and non-claims.
The contract is stored beside the plan and later audits compare actual body
delta against the contract.

Worked scenario: if asked to "improve the industrial design PDF," the manager
rejects a generic rewrite plan until it names the new dated output, the
reader-facing delta over the 36-page medium brief, required corpus use, and
review target. It blocks "PDF exists" as sufficient evidence.

Tradeoffs: the contract adds overhead for serious tasks, but it prevents the
largest cost: producing plausible artifacts at the wrong target class.

Enforcement hook: Decision Kernel validation requires an objective-output
contract for serious tasks; Phase 6 audits require body-delta evidence.

Claim boundary: a satisfied contract can certify only the named target. It
does not certify BGS correctness, implementation readiness, or thesis progress.

## PDP-02: Decision Kernel Game-Tree Planner

Case evidence: ART-024, ART-065, ART-073, ART-074, Phase 2 accepted standard.

Failure anatomy: the old agent often moved from action to artifact without
testing whether the first action was the right branch. Linear "plans" pretended
to be tree reasoning and skipped possible issues, repairs, and second-order
failure modes.

Design mechanism: the Decision Kernel requires at least three candidate
actions for serious tasks unless a valid clear-blocker certificate exists. Each
candidate has first-order issues, solutions, second-order issues, and
solutions. Branch scores include contract satisfaction, substance gain,
information gain, false-success risk, reversibility, and babysitting risk.

Worked scenario: when choosing between full rewrite, addendum, or
chapter-slice-first execution, the kernel prunes immediate full rewrite because
it maximizes artifact speed while preserving thin-PDF risk. It selects a
phase-gated path because standards, packets, and prototypes reduce false
success before scaling.

Tradeoffs: explicit branching slows the first hour of a task. The design
therefore scopes it to serious research/design/thesis tasks and allows clear
blocker bypass only under strict factual evidence.

Enforcement hook: `src/dynaremcp/decision_kernel.py` blocks missing candidate
actions, fake clear blockers, target-transfer promotions, and design-outline
substance gaps.

Claim boundary: a valid plan admits execution. It does not certify the output.

## PDP-03: Clear-Blocker Certificate Router

Case evidence: ART-034, ART-064, ART-088, ART-095, ART-189.

Failure anatomy: uncertainty, difficulty, and broad workload were repeatedly
tempting stop reasons. In the BGS case, some blockers were real, such as
missing state order or missing primitive derivations, while other "blockers"
were really executable frontier work.

Design mechanism: a clear-blocker certificate must name blocker type,
alternatives checked, why all meaningful progress is blocked, minimal
unblocker, and false-progress risk if continued. Allowed blocker types are
permission, credential, missing artifact, objective conflict, external
dependency, safety, write access, or review unavailable with no independent
safe work.

Worked scenario: "I do not know whether C.77 is aggregate or bank-held" is not
a blocker; it becomes a hypothesis-world frontier. "The required source PDF is
absent and no local witness contains the equation" can be a blocker if the
alternatives have been checked.

Tradeoffs: strict certificates prevent lazy stopping but can overconstrain a
task if the system cannot represent partial progress. The remedy is to create
frontier nodes rather than weaken blocker semantics.

Enforcement hook: Decision Kernel clear-blocker validation plus Execution
Persistence stop-certificate checks.

Claim boundary: a valid blocker protects against false progress; it does not
convert incomplete work into success.

## PDP-04: Execution Persistence Frontier Controller

Case evidence: ART-002, ART-034, ART-044, Phase 1 acceptance report, execution
persistence fixtures.

Failure anatomy: after the Decision Kernel repair, the agent could still stop
mid-execution with honest partial progress. The Phase 1 corpus ledger earlier
stopped after a small tranche even though safe row-inspection frontier remained.

Design mechanism: execution state contains budget contract, frontier queue,
stop certificate, failed-gate repair policy, and invalid stop reasons. A final
answer is blocked while safe executable frontier and budget remain.

Worked scenario: after Phase 2 is accepted, the controller marks Phase 3 packet
bank as active frontier. It does not ask the user "what next?" because the
master program already defines the next safe action.

Tradeoffs: persistence risks continuing along a flawed plan. The controller
therefore treats "evidence current plan would produce false progress" as a true
blocker and requires gate repair when failures are known.

Enforcement hook: `src/dynaremcp/execution_persistence.py` blocks large
workload, tediousness, uncertainty, review unavailable with independent work,
and failed gate with known repair.

Claim boundary: persistence certifies continuation discipline, not quality of
the eventual monograph.

## PDP-05: Review-Target Router

Case evidence: ART-010, ART-035, ART-036, ART-043, ART-076, ART-080, ART-092,
ART-094.

Failure anatomy: Claude or critic acceptance under a narrow target was easily
mistaken for stronger progress. Blocked-dossier acceptance, packet-bank
acceptance, prototype acceptance, and medium-design acceptance can all be true
while thesis-level acceptance remains false.

Design mechanism: every review request declares target class, artifacts under
review, explicit vetoes, and non-claims. Review records store the target and a
`non_transfer` clause. A later audit rejects any promotion from narrower review
to stronger target.

Worked scenario: Claude accepts Phase 3 packets. The router records
`accepted_for_packet_bank_only`, unlocks Phase 4 blueprint/prototype work, and
blocks "monograph progress" language until body fulfillment and Phase 7 review.

Tradeoffs: target routing can feel pedantic, but it prevents the exact failure
where the 36-page document was accepted under a weaker standard.

Enforcement hook: Decision Kernel semantic vetoes, Phase 2 review-transfer
replay, and Phase 6 claim-boundary audit.

Claim boundary: external acceptance is evidence about the review target only.

## PDP-06: Claim Registry And Support-Status Router

Case evidence: ART-011, ART-012, ART-019, ART-020, ART-087, ART-090.

Failure anatomy: local propositions were sometimes strong but parent claims
remained blocked. Without a registry, an agent can silently promote "C.56 local
mapping admitted" into "household chapter solved" or "banking subclaim
admitted" into "BGS banking block corrected."

Design mechanism: every claim receives a support status: unsupported,
hypothesis, local proposition, diagnostic evidence, chapter input, blocked
parent, or forbidden promotion. The registry records source artifacts,
derivation obligations, critic status, and allowed monograph use.

Worked scenario: the registry admits C.57 non-equivalence as a local result
while preserving the household chapter as blocked pending primitive
normalization. A chapter can use the local fact only inside the claim boundary.

Tradeoffs: the registry is detailed work. It is cheaper than repairing a
monograph that has woven local facts into false parent conclusions.

Enforcement hook: chapter-package admission requires registry status for every
substantive claim; Phase 6 claim-boundary audit scans local promotions.

Claim boundary: registry status is not scientific proof beyond the recorded
evidence.

## PDP-07: Source Witness Packet Service

Case evidence: ART-007, ART-098, ART-100, ART-101, ART-179.

Failure anatomy: source evidence was spread across paper text, YAML, MATLAB
scripts, CSV files, rendered crops, and metadata. Agents were tempted to use
one witness as authority or to infer source support from nearby artifacts.

Design mechanism: a source witness packet records source path, hash or
provenance, extracted line or rendered crop, witness role, caveats, parser
confidence, relation to competing witnesses, and claims it can and cannot
support.

Worked scenario: for C.57, the service stores rendered `h*gamma`, YAML
`h/gamma`, prior algebra, and the non-equivalence certificate. It forbids an
agent from deciding the paper is wrong without the higher-level typo gate.

Tradeoffs: witness packets may slow early research, but they turn fragile
screen-reading and parser fragments into auditable evidence.

Enforcement hook: claim registry cannot promote source-backed claims without
witness packets; ResearchAssistant requirements include page/crop rendering.

Claim boundary: witness packets support evidence roles, not automatic truth.

## PDP-08: Typed Notation And Timing Dictionary

Case evidence: ART-024, ART-033, ART-085, ART-173, ART-175.

Failure anatomy: BGS ambiguities around symbols, timing, growth
normalization, SDF convention, and aggregate versus bank-held objects could not
be resolved by choosing a convenient convention. Premature convention choice
creates hidden assumptions.

Design mechanism: a typed dictionary stores symbol, equation neighborhood,
timing, units, branch worlds, upstream/downstream dependencies, and unresolved
normalization debt. Dictionary entries can be branch-conditioned rather than
single-valued.

Worked scenario: C.75 sign evaluation depends on C.53, C.57, C.74, C.75, and
SDF convention. The dictionary blocks a one-line sign verdict and creates a
dependency graph with tests for SDF worlds.

Tradeoffs: branch-conditioned dictionaries are more complex than a glossary,
but they keep the agent from hiding unresolved model choices in prose.

Enforcement hook: proof-obligation ledger and branch scheduler consume typed
dictionary entries before admitting chapter claims.

Claim boundary: a dictionary records alternatives; it does not settle them.

## PDP-09: Primitive Proof-Obligation Ledger

Case evidence: ART-030, ART-031, ART-039, ART-046, ART-047, ART-180, ART-187.

Failure anatomy: local algebra, standard DSGE templates, and source-adjacent
facts sometimes improved understanding but did not close primitive derivation
debt. Without a ledger, agents blur "attempted derivation" and "proved from
primitive assumptions."

Design mechanism: each proof obligation records primitive assumptions,
equation target, known local propositions, missing derivation steps, witness
dependencies, theorem/tool requirements, and allowed writing status.

Worked scenario: household FOC work admits a plausible portfolio-cost route
but keeps exact C.52-C.57 derivation blocked until multiplier normalization and
growth convention are resolved.

Tradeoffs: the ledger may label many sections blocked. That is correct; the
industrial design should expose proof debt rather than write around it.

Enforcement hook: chapter-package gate rejects chapters whose central claims
lack proof-obligation status.

Claim boundary: proof-obligation progress can be design evidence without
proving the BGS model.

## PDP-10: Diagnostic `.mod` Candidate Portfolio

Case evidence: ART-014, ART-023, ART-055 through ART-072, ART-077 through
ART-080.

Failure anatomy: diagnostic `.mod` branches were valuable microscopes, but
parse, timing, source parity, or residual smoke could be mistaken for
implementation readiness.

Design mechanism: a candidate portfolio stores branch purpose, included and
excluded mechanisms, source support, residual/smoke results, closure
reductions, promotion blockers, and allowed use. Branches are ranked for
diagnostic value, not correctness.

Worked scenario: the broad 75/75 YAML-parity branch can be used to inspect
equation inventory and timing, but it remains non-ready because OBC runtime,
data, likelihood, TFP, and calibration validation are outside the branch.

Tradeoffs: maintaining non-promoted branches costs space and review effort.
The benefit is a research instrument portfolio instead of one false champion.

Enforcement hook: branch promotion firewall and Phase 6 claim-boundary audit.

Claim boundary: diagnostic branch success is not a corrected Dynare model.

## PDP-11: Branch Promotion Firewall

Case evidence: ART-027, ART-061, ART-072, ART-198, ART-200.

Failure anatomy: branch count, source parity, residual smoke, and steady-vector
placeholders are attractive promotion proxies. The case showed that these can
all pass while implementation readiness remains false.

Design mechanism: the firewall defines promotion badges: source witnessed,
parse valid, timing plausible, residual smoke diagnostic, closure declared,
OBC semantics inspected, data contract local, likelihood blocked,
implementation-ready forbidden. Promotion requires all badges relevant to the
target; missing badges become blockers.

Worked scenario: a steady vector with zeros may reduce residuals but cannot
promote a source-calibrated `.mod` until timing, closure, OBC, state order, and
calibration provenance pass.

Tradeoffs: the firewall rejects impressive demos. That is the point: it keeps
demos useful as diagnostics without letting them become product claims.

Enforcement hook: candidate branch scorecards and implementation-readiness
audit vetoes.

Claim boundary: a branch may be best available and still not implementation
ready.

## PDP-12: Hypothesis-World Frontier Scheduler

Case evidence: ART-006, ART-024, ART-042, ART-057, ART-073, ART-174.

Failure anatomy: ambiguity was often treated as either a stop condition or a
reason to ask the supervisor. The full case study showed a better behavior:
turn ambiguity into competing worlds with evidence tests.

Design mechanism: the scheduler maintains worlds, score factors, tests,
expected information gain, dependency edges, promotion/pruning conditions, and
review-debt status. It chooses the next safe world test rather than the
nearest prose action.

Worked scenario: C.77 has bank-held, aggregate shortcut, special-case alias,
source-generation artifact, and bug worlds. The scheduler tests source and
runtime consequences before permitting any bug claim.

Tradeoffs: multiple worlds can expand quickly. The scheduler prunes dominated
worlds only with recorded evidence and keeps review-debt worlds for regression
when needed.

Enforcement hook: Decision Kernel branch scoring plus frontier queue state.

Claim boundary: world ranking is not final truth.

## PDP-13: OBC Semantic/Runtime Inspector

Case evidence: ART-021, ART-028, ART-091, ART-092, ART-196 through ART-199.

Failure anatomy: max-rule mathematics, product-zero diagnostics, placeholder
branches, and literal max implementations were mixed together. Local semantics
could pass while runtime behavior and regime correctness remained blocked.

Design mechanism: the OBC inspector stores constrained variable, shadow rate,
lower bound, semantic target, regime inequalities, complementarity product,
crossing-bound fixtures, runtime status, and solver trace requirements.

Worked scenario: a product-zero fixture passes complementarity product but can
assign the wrong branch without inequality metadata. The inspector rejects
runtime readiness until both product and regime conditions are tested.

Tradeoffs: typed OBC metadata is heavier than a single equation replacement.
The cost is justified because wrong-regime behavior is a high-risk silent
error.

Enforcement hook: OBC fixture badge matrix and wrong-branch replay
counterexample.

Claim boundary: OBC mathematical semantics do not certify runtime readiness.

## PDP-14: Data And Observation Contract Builder

Case evidence: ART-015, ART-022, ART-029, ART-048, ART-053, ART-188, ART-191,
ART-192, ART-195.

Failure anatomy: the case discovered a delimiter bug, row-level CSV facts, and
observable mapping evidence while still blocking raw-source parity and
likelihood readiness. Data artifact existence was not enough.

Design mechanism: the builder records data source, vintage, frequency,
transform script, row window, column roles, auxiliary columns, intercept
policy, state/helper loadings, missingness, and local/production status.

Worked scenario: final CSV evidence can support "187 quarterly rows with
bounded missingness scan" while still blocking production data parity because
raw files, hash manifest, fill/drop policy, and transform traces are absent.

Tradeoffs: a layered contract may seem slower than reading the CSV directly.
It prevents one-row check confidence from becoming likelihood claims.

Enforcement hook: data admission gate and observation-map candidate audit.

Claim boundary: local final-data evidence is not production data readiness.

## PDP-15: Likelihood Readiness Gate

Case evidence: ART-016, ART-095, ART-189, ART-194.

Failure anatomy: TFP and likelihood readiness were tempting because pieces of
data and model structure existed. The case repeatedly showed missing solved
state order, transition, shock coordinates, observation expansion, covariance,
and reference filter targets.

Design mechanism: the gate requires closed model status, state vector order,
transition matrices, shock coordinates, observation mapping, covariance
policy, missing-data policy, reference likelihood/filter, and validation
target before any likelihood readiness claim.

Worked scenario: a diagnostic covariance candidate may be admitted as local
scale evidence but cannot produce a production likelihood claim without state
space and reference filter evidence.

Tradeoffs: this gate blocks seductive downstream claims. It keeps the
industrial design honest about what the AI-PostDoc can and cannot conclude.

Enforcement hook: claim-boundary audit vetoes any local chapter sentence that
promotes data artifacts into likelihood readiness.

Claim boundary: this packet does not build a likelihood.

## PDP-16: Cross-MCP Evidence-Status Schema

Case evidence: ART-018, ART-105, ART-171, ART-183.

Failure anatomy: evidence moved across ResearchAssistant, MathDevMCP,
DynareMCP, data tools, and reviewers without a single status language. Local
success in one tool could be misunderstood by another.

Design mechanism: a shared evidence-status schema records artifact role,
support status, target class, required next operation, blocker type, review
scope, permission status, and non-transfer boundary. Each MCP publishes and
consumes the same status vocabulary.

Worked scenario: MathDevMCP certifies an alpha-renamed identity after failing
on symbol `gamma`. The schema records this as proof-tool capability evidence
and symbol-sanitizer requirement, not as BGS derivation completion.

Tradeoffs: shared schemas need governance. Without them, tool outputs become
ambiguous natural-language claims.

Enforcement hook: cross-MCP orchestration tests and tool-design requirement
extractor.

Claim boundary: schema agreement does not imply scientific agreement.

## PDP-17: Tool-Design Requirement Extractor

Case evidence: ART-017, ART-081 through ART-083, ART-102 through ART-104,
ART-183.

Failure anatomy: the case produced many useful tool lessons, but earlier
documents did not convert enough of them into concrete product requirements.
As a result, design chapters stayed at policy level.

Design mechanism: the extractor turns each failure into a requirement with
source artifact, old behavior, required tool operation, API/schema contract,
acceptance test, blocked claim, and target MCP.

Worked scenario: the gamma symbol proof gap becomes a MathDevMCP requirement:
symbol sanitizer or reserved-name adapter, fixture with `gamma`, fallback
alpha-renaming record, and proof-boundary non-claim.

Tradeoffs: extraction can overgenerate tickets. The monograph must group
requirements by mechanism and keep rejected alternatives.

Enforcement hook: Phase 6 tool requirement fulfillment audit and future MCP
issue templates.

Claim boundary: requirement extraction is not implementation.

## PDP-18: Artifact Disposition And Body-Fulfillment Integrator

Case evidence: accepted Phase 1 ledger, ART-001 through ART-200, Phase 2 gate.

Failure anatomy: a large ledger can become another checklist if entries are
not converted into visible reader-facing body deltas. Phase 1 acceptance is
therefore necessary but not sufficient.

Design mechanism: every `integrate_now` row receives a planned body location,
delta type, design consequence, and fulfillment status. Phase 6 audits only
count rows with body span and consequence. Corpus-family distribution is
computed over fulfilled integrations, not proposed rows.

Worked scenario: ART-200 is not counted because it exists in the ledger. It
counts only if a Dynare promotion gate section uses the steady-vector lesson to
define a promotion firewall and local non-claim.

Tradeoffs: fulfillment tracking is tedious, but it is the defense against
copying 200 rows into an appendix and calling it integration.

Enforcement hook: disposition fulfillment audit with family concentration
guard.

Claim boundary: fulfilled integration supports design argument, not BGS truth.

## PDP-19: Chapter-Package Admission Gate

Case evidence: ART-084 through ART-097, ART-167, ART-177, ART-186.

Failure anatomy: partial sections and local dossiers can be useful, but a
chapter can still lack required evidence, derivations, witnesses, or synthesis.
No admitted chapter package means no final monograph.

Design mechanism: a chapter package contains objective tie, claim registry,
source witnesses, proof obligations, packet fulfillments, failure translations,
worked scenarios, tradeoffs, claim-boundary audit, and review target. Missing
core components block main-chapter admission or force blocked-docket placement.

Worked scenario: a partial household section can inform a prototype chapter,
but full chapter admission remains blocked until the package records which
household claims are local, which are blocked, and how the chapter uses them.

Tradeoffs: admission gates may reject readable prose. That is appropriate
when the prose is not evidence-complete for its target.

Enforcement hook: Phase 4 prototype review and Phase 6 chapter audits.

Claim boundary: chapter-package admission certifies document readiness only
under the stated target.

## PDP-20: Quantitative Dominance And Anti-Padding Gate

Case evidence: ART-008, ART-009, ART-010, Phase 2 standard and replay gate.

Failure anatomy: the 36-page medium brief was better than the thin PDF but
still not thesis-level. Future 150-page outputs could also fail if they reach
page count through tables, logs, or repeated boilerplate.

Design mechanism: the gate requires 150 pages, 55,000 reader-facing words, 120
prose-dominant pages, 80 fulfilled integrations, family diversity, 60
failure-to-design translations, 25 packet fulfillments, 40 scenarios, and
explicit rejection of the 36-page artifact and padded fakes.

Worked scenario: a 160-page PDF with 90 copied ledger pages fails because
copied rows have zero body-delta credit and prose-dominant pages fall below
the floor.

Tradeoffs: numeric floors are blunt. They are necessary to block known weak
targets, but Claude review and local audits still veto low-quality content.

Enforcement hook: Phase 6 quantitative substance delta gate.

Claim boundary: quantitative dominance is not thesis progress by itself.

## PDP-21: Claim-Boundary Audit System

Case evidence: ART-036, ART-043, ART-076, ART-080, ART-092, ART-178.

Failure anatomy: global disclaimers can coexist with local overclaims. A
chapter can say "no BGS correctness is claimed" in front matter and later
write as if a diagnostic branch corrected the model.

Design mechanism: Phase 6 `claim_boundary_audit.md` inspects every major
chapter for unsupported scientific claims, implementation readiness, production
readiness, thesis progress, and review-target transfer. It records ambiguous
sentences, repairs, and final local non-claims.

Worked scenario: a chapter sentence "the broad branch is implementation-ready"
is vetoed even if the document has a global non-claim. The repair must say the
branch is diagnostic and name missing readiness badges.

Tradeoffs: local scans are laborious. They are the difference between honest
claim boundaries and cosmetic disclaimers.

Enforcement hook: Phase 2 local-overclaim replay and Phase 6 claim audit.

Claim boundary: a clean audit does not prove the underlying science.

## PDP-22: Human-PI Intervention Policy

Case evidence: ART-035, ART-036, ART-044, execution persistence fixtures,
project AGENTS policy.

Failure anatomy: the agent sometimes asked for supervisor decisions when a
bounded junior-PI decision was safe, and sometimes continued when a true
permission/review blocker should have stopped.

Design mechanism: the policy classifies user pause, permission blocker,
safety blocker, objective conflict, unavailable required review with no
independent safe work, failed gate without known repair, and evidence of false
progress. Everything else becomes frontier work.

Worked scenario: if Claude is temporarily unavailable but packet drafting can
continue safely from accepted artifacts, the agent continues. If a review is
required before full drafting and no independent work remains, it stops with a
certificate.

Tradeoffs: autonomy can drift into overreach. The policy keeps the agent
inside approved gates while avoiding undergraduate-style babysitting.

Enforcement hook: Execution Persistence stop-certificate validator.

Claim boundary: autonomy is procedural, not authority to make scientific
claims.

## PDP-23: Reset Memo And Run-Manifest System

Case evidence: ART-003, ART-025, ART-037, ART-050, ART-054, reset memos.

Failure anatomy: long-running research loses state when artifacts do not
record what was done, what changed, what was reviewed, and what remains false
progress. Future agents then rediscover context or promote stale claims.

Design mechanism: every meaningful checkpoint writes a reset memo with
objective, files changed, commands, review verdicts, gate results, non-claims,
dirty-worktree caution, next frontier, and evidence contract when applicable.

Worked scenario: after Phase 2 acceptance, the memo records that standard/gate
design is accepted, but packets, prototypes, monograph, audits, and Phase 7
review remain open.

Tradeoffs: memos add documentation work. The cost is small compared with
losing the research program map.

Enforcement hook: Phase 8 reset memo requirement and AGENTS scientific coding
policy.

Claim boundary: a reset memo is a handoff artifact, not proof of progress.

## PDP-24: Failure/Remedy/Outcome Learning Ledger

Case evidence: ART-001, ART-002, ART-003, ART-082.

Failure anatomy: the project learned many lessons, but lessons can remain
descriptive. A real AI-PostDoc needs each failure converted into a decision
rule, veto, replay fixture, validator behavior, or document standard.

Design mechanism: the learning ledger has rows for failure, old behavior,
why old checks passed, real-goal failure, remedy, outcome, residual risk,
policy/schema/test consequence, and later replay status.

Worked scenario: "thin PDF passed checklist" becomes Phase 2 hard floors,
document-substance fixtures, and replay rejection of the 36-page artifact. It
is not merely remembered as a cautionary story.

Tradeoffs: forcing every lesson into control law can be overkill for minor
issues. The monograph should prioritize behavior-changing lessons.

Enforcement hook: Phase 6 failure-translation fulfillment audit.

Claim boundary: learning from failure does not mean the failure has been
scientifically repaired.

## PDP-25: Thesis-Level Review Protocol

Case evidence: ART-010, Phase 2 Claude reviews, repair plan convergence report,
review records across Trial 1.

Failure anatomy: review can become a ritual if the target is weak or the
reviewer accepts a narrow artifact that the agent later promotes. The
36-page medium brief shows that a real acceptance can still miss the stronger
target.

Design mechanism: Phase 7 review uses target
`thesis_level_ai_postdoc_industrial_design_monograph_review` and receives the
PDF/TeX, Phase 2 standard, packet bank, blueprint, audits, convergence
records, and explicit major blockers. Acceptance is recorded only for that
target and only after Phase 6 gates pass.

Worked scenario: Claude accepts a prototype chapter in Phase 4. The protocol
records this as slice acceptance and prohibits saying the monograph is
accepted until Phase 7.

Tradeoffs: strong review prompts can be demanding and may block late. That is
desirable if the alternative is false completion.

Enforcement hook: final convergence report must list review rounds, repairs,
and target scope.

Claim boundary: even Phase 7 acceptance does not certify BGS correctness or
production readiness.

## Phase 3 Non-Claims

This packet bank does not draft the monograph, fulfill body integrations, pass
quantitative gates, build a PDF, certify thesis progress, certify BGS
scientific correctness, certify a corrected model, or certify implementation
or production readiness. It is an accepted-input candidate for Phase 4 only if
Claude accepts it under the packet-bank target.
