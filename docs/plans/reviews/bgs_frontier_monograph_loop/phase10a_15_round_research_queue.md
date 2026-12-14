# Phase 10a Fifteen-Round Research Queue

Date: 2026-05-17
Phase: F3
Status: `pending_claude_review`
Target class: `research_queue_governance`

## Queue Purpose

This queue turns the frontier monograph audit failures into a bounded fifteen-round Phase 10a
research program. It is not a writing polish queue. Each node must add research substance:
evidence, derivation, hypothesis-world pruning, diagnostic gate design, or governance/tooling that
prevents future overclaiming.

## Global Rules

- Write only documentation/research artifacts unless separately approved.
- Do not run pydsge, clone repositories, install packages, run long numerical jobs, or claim
  production readiness.
- Every node requires Claude file-level review with hard veto.
- A node acceptance is local. It does not imply final thesis, corrected model, production Dynare,
  likelihood, or TFP readiness.
- If a node finds that a prior frontier claim is too strong, revise the frontier and downstream
  queue before continuing.

## Fifteen Nodes

### Node 01: Original-Model Atlas

```text
node_id: RQ-ATLAS-01
target_chapter: original model and economic mechanism
research_question: How can the original BGS model be reconstructed as a self-contained equation
  atlas for readers?
why_blocking: The current frontier explains the mechanism but not enough equations for a thesis
  reader.
safe_actions: build equation-family table; map Appendix C blocks to economic roles; mark status
  per equation family.
evidence_needed: rendered paper witnesses, YAML blocks, diagnostic branch references.
derivation_needed: local status notes only; this is atlas synthesis.
hypothesis_worlds: paper-literal, YAML/source, diagnostic-branch, standard-literature, unresolved.
diagnostics_allowed: text/source audits only.
acceptance_gate: every major model block has equation family, witness, status, and next proof debt.
claude_review_target: chapter_package_candidate
forbidden_claims: corrected full model; singleton model; thesis-grade model chapter.
expected_artifacts: reader-facing original-model atlas.
```

### Node 02: Unified Notation, Timing, Units, And Measurement Dictionary

```text
node_id: RQ-NOTE-01
target_chapter: notation, timing, measurement guide
research_question: What typed dictionary spans household, real side, banking, OBC, data, Dynare,
  and TFP?
why_blocking: Many disputes are notation/timing/scaling disputes, not isolated typos.
safe_actions: merge local dictionaries; classify symbols by block, timing, units, source witness,
  and ambiguity.
evidence_needed: Trial-2 notation dictionaries and source witness packets.
derivation_needed: local normalization identities where needed.
hypothesis_worlds: current-trend, lagged-trend, paper-symbol, YAML-symbol, diagnostic-symbol.
diagnostics_allowed: consistency checks and symbol coverage counts.
acceptance_gate: every symbol used in frontier chapters has a typed entry or explicit review debt.
claude_review_target: chapter_package_candidate
forbidden_claims: final notation truth; hidden author intent.
expected_artifacts: typed notation/timing/measurement dictionary.
```

### Node 03: Household Primitive Derivation

```text
node_id: RQ-HH-01
target_chapter: household C.52-C.57
research_question: Can the household block be derived from explicit utility, budget, SDF, habit,
  portfolio, and RANK/H2M aggregation primitives?
why_blocking: Current household results are local; full C.52-C.57 remains blocked.
safe_actions: derive candidate utility/budget/FOC worlds; separate RANK and H2M aggregation; record
  missing primitives.
evidence_needed: household witnesses, rendered C.52-C.57 crops, YAML lines, diagnostic branches,
  standard DSGE templates.
derivation_needed: Euler equation, SDF, labor supply, portfolio FOCs, aggregation.
hypothesis_worlds: paper-literal, YAML-normalized, hidden-normalization, standard-SW-style,
  reduced-local.
diagnostics_allowed: algebra checks, dimensional/timing checks, source comparisons.
acceptance_gate: local propositions admitted or exact blocked subclaims with attempted derivations.
claude_review_target: chapter_package_candidate
forbidden_claims: final household correction; final C.57 typo claim.
expected_artifacts: household primitive derivation packet.
```

### Node 04: C.57 Witness And World Adjudication

```text
node_id: RQ-HH-02
target_chapter: household C.57
research_question: Which C.57 world survives source, normalization, and equation tests?
why_blocking: The final typo/source claim is blocked by surviving hidden-normalization and
  source-layer worlds.
safe_actions: compare visible paper, YAML, diagnostic branches, normalization identities, and any
  source-level metadata already available.
evidence_needed: C.57 rendered crop, YAML C.57 lines, diagnostic branches, notation dictionary.
derivation_needed: equivalence/non-equivalence tests under each variable definition.
hypothesis_worlds: typo, hidden-normalization, source-layer, special-case equivalence.
diagnostics_allowed: algebraic equality checks; witness consistency table.
acceptance_gate: each world is admitted, rejected, or marked review debt with reason.
claude_review_target: chapter_package_candidate
forbidden_claims: definitive typo unless all plausible worlds fail.
expected_artifacts: C.57 witness-and-world adjudication packet.
```

### Node 05: Banking C.75 Settlement And Sign Proof

```text
node_id: RQ-BANK-01
target_chapter: banking C.75
research_question: Which C.75 sign/settlement world is internally consistent?
why_blocking: C.75 affects banker discounting and financial mechanism interpretation.
safe_actions: derive SDF/settlement timing worlds; compare paper, YAML, and diagnostic witnesses.
evidence_needed: C.75 rendered witness, YAML line, banking proof packets.
derivation_needed: banker SDF identity under candidate settlement conventions.
hypothesis_worlds: YAML-negative, paper-positive, timing-shift, sign-convention, source-layer.
diagnostics_allowed: algebra/sign checks and witness comparison.
acceptance_gate: ranked worlds with exact assumptions and rejection tests.
claude_review_target: chapter_package_candidate
forbidden_claims: final paper sign error without discharge of timing/sign conventions.
expected_artifacts: C.75 sign/settlement proof packet.
```

### Node 06: Banking C.77 Entry-Law Worlds

```text
node_id: RQ-BANK-02
target_chapter: banking C.77
research_question: Which C.77 entry asset-base world is defensible?
why_blocking: C.77 determines new-banker net worth and bank-held versus aggregate asset semantics.
safe_actions: derive entry-law worlds; compare bank-held and aggregate asset bases; map shortcut and
  source-generation explanations.
evidence_needed: C.77 paper/YAML/diagnostic witnesses and market-clearing assumptions.
derivation_needed: new-banker entry equation under each asset-base world.
hypothesis_worlds: bank-held, aggregate, market-clearing alias, implementation shortcut,
  source-generation artifact, code bug.
diagnostics_allowed: algebra, market-clearing substitution, branch-source comparison.
acceptance_gate: each world ranked with assumptions and test debt.
claude_review_target: chapter_package_candidate
forbidden_claims: code bug or paper error before alternatives are tested.
expected_artifacts: C.77 entry-law hypothesis packet.
```

### Node 07: Investment Coefficient Derivation

```text
node_id: RQ-REAL-01
target_chapter: real-side C.58
research_question: Which investment adjustment-cost coefficient world matches BGS notation?
why_blocking: C.58 is recognizable but coefficient-level derivation remains incomplete.
safe_actions: derive candidate investment FOC from adjustment-cost primitives; compare gamma,
  betabar, and phiss normalizations.
evidence_needed: C.58 paper/YAML witnesses, real-side packets, standard investment-adjustment
  templates.
derivation_needed: lag/lead/q coefficient derivation.
hypothesis_worlds: paper-coefficient, YAML-coefficient, gamma-normalized, betabar-normalized,
  source-layer.
diagnostics_allowed: algebraic grouping and dimensional/timing checks.
acceptance_gate: coefficient worlds ranked or local proof admitted.
claude_review_target: chapter_package_candidate
forbidden_claims: full real-side admission from recognizable structure alone.
expected_artifacts: investment coefficient derivation packet.
```

### Node 08: Calvo Price/Wage Coefficient Derivation

```text
node_id: RQ-REAL-02
target_chapter: real-side C.67-C.68
research_question: Which price and wage Phillips-curve coefficient worlds survive derivation?
why_blocking: Calvo equations affect inflation, wage inflation, and likelihood observables.
safe_actions: derive price and wage coefficient packets using cited standard templates and compare
  paper/YAML witnesses.
evidence_needed: C.67/C.68 witnesses and standard New-Keynesian derivation templates.
derivation_needed: price and wage Phillips-curve slope and indexation coefficients.
hypothesis_worlds: paper-literal, YAML-literal, standard-Calvo, indexation-variant, source-layer.
diagnostics_allowed: symbolic/algebraic coefficient checks.
acceptance_gate: coefficient worlds are proved, rejected, or blocked with exact missing primitive.
claude_review_target: chapter_package_candidate
forbidden_claims: final Calvo correctness without derivation or citation.
expected_artifacts: Calvo coefficient derivation packet.
```

### Node 09: Typed OBC Runtime Fixture Contract

```text
node_id: RQ-OBC-01
target_chapter: policy/QE/OBC
research_question: What typed OBC runtime fixture is needed before C.80 can support implementation
  or likelihood claims?
why_blocking: The max/complementarity theorem is mathematical; runtime semantics remain unvalidated.
safe_actions: specify max, complementarity, product-only, placeholder, and unconstrained worlds;
  define metadata and expected diagnostics.
evidence_needed: C.80 witness, YAML constraint block, iter09 OBC branches.
derivation_needed: fixture contract extension of existing equivalence/counterexample statements.
hypothesis_worlds: max, typed complementarity, product-only, pydsge placeholder, literal max,
  unconstrained Taylor.
diagnostics_allowed: static fixture design and safe residual examples.
acceptance_gate: runtime contract separates math semantics from tool execution claims.
claude_review_target: chapter_package_candidate
forbidden_claims: runtime validation or OBC likelihood readiness.
expected_artifacts: typed OBC runtime fixture contract.
```

### Node 10: Raw-Source Data Parity Docket

```text
node_id: RQ-DATA-01
target_chapter: data and measurement
research_question: What raw-source parity evidence is missing before final CSV can support
  production data claims?
why_blocking: Final CSV facts do not prove transform parity from raw sources.
safe_actions: build source-vintage, transform, date-cut, scaling, frequency, and row-drop docket
  from existing evidence and allowed public metadata.
evidence_needed: final CSV, static MATLAB script, source manifest, existing metadata.
derivation_needed: transformation equality statement and failure modes.
hypothesis_worlds: final-CSV-only, static-script, raw-parity, missingness-filled, row-dropped.
diagnostics_allowed: static script inspection and artifact checks.
acceptance_gate: every data transformation has witness or explicit missing-evidence status.
claude_review_target: chapter_package_candidate
forbidden_claims: raw-source parity or production likelihood readiness.
expected_artifacts: raw-source parity docket.
```

### Node 11: Measurement Covariance And Missingness Contract

```text
node_id: RQ-DATA-02
target_chapter: data, measurement, likelihood
research_question: What measurement covariance, missingness, observable order, and exclusion policy
  is needed?
why_blocking: Zero final blanks and partial YAML mapping do not establish likelihood readiness.
safe_actions: map final CSV columns, YAML observables, missingness operations, observable order,
  included/excluded series, and covariance assumptions.
evidence_needed: final CSV, YAML observables, static script, corrected observable contract.
derivation_needed: likelihood observation contract requirements.
hypothesis_worlds: final-CSV-observed, YAML-observable-only, auxiliary-series, zero-error,
  nonzero-measurement-error.
diagnostics_allowed: column/order checks and contract writing.
acceptance_gate: measurement contract states included observables, covariance policy, missingness
  policy, and blocked evidence.
claude_review_target: chapter_package_candidate
forbidden_claims: likelihood/filter validation.
expected_artifacts: measurement covariance and missingness contract.
```

### Node 12: Dynare Branch-Promotion Test Matrix

```text
node_id: RQ-DYN-01
target_chapter: Dynare diagnostic candidate portfolio
research_question: What diagnostics could promote or prune each `.mod` branch?
why_blocking: Diagnostic `.mod` files exist but no branch has implementation-ready gates.
safe_actions: build branch-by-gate matrix for parse, count, timing, steady state, determinacy, OBC,
  data, and likelihood gates; do not run unsupported diagnostics.
evidence_needed: branch reports, `.mod` files, scorecards, DynareMCP static outputs.
derivation_needed: gate logic, not new model equations.
hypothesis_worlds: diagnostic-only, parse-ready, timing-ready, steady-state-candidate,
  implementation-ready-blocked.
diagnostics_allowed: static inventory and safe local checks already available.
acceptance_gate: every branch has promotion blockers, safe next diagnostics, and forbidden claims.
claude_review_target: chapter_package_candidate
forbidden_claims: production `.mod` or corrected model.
expected_artifacts: Dynare branch-promotion test matrix.
```

### Node 13: TFP/Likelihood Readiness Gate Packet

```text
node_id: RQ-TFP-01
target_chapter: state-space, likelihood, and TFP readiness
research_question: What state-space contract is required before TFP work?
why_blocking: No transition, observation, covariance, parameter, or reference-likelihood target is
  admitted.
safe_actions: define branch-specific readiness fields and blocked evidence; no generated production
  TFP code.
evidence_needed: measurement contract, Dynare branch matrix, TFP readiness package.
derivation_needed: state-space object requirements.
hypothesis_worlds: contract-only, shape-skeleton, fixed-parameter filter, synthetic smoke,
  production TFP.
diagnostics_allowed: contract completeness checks.
acceptance_gate: readiness packet forbids posterior/HMC and production claims until upstream gates
  pass.
claude_review_target: chapter_package_candidate
forbidden_claims: TFP readiness, likelihood readiness, HMC readiness.
expected_artifacts: likelihood readiness gate packet.
```

### Node 14: Cross-Package Source, Synthesis, And Writing Scaffold

```text
node_id: RQ-SYN-01
target_chapter: synthesis and future monograph scaffold
absorbed_audit_nodes: RQ-SYN-01, RQ-SYN-02, RQ-CITE-01, RQ-WRITE-01
merge_contract: RQ-SYN-01 is the sole governed merge target for RQ-SYN-02, RQ-CITE-01,
  and RQ-WRITE-01 in this fifteen-node budget. Acceptance requires separate subsection outputs for
  source-to-claim mapping, branch/world ledger synthesis, and chapter writing expansion, so none of
  the absorbed blockers can disappear inside a generic synthesis artifact.
research_question: How should local packages be integrated without overpromoting them?
why_blocking: The current frontier is useful but not a thesis-grade scholarly argument.
safe_actions: build source-to-claim map, synthesis dependency map, branch-state ledger, and chapter
  writing expansion plan.
evidence_needed: all accepted narrow packages and chapter-depth audit matrix.
derivation_needed: no new math unless contradictions surface; this is integration governance.
hypothesis_worlds: frontier-only, thesis-ready, blocked-dossier-only, local-package-mosaic.
diagnostics_allowed: traceability and claim-status checks.
acceptance_gate: every future chapter claim has support status, source/proof pointer, and gap; the
  source-to-claim map is complete for included claims; the unified branch/world ledger covers all
  surviving, rejected, and ranked worlds from the audit matrix; the chapter expansion plan is
  bounded as scaffold only and cannot be called thesis-grade prose.
claude_review_target: chapter_package_candidate
forbidden_claims: thesis-grade writing without upstream research.
expected_artifacts: source-to-claim map, synthesis dependency map, unified branch-state ledger,
  chapter writing expansion plan.
```

### Node 15: AI-Postdoc Controller And Review Protocol

```text
node_id: RQ-TOOL-01
target_chapter: tool-design lessons and controller workflow
absorbed_audit_nodes: RQ-TOOL-01, RQ-TOOL-02, RQ-REVIEW-01
merge_contract: RQ-TOOL-01 is the sole governed merge target for RQ-TOOL-02 and RQ-REVIEW-01 in
  this fifteen-node budget. Acceptance requires distinct deliverables for controller requirements,
  reusable agent-template backlog, and hard-veto Claude review protocol, with blocker-level
  acceptance tracing.
research_question: What controller and review templates are needed to prevent local optimization?
why_blocking: Prompt-only behavior already failed; future runs need executable governance.
safe_actions: specify controller tick, stop certificate, stale acceptance detector, Claude review
  protocol, and reusable research-agent templates.
evidence_needed: Trial-1 and Trial-2 failure/remedy records, current audit loop.
derivation_needed: process proof obligations, not economic equations.
hypothesis_worlds: prompt-only, manual-controller, generated-controller, MCP-native-controller.
diagnostics_allowed: schema completeness and review-protocol checks.
acceptance_gate: controller template states valid stop reasons, invalid stop reasons, budget law,
  review targets, artifact schema, reusable agent-template backlog completeness, and hard-veto
  review path for future nodes and monograph candidates.
claude_review_target: chapter_package_candidate
forbidden_claims: implemented tool if only specified.
expected_artifacts: controller requirements packet, chapter-level Claude review protocol, research
  agent template backlog.
```

## Queue Coverage Audit

| Required domain | Covered nodes |
| --- | --- |
| original model atlas | 01 |
| notation/timing/measurement dictionary | 02 |
| household | 03, 04 |
| banking | 05, 06 |
| real side | 07, 08 |
| OBC | 09 |
| data/measurement | 10, 11 |
| Dynare | 12 |
| TFP/likelihood | 13 |
| synthesis/citation/writing | 14 |
| tool-design/controller/review | 15 |

## Audit-Matrix Blocker Traceability

| Audit-matrix blocker | Queue node |
| --- | --- |
| Original model not reconstructed equation-by-equation | Node 01 `RQ-ATLAS-01` |
| Unified notation absent | Node 02 `RQ-NOTE-01` |
| Household primitive derivation incomplete | Node 03 `RQ-HH-01` |
| C.57 final claim blocked | Node 04 `RQ-HH-02` |
| Banking C.75 unresolved | Node 05 `RQ-BANK-01` |
| Banking C.77 unresolved | Node 06 `RQ-BANK-02` |
| Investment coefficient proof missing | Node 07 `RQ-REAL-01` |
| Calvo coefficient proofs missing | Node 08 `RQ-REAL-02` |
| OBC runtime validation missing | Node 09 `RQ-OBC-01` |
| Raw data parity missing | Node 10 `RQ-DATA-01` |
| Missingness/covariance contract absent | Node 11 `RQ-DATA-02` |
| TFP/likelihood readiness absent | Node 13 `RQ-TFP-01` |
| Dynare promotion gates absent | Node 12 `RQ-DYN-01` |
| Cross-package integration too local | Node 14 `RQ-SYN-01` |
| Candidate worlds not unified | Node 14 `RQ-SYN-01` |
| Tool templates absent | Node 15 `RQ-TOOL-01` |
| Source-to-claim map absent | Node 14 `RQ-SYN-01` |
| Thesis prose still too short | Node 14 `RQ-SYN-01` |
| Review protocol incomplete | Node 15 `RQ-TOOL-01` |
| Fifteen-node budget absent | this queue artifact itself; Node 15 `RQ-TOOL-01` supplies controller-governance support only |

## Stop Law For Next Execution

The next Phase 10a run may stop before fifteen nodes only for a true veto:

- permission or safety veto;
- private or large evidence veto;
- unsupported final-claim veto;
- repo/source-code modification requirement outside scope;
- explicit user pause.

Otherwise, if safe actions remain and budget remains, the controller must continue to the next
node.
