# BGS Real Test Phase 10a Subplan: Research Dossier Construction

Date: 2026-05-16
Master program: `docs/plans/dynaremcp_bgs_three_mcp_real_test_master_program_2026-05-14.md`
Primary tools: ResearchAssistant, MathDevMCP, DynareMCP, independent critic
Status: governed planning artifact; no execution yet

## Motivation

The previous final report failed because Phase 10 tried to research, think, derive, collect
evidence, write, audit, and synthesize at the same time. That collapses into a polished scaffold or
blocked dossier. A thesis-grade monograph cannot be generated directly from logs and partial
ledgers. It must be assembled from admitted research dossiers.

Phase 10a is the missing middle stage. It converts raw phase artifacts into chapter-ready research
dossiers through a repeated loop:

```text
research -> think -> collect evidence -> derive -> write dossier -> audit -> revise
```

Important correction after the first Phase 10a execution: this phase is not primarily an admission
gate. It is a research phase. The gate exists to prevent overclaiming, but the default behavior must
be post-doc research behavior: when a dossier is thin, missing, ambiguous, or blocked, the agent must
try to make progress by building atlases, forming hypotheses, deriving candidate primitives, running
allowed tests, and writing proposition packets. A blocked decision is allowed only after the agent
has exhausted the safe research actions available under the current scope, or after a true veto
condition fires.

Phase 10 may only assemble the final monograph from dossiers that have passed Phase 10a admission
or from explicitly blocked dossiers whose blockers are precise.

## Scope

Allowed:

- collect bounded public evidence needed for the research-salvage and tool-design objective;
- use ResearchAssistant to build source/citation/page/witness packets;
- use MathDevMCP to derive, check, and document propositions;
- use DynareMCP to classify diagnostic candidates, model closure, timing, equation counts, and
  readiness gates;
- write research dossiers and chapter packages under `/tmp/dynaremcp_bgs_real_test`;
- run independent critic reviews on dossiers.

Forbidden unless separately approved:

- clone external repositories;
- install packages;
- run pydsge or production replication code;
- run MCMC, posterior, HMC, or long numerical jobs;
- claim a definitive paper correction;
- claim production Dynare, data, likelihood, or TFP readiness;
- execute `local_bgs_repair`-only work.

## Dossier Units

Create one research dossier per economic block or major disputed object. Initial required dossiers:

1. Original-model atlas and economic mechanism.
2. Notation, timing, units, normalizations, and measurement dictionary.
3. Household block C.52-C.57.
4. Real-side block C.58-C.68.
5. Banking/intermediary block including C.71, C.75, C.76, and C.77.
6. Policy/QE/OBC/lower-bound block including C.80.
7. Measurement/data/likelihood target including Appendix A.
8. Annotated candidate specification and equation-status table.
9. Alternative-world tree and branch-pruning evidence.
10. Dynare `.mod` candidate portfolio and promotion ladder.
11. TFP/state-space/likelihood readiness contract.
12. Tool-design lessons and MCP requirements.

## Required Dossier Schema

Each dossier must contain:

```text
dossier_id:
title:
objective_class: tool_design | research_salvage | local_bgs_repair
objective_rationale:
research_question:
economic_object:
reader_prerequisites:
source_witnesses:
  - paper/page/equation witness
  - YAML/code witness
  - data/documentation witness
  - related-literature witness
notation_and_timing:
equation_inventory:
primitive_assumptions:
competing_hypotheses:
derivation_targets:
propositions_and_proofs:
diagnostic_tests:
rejected_worlds:
surviving_worlds:
implementation_implications:
forbidden_claims:
human_decisions_needed:
tool_design_lessons:
critic_reviews:
author_responses:
admission_status: admitted | revise | blocked_pending_derivation | blocked_pending_evidence |
  blocked_pending_human_judgment | forbidden_local_bgs_repair
target_chapters:
allowed_integration_mode: full_chapter_input | blocked_docket_only
unmet_chapter_package_requirements:
```

## Research/Write/Audit Loop

For each dossier:

1. **Research plan**
   - State the research question and objective class.
   - Identify the economic object, required witnesses, and expected proof obligations.
   - If the task is `local_bgs_repair` only, stop unless separately approved.
   - State the research budget for this dossier: at least one branch-conditioned atlas, hypothesis
     tree, primitive-derivation attempt, or diagnostic/proposition packet must be attempted before
     a blocked status can be accepted, unless a veto condition fires immediately.

2. **Evidence collection**
   - Build a source packet with page references, hashes/paths, line witnesses, and reliability
     grades.
   - Use external public evidence in post-doc mode when it is needed and allowed, citing every
     source.
   - Record missing evidence explicitly.
   - If candidate `.mod` files, YAML blocks, problem cards, branch reports, or data contracts
     already exist, use them to build a branch-conditioned evidence object instead of declaring
     "evidence missing."

3. **Thinking and hypothesis formation**
   - Form competing worlds without guessing author intent.
   - Write assumptions as explicit assumption nodes.
   - Define tests that can reject or preserve worlds.
   - Treat notation, timing, scaling, and normalization alternatives as tree nodes. Do not block
     merely because several conventions survive. Build parallel candidate worlds and derive/test
     each feasible world.

4. **Derivation and tests**
   - Derive from primitives where possible.
   - Use MathDevMCP for algebra/sign/timing/log-linearization checks when available.
   - Use DynareMCP for timing, equation inventory, diagnostic `.mod`, and implementation-gate
     checks when relevant.
   - Record failed tests, blocked tests, and what they do or do not prove.
   - For standard DSGE blocks, attempt a candidate primitive derivation using cited textbook or
     literature templates before declaring `blocked_pending_derivation`. Examples include
     household FOCs, portfolio adjustment-cost FOCs, investment adjustment costs, capital
     accumulation, Calvo price/wage Phillips curves, banker balance sheets, market clearing, and
     measurement equations.
   - Use web/public literature evidence in post-doc mode when a standard derivation template is
     needed and network/source permissions allow it. Cite the source and mark the result as
     literature-supported candidate derivation, not paper truth.
   - If the full derivation is too large, derive a reduced candidate or proposition packet and keep
     the parent dossier blocked with admitted local subclaims.

5. **Dossier writing**
   - Write a human-readable dossier, not a log summary.
   - Include model exposition before issue labels.
   - Include propositions/proofs, citations, alternatives, and implementation implications.
   - Every blocked dossier must include a "research attempted" section that explains what was
     tried, what evidence was collected, which hypotheses were tested, which local subclaims were
     admitted, and why further safe progress is not possible in this pass.

6. **Independent critic audit**
   - Critic reviews the dossier as a dissertation chapter admission reviewer.
   - A veto is binding and creates research/evidence/proof work, not prose smoothing.
   - The critic must veto "thin blocked dossiers" when safe research actions remain. A critic veto
     should normally produce another research loop, not immediate stoppage.

7. **Revision loop**
   - Continue until the dossier is `admitted` or precisely blocked.
   - A counted revision must add evidence/proof/diagnostic material, close a gate, reject a world,
     or convert ambiguity into a blocked decision.
   - A dossier may have admitted local subclaims while the parent dossier remains blocked. This is
     the preferred outcome when partial research succeeds but the full chapter gate remains open.

## Research-Agent Default Behavior

Phase 10a agents should behave like entrepreneurial forensic research post-docs, not passive
validators. The default behavior is:

1. Build what can be built from existing artifacts. If candidate `.mod` files exist, create a
   branch-conditioned model atlas rather than blocking the atlas. The atlas must list variables,
   equations, source witnesses, branch membership, timing, excluded equations, closure gaps, and
   promotion status. It may be incomplete, but it should exist as an evidence object.
2. Convert ambiguity into a tree. If notation/timing/normalization is ambiguous, create competing
   nodes and derive/test multiple versions. Do not wait for a single convention before making
   progress.
3. Try standard derivations. Household, real-side, Calvo, banker, market-clearing, and measurement
   derivations are standard enough to attempt as candidate worlds using MathDevMCP and cited
   literature/templates.
4. Score worlds against witnesses. Compare candidate derivations against paper equations, rendered
   page crops, YAML, diagnostic `.mod` files, branch reports, data scripts, and related literature.
5. Admit local propositions. If a full dossier is not ready, admit proved/cited/diagnostic local
   subclaims and keep the parent blocked.
6. Block only after effort. `blocked_pending_derivation` or `blocked_pending_evidence` must mean
   "safe research actions under the current scope were attempted and the remaining work needs new
   evidence, runtime permission, private material, or genuine expert judgment." It must not mean
   "the agent noticed uncertainty."

## Required Research Attempts Before Blocking

These attempts are required unless unsafe, impossible under permissions, or irrelevant to the
dossier:

- **Model atlas:** build a branch-conditioned atlas from candidate `.mod` files, YAML blocks,
  problem cards, branch ledgers, and scorecards. The atlas may be partial and branch-labeled.
- **Notation/timing/measurement:** build a notation/timing hypothesis tree. Include at least
  beta/gamma conventions, effective-capital conventions, C.57 habit-growth readings, C.75 sign
  worlds, C.77 aggregate-versus-bank-held worlds, and C.80 OBC worlds when relevant.
- **Household block:** attempt primitive household FOCs from utility, budget constraint, habit,
  deposits, and portfolio adjustment costs. If full FOCs are too large, produce proposition packets
  for each FOC or contested normalization.
- **Real-side block:** attempt candidate derivations for investment adjustment costs, capital
  accumulation, utilization, production, resource constraints, and Calvo price/wage Phillips curves
  using standard DSGE references.
- **Banking block:** attempt banker SDF, incentive constraint, old-banker law, new-banker entry,
  aggregation, and market-clearing derivations. Keep paper/YAML/code variants as branch nodes.
- **Policy/OBC block:** derive max/complementarity semantics, source-level placeholder semantics,
  and typed runtime requirements. Do not treat runtime validation as complete unless actually run.
- **Measurement/data/likelihood:** build final-data, static-script, raw-source, missingness,
  observable-order, covariance, and reference-likelihood gates as separate evidence objects.
- **TFP readiness:** attempt a typed state-space contract only after model/data gates have enough
  structure; otherwise record the exact missing model/data objects.

## Blocked-Status Standard

A blocked dossier must state:

- the safe research actions attempted;
- the hypothesis/tree nodes considered;
- the candidate derivations or proposition packets produced;
- tests run and tests blocked;
- admitted local subclaims, if any;
- why remaining work cannot safely proceed in the current pass;
- what additional evidence, tool capability, runtime permission, or expert judgment is needed.

If this information is absent, the critic must classify the dossier as `revise`, not blocked.

## Admission Criteria

A dossier is `admitted` only if:

- it is self-contained for a macro-finance reader;
- all substantive claims are proved, cited, diagnostic, conjectural, review debt, or blocked;
- every mathematical claim has a proposition/proof or an explicit blocked proof obligation;
- every source claim has a witness packet;
- alternative worlds are explicit;
- implementation implications and forbidden claims are stated;
- objective class and objective rationale are present;
- no `local_bgs_repair`-only work was executed without approval;
- critic veto is resolved.

If a dossier cannot pass, it must be labelled with the precise blocked status and a work package for
what would be needed to admit it.

A blocked dossier cannot become a nominal substantive chapter. It may only support a constrained
summary section, blocked-work docket, or appendix entry. The blocked dossier must state exactly
which minimum chapter-package elements are absent: model exposition, notation, equation/status
coverage, proof, citation packet, alternative-world tests, implementation implications, objective
alignment, critic acceptance, or human decision.

## Outputs

- `04_model_note/research_dossiers/dossier_index.md`
- `04_model_note/research_dossiers/<dossier_id>/research_plan.md`
- `04_model_note/research_dossiers/<dossier_id>/source_packet.md`
- `04_model_note/research_dossiers/<dossier_id>/hypothesis_tree.md`
- `04_model_note/research_dossiers/<dossier_id>/derivation_report.md`
- `04_model_note/research_dossiers/<dossier_id>/diagnostic_report.md`
- `04_model_note/research_dossiers/<dossier_id>/chapter_dossier.tex`
- `04_model_note/research_dossiers/<dossier_id>/critic_review.md`
- `04_model_note/research_dossiers/<dossier_id>/author_response.md`
- `04_model_note/research_dossiers/<dossier_id>/admission_decision.md`
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`

The acceptance matrix must include one row per dossier with:

- dossier id;
- target chapter(s);
- admission status;
- allowed integration mode: `full_chapter_input` or `blocked_docket_only`;
- exact unmet chapter-package requirements if blocked;
- critic decision;
- next research/proof/evidence action.

## Success Criteria

- Every planned monograph chapter maps to one admitted or precisely blocked dossier.
- Every blocked dossier is marked `blocked_docket_only` and lists exact missing chapter-package
  elements.
- Phase 10 has enough admitted dossiers to assemble a thesis-grade candidate, or the missing
  dossiers are blocked with exact evidence/proof/human-decision requirements.
- No final prose is written directly from raw logs when a research dossier is missing.
- The tool-design objective remains central through objective-class governance.
- The independent critic accepts the dossier admission decision or records a binding veto.

## Veto Conditions

- A dossier would require private/restricted evidence.
- A dossier would require unapproved local BGS repair.
- A claim would require definitive paper-correction judgment without enough evidence.
- A proof/test requires unsafe runtime, package installation, or external code execution.
- The critic vetoes and no allowed research/evidence/proof action remains.

## Handoff To Phase 10

Proceed to Phase 10 only when:

- `research_dossier_acceptance_matrix.md` exists;
- every Phase 10 chapter has an admitted or precisely blocked research dossier;
- the critic has accepted the admission status, or the blocked status is exact;
- the monograph assembly plan consumes dossiers, not raw logs.
