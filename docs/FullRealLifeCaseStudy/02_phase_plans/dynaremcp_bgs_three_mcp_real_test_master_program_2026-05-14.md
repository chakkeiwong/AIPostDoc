# BGS Three-MCP Real Test Master Program

Date: 2026-05-14
Project root: `/home/chakwong/python/DynareMCP`
Related tool roots:

- ResearchAssistant: `/home/chakwong/python/ResearchAssistant`
- MathDevMCP: `/home/chakwong/python/MathDevMCP`
- DynareMCP: `/home/chakwong/python/DynareMCP`

Target paper:

- Gregor Boehl, Gavin Goy, and Felix Strobel, "A Structural Investigation of
  Quantitative Easing", PDF: `https://gregorboehl.com/papers/qe_bgs.pdf`
- Author page currently lists the paper as Review of Economics and Statistics, 2024, with
  replication using `pydsge`.

Status: master program for a real pilot; planning artifact only.

Thesis-standard governance update:

- `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md` is now a controlling
  governance document for the final report/monograph portion of this pilot.
- `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md` is the
  execution plan for the LaTeX monograph/reporting portion.
- The existing Phase 10 report artifacts are failed drafts against the thesis standard unless they
  pass the governance gates. They may be used as scaffolding, not as acceptance baselines.
- Future execution must avoid the observed local optimization failure: improving over a previous
  log bundle is not the same as producing a thesis-grade report.
- The LaTeX phase must cover the whole scholarly reconstruction, not only the Dynare `.mod`
  candidate portfolio. Required coverage includes the original-model atlas, notation dictionary,
  equation status table, proof obligations, source/citation audit, alternative-world tree,
  data/measurement contract, Dynare candidate portfolio, TFP/likelihood readiness, human-decision
  docket, and MCP/tool-design lessons.

Update after Phase 3a:

- Phase 3a completed a narrow raw-YAML intake under `/tmp/dynaremcp_bgs_real_test`.
- Approved raw files were hashed and parsed as text/data only:
  - `README.md`: SHA-256 `378c1599cc45352cb50447a4739cc0ec62cf6da5c7ed39c94417094a0f7c0eb8`;
  - `bgs_rnk_exo.yaml`: SHA-256 `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7`.
- Phase 3a created a paper-vs-YAML worklist and manual transcription checklist, but no
  review-grade paper equations, correction claims, or Dynare implementation.
- Phase 3b manual transcription and Phase 3c/3d automatic world testing are required before any
  reconstruction packet or implementation test harness.
- Phases 4-8 must not be treated as a linear pass/fail pipeline. If Phase 3c/3d do not identify a
  single surviving reconstructed world, the agent should continue with bounded tree-search work:
  formulate candidate worlds, derive missing primitives, create review-debt records, and test
  diagnostic branches when the assumptions and limits are explicit.

Update after Phase 3b and user clarification:

- Phase 3b produced a useful transcription/comparison packet, but it still framed the next gate as
  human review.
- The pilot objective is now sharpened: measure how far ResearchAssistant, MathDevMCP, DynareMCP,
  and a coding agent can proceed without human involvement.
- For every ambiguity, assume the author is correct first. Enumerate plausible hypotheses, test
  them against paper/source evidence, algebra, timing, units, model closure, YAML/model-spec
  counterparts, and tool diagnostics, and reject hypotheses only when explicit tests fail.
- A candidate author error can be recorded only when no plausible internally consistent
  interpretation survives the automatic evidence tests. Do not guess author intent; test
  consistency.
- The next safe executable step is Phase 3c automatic evidence triangulation and hypothesis-testing
  frontier. Phase 4 can proceed for an `auto_certified` subset, a tightly scoped
  `auto_high_confidence` subset, or a bounded candidate-world/diagnostic-branch set whose
  assumptions, review debts, and failure modes are explicit.

Forensic reconstruction pivot after Phase 3d:

- The pilot is no longer framed as replication engineering. It is a real-life forensic model
  reconstruction workflow for unreliable macro-finance papers and unreliable replication code.
- The BGS paper, appendices, YAML/pydsge implementation, related literature, and future runnable
  diagnostics are noisy witnesses. None is ground truth by itself. The pydsge code currently should
  be treated as non-running and likely buggy until proven otherwise.
- The target object is the most coherent economically and mathematically valid model we can derive,
  document, test, and eventually implement. Paper/code comparison is evidence collection, not
  certification.
- The workflow must formulate competing "worlds": literal paper world, independent derivation
  world, code/YAML world, standard-literature world, implementation-shortcut world, and
  error/bug world. Each world gets explicit equations, assumptions, tests, rejection criteria, and
  surviving/failing status.
- A paper error or code bug is a conclusion from failed worlds, not a starting assumption. If no
  economically reasonable world survives, record the failure as a candidate error with the exact
  algebra/timing/closure/literature tests that reject alternatives.

## Purpose

Run a real end-to-end test of three local MCP-style tools on a hard macro-finance research
problem. The goal is not to replicate a package mechanically, accuse a paper prematurely, or force a
TFP port. The goal is to learn whether ResearchAssistant, MathDevMCP, and DynareMCP can help a
coding agent and researcher reconstruct a coherent model from unreliable evidence: a paper that may
contain typos/derivation errors, appendices with compressed notation, and code that may not run or
may implement a different model.

Clarification after Phase 3a-3d:

- The main purpose is not to fix the BGS paper.
- The main purpose is not to fix the pydsge code.
- BGS is the stress case through which we learn how real-life macro-finance work is conducted and
  how the three MCPs should be designed.
- If a phase finds a paper issue or code issue, record it as evidence for the tool-design
  experiment. Do not let the run drift into a BGS-specific repair project unless the user explicitly
  approves that separate objective.
- Every phase should produce both research-state evidence and tool-design learning evidence.

Research-salvage objective:

- The intended user is an expert who must decide whether a conference or second-tier journal paper,
  with possibly bad code and incomplete data practice, contains one useful economic idea worth
  further work.
- The tool system should reduce the cost of that decision by extracting signal from unreliable
  artifacts: identify the potentially useful point, reconstruct the minimum defensible math, test
  competing interpretations, produce a small prototype only if a coherent world survives, and write a
  discard/salvage/continue decision package.
- Success is not "the original paper is fixed" or "the original code runs". Success is an honest
  decision package: not worth pursuing, interesting idea but unusable artifacts, useful reduced
  mechanism with prototype path, or full replication candidate.
- Each local action must serve this objective. If an agent is tempted to optimize a local target
  such as repairing one equation, making pydsge run, or producing a `.mod` file, it must first state
  how that action helps the research-salvage/tool-design objective.

Forensic model-tree-search objective:

- Real research does not proceed linearly from "resolved paper" to "implementation". It often
  searches over several plausible model worlds, tests diagnostic prototypes, prunes failing
  branches, refines assumptions, and loops back.
- Phase 5 is therefore allowed to become a bounded diagnostic branch-testing phase when the user
  explicitly approves that mode. A diagnostic `.mod` is not an implementation-ready model; it is a
  test instrument for a declared candidate world.
- The tree-search goal is to collect evidence that ranks/prunes candidate worlds, not to force one
  branch to run.
- A branch can be tested only if its assumptions, exclusions, closures, and expected diagnostics are
  explicit. Every result must flow back into problem cards and the branch ledger.

The pilot should produce:

1. a provenance-rich evidence bundle for paper, appendices, code/YAML, metadata, and related
   literature;
2. a numbered equation/assumption/notation ledger with witness reliability grades;
3. a world/hypothesis ledger that represents competing interpretations and derivations;
4. mathematical, dimensional, timing, closure, and literature-consistency tests for each world;
5. an annotated reconstructed model specification or a branch ledger for surviving candidate worlds;
6. an issue ledger separating paper errors, code bugs, parser artifacts, notation conventions, and
   unresolved but reasonable worlds;
7. diagnostic Dynare candidate prototypes only for declared candidate branches, and a final Dynare
   prototype only when a dominant closed world survives;
8. a Python/TFP porting contract only after the reconstructed model, data contract, and state-space
   ordering are stable;
9. a cross-MCP improvement backlog derived from real friction observed during the run;
10. incremental learning notes that explain what the real work taught us about workflow, MCP
    capability gaps, schema design, prompt design, and future user guidance.

## Current Tool State

Observed before writing this plan:

- DynareMCP is clean and aligned with `origin/main`; latest commit:
  `9751eb0 Prepare DynareMCP release candidate program`.
- MathDevMCP was pulled to `origin/main`; latest commit:
  `0906edd Ignore local agent scratch artifacts`.
- ResearchAssistant was fetched and merged with latest `origin/main`; merge commit:
  `4e8595a Merge branch 'main' of https://github.com/chakkeiwong/ResearchAssistant`.
- ResearchAssistant remains ahead of origin by four local commits and has untracked TeX build
  byproducts under `proposal/`; those are out of scope for this pilot.
- DynareMCP has an unrelated untracked `.codex`; keep it untouched.

## Operating Principle

Every claim must carry provenance and status.

The central operating principle is forensic reconstruction:

- Treat paper equations, appendices, code, YAML, data scripts, and related literature as witnesses,
  not authorities.
- Derive candidate model blocks from primitives whenever possible.
- Compare the derived blocks to each witness and record which witness each world supports or
  contradicts.
- Prefer explicit rejected-world evidence over intuition. "This seems intended" is not a result;
  "world W2 fails because the Euler residual cannot be zero under mapping M" is a result.
- Implementation is a diagnostic test harness, not the source of truth.
- If a code path does not run, record that as evidence about code reliability, not as a reason to
  abandon mathematical reconstruction.

Learning-note principle:

- Treat each phase as an experiment in tool design.
- Record not only what was learned about the BGS model, but also what was learned about
  ResearchAssistant, MathDevMCP, DynareMCP, orchestration, prompts, schemas, skills, and user
  guidebook needs.
- Keep adding notes under `/tmp/dynaremcp_bgs_real_test/09_learning_notes/` as the work continues.
- Notes should be incremental, because the most useful tool-design signal often appears when the
  workflow becomes confusing, blocked, or tempting to overclaim.

Anti-drift principle:

- Do not optimize locally for a clean-looking artifact if doing so weakens the research-salvage
  objective.
- Do not turn the pilot into BGS-specific paper repair, pydsge debugging, or prototype generation.
- At the start and end of every phase, restate the salvage decision question: "What does this phase
  teach us about whether a useful idea can be reconstructed, and what does it teach us about the
  tools?"
- Whenever the agent chooses among possible next actions, prefer the action that improves the
  witness ledger, hypothesis ledger, mathematical derivation, test design, prototype-readiness
  evidence, or tool-design backlog.

Forensic problem resolution loop:

When any problem, mismatch, parser failure, missing equation, non-running code path, timing
ambiguity, data ambiguity, or model failure appears, the default behavior is not to stop and not to
guess author intent. The agent must open a problem card and work it like a forensic research object:

1. Record the anomaly with witness, location, provenance, and layer.
2. Classify the problem type: transcription, notation, timing, normalization, scaling, dimensional,
   missing primitive, closure, data semantics, runtime, implementation shortcut, paper-error
   candidate, code-bug candidate, or tool gap.
3. Form competing hypotheses/worlds, including literal paper, derivation-from-primitives, code/YAML,
   standard-literature, implementation shortcut, paper-error/code-bug, and parser/tool artifact.
4. Derive the relevant mathematical artifact from primitives where possible: FOC, law of motion,
   balance sheet, aggregation condition, constraint/complementarity system, measurement equation,
   shock process, state-space map, or likelihood/filter object.
5. Design tests for each hypothesis: algebraic residual, dimensional/unit consistency, timing/state
   consistency, steady-state/log-linearization consistency, closure, literature analogue, Dynare
   diagnostic harness, data-contract check, or TFP shape/likelihood check.
6. Run only tests allowed by the current phase scope.
7. Reject only the tested world or mapping. Do not reject the whole paper or codebase from one failed
   mapping.
8. Promote surviving worlds only with explicit evidence and limitations.
9. If no world can be resolved, record what additional evidence, tool capability, or human judgment
   would be needed.
10. Add a learning note if the problem reveals a repeatable tool-design need.

Continue automatically when the next action is another allowed forensic step. The default posture is
post-doc mode: do not interrupt the principal investigator for every missing source or assumption.
Collect evidence, formulate explicit assumptions, run bounded tests, and write a report for later
human review. Stop only when continuation would require unsafe execution, private or licensed
material beyond approved use, destructive repo actions, untraceable assumptions, or an overclaim.

Safe-action queue rule:

When several next actions are safe, sensible, and not mutually exclusive, the agent must not stop and
ask the human to choose among them. It must convert the options into a bounded action queue, rank the
queue by dependency order and expected information value, execute each allowed item, and update the
problem cards, branch ledgers, process logs, and learning notes after each item. A sentence such as
"next best move: A, B, or C" is not a stop condition when A, B, and C can all be explored safely.

The default queue order is:

1. cheap consistency checks that may invalidate later work;
2. evidence collection or witness inspection needed by multiple branches;
3. primitive derivations and assumption-node expansion;
4. diagnostic branch/runtime/data checks under existing permissions;
5. tool-design harvesting and guidebook notes.

Ask for human intervention only when the queued actions are mutually exclusive in a way that would
materially change the research interpretation, require new permission, require destructive or public
repo actions, require private/large/restricted data, execute unapproved external runtime code, or
force a claim stronger than the evidence ledger supports. Otherwise, run the queue and report the
results afterward.

Review-debt versus hard-stop rule:

The agent must distinguish ordinary review debt from a true stop condition.

- `review_debt` means the result needs later principal-investigator review before it can become a
  correction, implementation claim, public result, or production input. Review debt does not stop
  exploratory forensic work.
- `hard_blocked` means no allowed next forensic action remains under the current permissions,
  evidence, and claim discipline.

Do not stop merely because timing, signs, normalization, units, closure, data semantics, or economic
interpretation need later human review. Instead, record the ambiguity, formulate explicit
assumption nodes or candidate worlds, run all allowed local/public-evidence tests, and mark the
result as review debt. Stop only when the next action would require cloning, installing, external
runtime execution, large/private/restricted data, destructive repo actions, untraceable assumptions,
or a claim stronger than the ledger supports.

Automatic primitive-derivation continuation:

Missing primitive derivation is not a stop condition. It is the default next work order whenever the
agent has enough local evidence to attempt the derivation honestly. The agent should behave like an
entrepreneurial forensic researcher: turn ambiguity into derivation tasks, hypotheses, and tests,
rather than waiting for a perfect specification.

When a problem card, branch, equation, or diagnostic failure says "primitive derivation required",
the agent must automatically create a derivation task card and continue if all of the following are
true:

1. The relevant witnesses are already available in the pilot artifacts or repo-local read-only
   context.
2. The derivation can be attempted with local symbolic algebra, dimensional checks, timing logic,
   accounting identities, balance sheets, FOCs, complementarity representations, or standard
   macro-finance reasoning.
3. The output can be labeled as a candidate derivation or rejected mapping, not a final correction.
4. All assumptions can be written explicitly and attached to the problem card or branch card.
5. The next tests are allowed under the current scope.

The derivation task card must record:

- problem id and branch ids affected;
- primitive target, such as FOC, law of motion, balance sheet, aggregation condition,
  complementarity system, measurement equation, shock process, state-space map, or likelihood
  object;
- source witnesses and their reliability;
- candidate worlds to test;
- explicit assumptions and mappings;
- tests to run now;
- tests blocked by missing evidence;
- update rules for problem cards and branches.

The agent must not stop merely because the derivation is hard, uncertain, or likely to branch. If
new public evidence would help, it should gather it under the external-evidence rule below and cite
it. If an economic assumption is hidden or missing, it should make competing assumptions explicit and
treat them as tree nodes. It should stop only if continuing would require unsafe execution, private
or restricted material, destructive repo actions, untraceable assumptions, or a claim stronger than
the evidence.

External-evidence rule:

When a problem requires new external evidence, the default is to collect bounded public evidence and
write it into the evidence ledger for later human review, not to ask for permission first. The agent
may search, browse, and download small public documents, metadata pages, documentation pages, source
snippets, or citation records when this is needed for forensic reconstruction. It must:

- record the exact URL, title, author/source, access date, hash when a file is downloaded, and short
  result summary;
- quote only within copyright-safe limits and otherwise paraphrase;
- separate evidence from interpretation;
- mark source reliability and whether the evidence is primary, secondary, documentation, code,
  data, or literature;
- store the evidence report under the pilot root;
- update the problem card, branch card, and final report citation list.

External evidence collection does not authorize cloning repositories, installing packages, running
external code, downloading large datasets, executing pydsge, using private credentials, scraping at
scale, or copying large artifacts into a repo. Those remain separate gated actions.

Hidden-assumption rule:

When a branch needs a hidden economic assumption, do not stop and do not silently choose one.
Instead:

- name the assumption gap;
- formulate a finite set of plausible explicit assumption worlds;
- attach each assumption set to a problem-card node or branch node;
- derive and test consequences for each assumption set where possible;
- record rejected, surviving, and untested assumption worlds;
- carry surviving assumption worlds into branch scoring and final reporting.

The goal is not to avoid assumptions. The goal is to make every assumption visible, testable, and
auditable.

Default autonomy ladder:

1. Record anomaly or problem card: always.
2. Search existing witnesses: always.
3. Form competing hypotheses/worlds: always.
4. Attempt primitive derivation from available evidence: always.
5. Run algebra, timing, dimensional, closure, and witness-consistency tests: always when allowed.
6. Create diagnostic branch artifacts: allowed only with explicit branch assumptions and closures.
7. Collect bounded public external evidence with citations: default yes, with a report for later
   human review.
8. Install packages, clone repos, download large datasets, run external code, or execute pydsge:
   ask first.
9. Claim paper typo, code bug, corrected model, Dynare readiness, TFP readiness, or production data
   readiness: require strong recorded evidence.

Bounded forensic model-tree search:

When linear progress blocks on unresolved cross-world issues, switch from a pipeline to a bounded
tree search if the current phase scope and permissions allow it.

Tree structure:

- root question: whether a useful economic mechanism is salvageable;
- unresolved problem cards become decision nodes;
- each node has hypotheses/worlds;
- each branch is a combination of node choices, assumptions, exclusions, and closures;
- each branch gets tests and expected failure modes;
- branch tests generate evidence for pruning, revision, or promotion.

The loop is:

1. Select the highest-value unresolved problem cards.
2. Generate 2-5 candidate branches from plausible combinations of hypotheses.
3. For each branch, write a branch card:
   - branch id;
   - problem-card choices;
   - included equations;
   - excluded equations;
   - assumptions and closures;
   - witness support;
   - primitive derivations required;
   - derivation task cards already attempted or queued;
   - diagnostic tests;
   - expected failure modes;
   - overclaim guardrails.
4. Before declaring a branch blocked by missing derivation, attempt the automatic
   primitive-derivation continuation rule. Mark it blocked only after the local derivation/test
   frontier is exhausted or disallowed.
5. Assign branches to parallel agents only when the user explicitly asks for parallel agents. Each
   agent owns one branch or one disjoint branch cluster.
6. Agents may create `diagnostic_candidate_mod` files only under the pilot workspace and only as
   falsification/evidence instruments.
7. Run allowed diagnostics and record results in a branch ledger.
8. Score branches by:
   - algebraic consistency;
   - witness consistency;
   - closure without invented economics;
   - timing/dimensional consistency;
   - diagnostic success/failure;
   - minimal assumptions;
   - economic plausibility;
   - TFP/data portability.
9. Prune failed branches, refine surviving branches, and loop back to Phase 4 when assumptions or
   problem cards need revision.
10. Limit search by default to 4-5 iterations and 3-5 branches per iteration unless the user approves
   more.
11. End with a dominant surviving world, a reduced salvage candidate, a request for human judgment,
    or a discard recommendation.

Branch prototypes must use names such as `diagnostic_candidate_mod`, never
`reconstructed_bgs_world.mod`, until a dominant closed world is selected.

Dynare `.mod` candidate portfolio rule:

- Unresolved model issues do not mean "no `.mod` file is possible." They mean no
  implementation-ready `.mod` is justified yet.
- Maintain a portfolio of candidate `.mod` instruments, each tied to a branch card and scored by
  pros, cons, witness support, diagnostics, and forbidden claims.
- Phase 5 and Phase 10 must report the number of branch reports, the number of generated diagnostic
  `.mod` files, the branch class of each file, and the next tests that can rank or prune them.
- Do not collapse diagnostic candidates, reduced candidates, source-parity candidates, and OBC
  fixtures into one "blocked Dynare" label.

Allowed statuses:

- `quoted`: exact paper/code/source claim with location.
- `parsed`: extracted by a tool and awaiting later human review.
- `derived`: independently derived in the pilot note.
- `checked`: checked by a deterministic tool or executable fixture.
- `implemented`: present in the Dynare prototype.
- `review_debt`: needs later principal-investigator review before use as a correction,
  implementation claim, public claim, or production input, but exploratory work may continue.
- `blocked`: legacy status; use only when no allowed local/public-evidence forensic action remains.
- `hard_blocked`: cannot proceed without cloning, installing, external runtime execution,
  large/private/restricted data, destructive repo actions, untraceable assumptions, or overclaiming.
- `hypothesis`: plausible correction not yet checked.
- `rejected`: correction or claim shown inconsistent with evidence.
- `candidate_world`: a coherent set of hypotheses proposed for testing.
- `candidate_closed_world`: a candidate world with explicit closures sufficient for diagnostics,
  without implying truth.
- `diagnostic_branch`: a branch selected for falsification/evidence collection.
- `diagnostic_candidate_mod`: a Dynare file used only as a diagnostic instrument.
- `branch_survived`: a branch passed the tests run so far.
- `branch_failed`: a branch failed one or more diagnostics.
- `branch_pruned`: a branch is removed from active search with reasons.
- `dominant_surviving_world`: the strongest current branch after scoring/pruning.
- `loop_back_to_phase4`: diagnostics require revised assumptions or new branch formulation.
- `external_evidence_collected`: bounded public source evidence was collected and cited for later
  human review.
- `assumption_node`: an explicit assumption set promoted into the model-search tree.
- `assumption_world_rejected`: an assumption set failed a specified test.
- `assumption_world_survived`: an assumption set remains plausible after current tests.

Automatic-frontier statuses:

- `auto_certified`: deterministic or near-deterministic agreement from independent evidence and
  consistency checks; no human judgment needed for the stated claim.
- `auto_high_confidence`: multiple evidence channels agree and no contradiction is known, but a
  convention or parser limitation remains visible.
- `auto_hypothesis`: plausible interpretation that survives some checks but lacks enough evidence
  for implementation readiness.
- `blocked_no_human`: the automatic system cannot safely continue after collecting bounded public
  external evidence and converting hidden assumptions into explicit tested assumption nodes.
- `candidate_author_error`: all plausible author-correct hypotheses tested in the pilot fail; this
  is still a candidate error until publication-quality review.
- `unsafe_to_claim`: evidence conflicts or a claim would overstate typo/correction/implementation
  support.

Forensic reconstruction statuses:

- `witness_recorded`: paper/code/literature/data witness captured with provenance, without truth
  claim.
- `world_formulated`: candidate interpretation or derived model world is specified enough to test.
- `world_supported`: a world passes at least one substantive algebra/timing/dimensional/literature
  test.
- `world_rejected`: a world fails a specified test under its own assumptions.
- `surviving_world`: a world remains plausible after current tests.
- `dominant_world`: the best current reconstruction because alternatives are rejected or strictly
  weaker.
- `paper_error_candidate`: all reasonable paper-correct worlds fail for a claim.
- `code_bug_candidate`: code/YAML world fails against derivation and/or internal consistency.
- `unresolved_crossworld`: multiple worlds survive and need stronger evidence or tests.

Forbidden shortcuts:

- Do not silently rewrite paper equations.
- Do not label a paper expression as a typo without evidence and a reviewed alternative.
- Do not label a paper expression as an error until the author-correct hypotheses have been tested
  and rejected under recorded criteria.
- Do not ask "what did the author intend" when the evidence question can be phrased as competing
  consistency hypotheses.
- Do not use `pydsge` runtime behavior as ground truth unless the environment and version are
  recorded.
- Do not infer data transformations, dates, units, or missing-data policy without explicit contract
  approval for production use. For exploratory work, turn alternatives into data-contract
  assumption nodes and review debt.
- Do not claim posterior/HMC readiness from a finite likelihood or successful Dynare run.
- Do not let the paper, code, YAML, or any single MCP become the source of truth. The working source
  of truth is the tested forensic reconstruction ledger.
- Do not treat a non-running package as a reference implementation.
- Do not make implementation work the primary task before the reconstructed world is specified and
  tested.
- Do not hide economic assumptions inside prose, calibration placeholders, or generated code. Turn
  them into explicit assumption nodes.
- Do not ask for human permission merely to inspect bounded public sources needed for the forensic
  evidence ledger. Collect the evidence, cite it, and report the result for later review.

## Final Human-Readable Academic Report Requirement

The pilot must end with an extremely detailed LaTeX report that can stand on its own as a
human-readable academic reconstruction, not a machine log bundle. This is not an optional polish
artifact. It is the main scholarly record of the exploratory work and should be readable by a
macroeconomist or macro-finance researcher who has the normal academic background but has not lived
inside the chat transcript, phase logs, or problem-card JSON.

The report standard is a full-length thesis-style technical reconstruction, annotated replication
monograph, or extended technical appendix, not an operations report. Long is acceptable and often
desirable. A few hundred pages is not a problem if the length preserves derivations, evidence,
alternative worlds, proofs, and auditability. Do not compress away mathematical detail to make the
report look tidy. The report must teach the reader the paper's model, explain the economic
mechanism, define the notation, state the disputed equations in plain language, and then present
mathematical propositions, derivations, proofs, and alternative candidate worlds. Labels such as
`C.75 discount factor/sign issue` are not acceptable as standalone exposition. They must be
translated into reader-facing statements such as "the household stochastic discount factor and
deposit-return condition imply a negative log-linear deposit-rate term, while one paper transcription
appears to imply the opposite sign."

The report should be structured as an academic monograph, using chapters rather than a flat report.
Every substantive claim in the main text must be classified as one of:

- `proved`: derived in the report from stated assumptions, with algebra/proof shown;
- `cited`: supported by a paper, code/YAML, data, documentation, or literature witness cited in the
  report;
- `diagnostic`: supported only as a diagnostic test result, not as an economic truth claim;
- `conjecture`: plausible but not yet proved or externally validated;
- `review_debt`: needs later principal-investigator review before correction or implementation;
- `blocked`: cannot be advanced without new evidence, runtime approval, or economic judgment.

No claim may appear merely because it is convenient for the narrative. If a statement is not proved,
cited, diagnostic, or explicitly conjectural, it should be removed or converted into a question.

Thesis-standard acceptance discipline:

- `review_debt` is honest but does not count as chapter acceptance.
- A report with material review debt is `draft_with_review_debt` or `blocked_thesis_dossier`, not
  final.
- LaTeX build success is a technical build gate only. It is never evidence of scholarly adequacy.
- Independent adversarial critic review is mandatory before a report can be called
  `thesis_grade_candidate`.
- The independent critic has hard veto power. A veto is binding; the author/orchestrator cannot
  override it by arguing that the draft improved or that the issue is only review debt.
- At least ten substantive author/critic revision-audit rounds must be completed and logged before
  any `thesis_grade_candidate` label. Ten rounds are a minimum, not a stopping target.
- If the critic identifies missing derivation, citation, evidence, model atlas content, equation
  status coverage, or implementation logic, the next action is a proof/evidence work package rather
  than prose smoothing.
- Relative improvement over an earlier artifact is not an acceptance criterion.
- Audit is admission control. A failed audit sends the chapter back to research/proof/evidence work
  or to a blocked-work docket; it is not merely a post-hoc label.
- Thin substantive chapters are non-chapters. A chapter with only a few pages of label-driven prose
  must be vetoed unless it is explicitly front matter, an index, or a blocked-work docket.

Length discipline:

- Prefer complete derivations over brevity.
- Prefer explicit witness tables over hidden citations.
- Prefer parallel presentation of alternative worlds over a single compressed conclusion.
- Prefer appendices for long algebra, page-crop transcripts, symbol maps, branch ledgers, and test
  outputs instead of deleting them.
- A concise executive summary is useful, but the full report should be exhaustive enough to support
  detective work and later implementation without re-running the entire pilot.

Required output:

- `04_model_note/final_bgs_forensic_reconstruction_report.tex`
- `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX tooling is available
- `04_model_note/monograph_work/claim_registry.json`
- `04_model_note/monograph_work/proof_obligation_ledger.json`
- `04_model_note/monograph_work/source_to_chapter_map.md`
- `04_model_note/monograph_work/mod_candidate_to_chapter_map.md`
- `04_model_note/monograph_work/model_atlas_status.md`
- `04_model_note/monograph_work/chapter_acceptance_matrix.md`
- `04_model_note/monograph_work/thesis_gate_review.md`
- `04_model_note/monograph_work/review_rounds/round_01/` through at least `round_10/`
- `04_model_note/monograph_work/chapter_work_packages/`
- `04_model_note/monograph_work/claude_plan_meta_review/`
- `04_model_note/monograph_work/objective_class_ledger.md`

The main body of the report must include, in this order:

1. **Executive academic summary.** State the paper, the economic question, the proposed mechanism,
   what was reconstructed, what remains doubtful, whether a corrected candidate model exists, and
   whether Dynare/TFP implementation is justified.
2. **Self-contained model summary.** Explain the original paper's model blocks: households,
   firms, banks/intermediaries, central bank/QE policy, government/asset markets, shocks,
   measurement equations, and estimation target. This section should be understandable before the
   reader sees any issue ledger.
3. **Notation and normalization guide.** Define symbols, timing, hats/log deviations, steady-state
   ratios, growth normalizations, rates, spreads, and sectoral versus aggregate asset variables.
4. **Corrected annotated candidate specification.** Present the best current candidate model block
   by block. For every equation, mark one of: accepted, corrected candidate, branch-dependent,
   unresolved review debt, or rejected mapping. The annotation must explain why.
5. **Proposition-proof issue sections.** For each substantive doubt, write an academic exposition:
   - the economic object being studied;
   - the original paper expression and location;
   - the code/YAML or other witness expression;
   - the primitive derivation target;
   - a proposition stating the claim under explicit assumptions;
   - a proof or derivation, with algebra shown;
   - alternative possible worlds when more than one interpretation survives;
   - rejected worlds and exact mathematical reason for rejection;
   - conclusion in reader language, not just equation labels.
6. **Alternative-world map.** When several possibilities remain, show the branch structure and
   consequences for the model, Dynare implementation, data contract, and TFP port.
7. **Dynare implementation status.** Include the `.mod` candidate portfolio. Explain which
   candidates exist, what each tests, the pros and cons of each branch, why none is
   implementation-ready yet if that remains true, and identify the smallest evidence/proof/runtime
   tests needed to rank or promote a candidate.
8. **TFP and likelihood/filter status.** Explain whether the reconstructed model and data contract
   are sufficient for fixed-parameter likelihood/filter validation and later TFP porting.
9. **Human intervention checklist.** Ask for precise academic decisions, not vague review:
   e.g. "review page crop for the deposit-return condition sign", "choose between bank-held and
   aggregate-asset entry law worlds", or "approve reduced model that omits unresolved OBC block."
10. **Tool-design lessons.** Explain what the three MCPs did well, what failed, and what new MCP,
    skill, schema, or standard prompt is required.

Before writing or integrating final prose, Phase 10 must run a monograph-dossier readiness audit:

1. inventory all source witnesses, derivations, diagnostics, implementation candidates, process
   notes, and raw logs;
2. create the claim registry, proof-obligation ledger, source-to-chapter map, `.mod`
   candidate-to-chapter map, model-atlas status file, and chapter outline;
3. turn every missing safe research-writing input into a queued derivation/evidence/data/TFP/Dynare
   work package;
4. execute all compatible safe work packages or mark them blocked with evidence;
5. run chapter admission control for every substantive chapter;
6. reject thin or incomplete chapters before drafting/integration;
7. only then draft or integrate the monograph chapters.

The `.mod` candidate portfolio is required but not sufficient. A run that documents the candidate
`.mod` files while omitting the model atlas, mathematical proofs, data/measurement semantics,
alternative-world tree, or tool-design lessons still fails the final-report requirement.

The Phase 10 author/critic loop must create a review-round trail. Each round must record the
critic's vetoes, author responses, evidence/proof work performed, affected chapters, gate outcomes,
and remaining blockers. Empty or cosmetic rounds do not count toward the ten-round minimum. If a
gate fails in round 10, the author continues into round 11 and beyond unless the remaining blocker
requires private evidence, unsafe execution, or principal-investigator economic judgment.

A counted author/critic round must close at least one failed gate, add proof/evidence/diagnostic
material, convert ambiguity into a concrete work package or blocked decision, reject a world by
test, or change implementation/data/TFP readiness with evidence. Restatement-only, copyediting-only,
and rebuttal-only rounds do not count.

Every Phase 9/10 work package and review-round response must declare
`objective_class: tool_design | research_salvage | local_bgs_repair` and `objective_rationale`.
Items that are only `local_bgs_repair` are forbidden unless the user separately approves BGS repair
as an objective. When multiple safe tasks are available, prefer work that advances both the thesis
gates and the pilot's tool-design/research-salvage objective.

At the end of Phase 10, Codex must also run a Claude Code meta-review loop over the governing plan
set and completion standard. This is separate from chapter/content criticism. Claude Code reviews
the master program, Phase 9, Phase 10, thesis governance, monograph plan, and consistency audit as a
skeptical program-design examiner. Codex must audit Claude's review, patch valid or ambiguous
concerns, and rerun Claude review until Claude explicitly accepts or ten iterations are exhausted.
Claude has hard veto power over plan readiness. A vetoed iteration counts only if Codex produces a
concrete plan patch or cited evidence that the requirement already exists; rebuttal-only responses
do not count. If Claude has not accepted by iteration 10, the status is
`blocked_pending_claude_plan_acceptance`, and Codex must write
`04_model_note/monograph_work/claude_plan_meta_review/final_unresolved_meta_review_matrix.md`.

Machine-oriented material belongs in appendices, not as the narrative spine:

- full source and evidence provenance tables;
- paper/YAML/code/literature witness ledgers;
- equation and notation ledger tables;
- problem cards;
- derivation task cards;
- assumption nodes;
- branch cards and scorecards;
- all tests attempted, including blocked tests;
- MCP/tool gaps and anti-drift audit.

The final LaTeX report should make it possible for the principal investigator to review the work
afterwards without reading the full chat transcript or raw JSON logs. A useful test is: a
macro-finance reader should be able to learn what the paper was trying to do, what is mathematically
doubtful, what candidate correction is proposed, and what must happen before implementation.

Final-report thesis gates:

1. Reader self-containment gate.
2. Model atlas gate.
3. Equation completeness gate.
4. Proof/citation gate.
5. Alternative-world gate.
6. Implementation gate.
7. Human-intervention precision gate.
8. Adversarial-review gate.
9. Build and usability gate.

If any gate fails, do not call the report final. Produce a blocked thesis dossier and a ranked
work-package list for the missing derivations, evidence, citations, page crops, data semantics, or
implementation gates.

## Workspace Layout

Use a single pilot root outside the repos for generated work:

```text
/tmp/dynaremcp_bgs_real_test/
  00_sources/
  01_research_assistant/
  02_mathdev/
  03_dynaremcp/
  04_model_note/
  05_dynare_model/
  06_tfp_contract/
  07_process_logs/
  08_mcp_improvement_backlog/
  09_learning_notes/
```

If long-lived artifacts should be committed later, copy only reviewed summaries and small fixtures
back into a repo after a separate commit plan. Do not commit downloaded PDFs, external replication
trees, or large data/posterior artifacts by default.

## Governed Subplan Index

Each phase has a dedicated governed subplan. These subplans are planning artifacts, not execution
evidence. During the real test, execute them in order. A veto is normally a binding work order:
create proof/evidence/revision tasks, execute all safe compatible tasks, and rerun the audit. Stop
only when the subplan's true veto condition requires human judgment, unsafe permission, private
evidence, or an unsupported public claim.

| Phase | Subplan |
| --- | --- |
| 0. Baseline, permissions, and scope | `docs/plans/dynaremcp_bgs_real_test_phase_0_baseline_permissions_scope_2026-05-14.md` |
| 1. Literature intake and evidence bundle | `docs/plans/dynaremcp_bgs_real_test_phase_1_literature_intake_2026-05-14.md` |
| 2. Replication-code and data triage | `docs/plans/dynaremcp_bgs_real_test_phase_2_replication_code_data_triage_2026-05-14.md` |
| 3. Equation, notation, and assumption ledger | `docs/plans/dynaremcp_bgs_real_test_phase_3_equation_assumption_ledger_2026-05-14.md` |
| 3b. Manual transcription and reviewed comparison gate | `docs/plans/dynaremcp_bgs_real_test_phase_3b_manual_transcription_review_2026-05-14.md` |
| 3c. Automatic evidence triangulation and hypothesis frontier | `docs/plans/dynaremcp_bgs_real_test_phase_3c_auto_hypothesis_frontier_2026-05-15.md` |
| 3d. Mathematical hypothesis validation | `docs/plans/dynaremcp_bgs_real_test_phase_3d_math_hypothesis_validation_2026-05-15.md` |
| 4. Corrected annotated model specification | `docs/plans/dynaremcp_bgs_real_test_phase_4_corrected_annotated_model_spec_2026-05-14.md` |
| 5. Dynare prototype construction | `docs/plans/dynaremcp_bgs_real_test_phase_5_dynare_prototype_2026-05-14.md` |
| 6. Data and measurement contract | `docs/plans/dynaremcp_bgs_real_test_phase_6_data_measurement_contract_2026-05-14.md` |
| 7. State-space and fixed-parameter likelihood/filter readiness | `docs/plans/dynaremcp_bgs_real_test_phase_7_state_space_likelihood_readiness_2026-05-14.md` |
| 8. TFP porting plan and skeleton | `docs/plans/dynaremcp_bgs_real_test_phase_8_tfp_porting_plan_2026-05-14.md` |
| 9. Process recording and MCP improvement backlog | `docs/plans/dynaremcp_bgs_real_test_phase_9_process_recording_backlog_2026-05-14.md` |
| 10a. Research dossier construction | `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md` |
| 10. Final review and decision | `docs/plans/dynaremcp_bgs_real_test_phase_10_final_review_decision_2026-05-14.md` |

Consistency audit:

- `docs/plans/dynaremcp_bgs_real_test_subplan_consistency_audit_2026-05-14.md`

## MCP Responsibilities

### ResearchAssistant

Primary role: literature and evidence intake.

Use it to:

- ingest or register the BGS PDF,
- record metadata and bibliographic context,
- parse PDF text with parser capability metadata,
- extract section/equation candidates when possible,
- link paper, code, data, and notes,
- maintain review statuses,
- export approved context for MathDevMCP and DynareMCP.

Expected outputs:

- `paper_record.json`,
- `parser_capability_report.json`,
- `paper_text_extract.txt`,
- `section_index.json`,
- `equation_candidate_index.json`,
- `bibliography_context.json`,
- `approved_context_export.json`,
- ResearchAssistant friction log.

### MathDevMCP

Primary role: mathematical and document consistency audit.

Use it to:

- index the pilot LaTeX note and reconstructed equation appendix,
- locate equation labels and assumptions,
- audit derivation steps where symbolic/matrix checks are possible,
- compare labeled equations with code snippets,
- audit temporal/timing contracts for DSGE variables,
- produce proof/derivation packets with explicit certification boundaries.

Expected outputs:

- `mathdev_latex_index.json`,
- `equation_label_map.json`,
- `assumption_manifest.json`,
- `derivation_audit_packets/`,
- `temporal_contract_audits/`,
- `paper_vs_model_issue_table.json`,
- MathDevMCP friction log.

### DynareMCP

Primary role: reconstruction test harness, fallible code/YAML witness inspection,
data/measurement contract, and eventual TFP port readiness.

Use it to:

- triage any local replication/code bundle if available,
- draft data contracts from model/data/script evidence,
- build a Dynare `.mod` test harness only after a closed surviving reconstructed world exists,
- inspect symbols, equations, timing, residuals, and solution artifacts,
- generate state-space skeletons where decision-rule artifacts exist,
- validate controlled fixed-parameter likelihood/filter evidence,
- draft Python/TFP scaffolding only after the Dynare front end and data contract are stable.

Expected outputs:

- `replication_triage.json`,
- `paper_code_audit.json`,
- `data_contract_draft.json`,
- `data_contract_approved_or_blocked.json`,
- `reconstructed_bgs_world.mod`,
- `model_ir_v2.json`,
- `dynare_run_result.json`,
- `state_space_skeleton.json`,
- `tfp_port_contract.md`,
- DynareMCP friction log.

## Phase 0 - Baseline, Permissions, And Scope

Motivation:

- A real pilot touches public PDFs, possibly source code, data, generated LaTeX, and temporary
  model artifacts. Scope and permissions must be explicit before execution.

Instructions:

1. Confirm the three repo states and record commits.
2. Create the pilot workspace under `/tmp/dynaremcp_bgs_real_test`.
3. Record allowed network actions:
   - download/read the public paper PDF,
   - optionally inspect public author/code pages,
   - do not clone or install replication packages until Phase 2 explicitly justifies it.
4. Record forbidden actions:
   - no full MCMC,
   - no posterior download by default,
   - no large artifact commit,
   - no claim of paper typo without issue evidence.
5. Create `07_process_logs/run_manifest.md` with:
   - commands,
   - tool versions,
   - git SHAs,
   - human decisions,
   - stopped/blocked steps.

Success criteria:

- pilot workspace exists,
- repo states recorded,
- permissions and vetoes recorded,
- no code/data execution has started.

Veto:

- stop if repo state is dirty in a way that would make results unreproducible,
- stop if the user does not approve public PDF/code access.

## Phase 1 - Literature Intake And Evidence Bundle

Motivation:

- The first real question is "what exactly did the paper say, and with what extraction quality?"
  ResearchAssistant should establish provenance before any model correction starts.

Instructions:

1. Use ResearchAssistant to ingest/register the BGS PDF from the public URL or a local downloaded
   copy.
2. Run parser readiness checks before trusting extraction:
   - `ra doctor --matrix`,
   - `ra parser-tool-matrix`,
   - `ra parse-pdf --pdf <bgs.pdf>`.
3. Build a paper record:
   - title,
   - authors,
   - date/version,
   - publication status,
   - abstract,
   - section outline,
   - equation candidates,
   - parser limitations.
4. Search and record related author/source pages only as provenance, not as mathematical truth.
5. Export an approved/reviewed context bundle for downstream tools.

ResearchAssistant tests/checks:

- parser output exists and records capability limits,
- paper metadata is reviewable,
- equation candidates have page/section provenance where available,
- unsupported extraction is marked `blocked` or `needs_review`.

Outputs:

- `01_research_assistant/paper_record.json`,
- `01_research_assistant/parser_capability_report.json`,
- `01_research_assistant/equation_candidate_index.json`,
- `01_research_assistant/approved_context_export.json`,
- `07_process_logs/research_assistant_phase_1.md`.

Success criteria:

- every downstream equation reference can point to PDF page/section/source text or is marked
  `missing_provenance`,
- parser limitations are explicit.

Veto:

- stop if PDF extraction is too poor to support equation indexing and no manual extraction plan is
  accepted.

## Phase 2 - Replication-Code And Data Triage

Motivation:

- The paper alone may be insufficient. The author's source package can reveal executable equations,
  data transformations, measurement conventions, and estimation assumptions.

Instructions:

1. Locate public replication/code links from the author page or paper references.
2. Before cloning:
   - record URL,
   - expected size,
   - license/reuse notes if visible,
   - whether the user approves cloning into `/tmp/dynaremcp_bgs_real_test/00_sources`.
3. If approved, clone or download read-only source into the pilot workspace, not into any MCP repo.
4. Run DynareMCP `triage_replication` on the local source tree.
5. Record:
   - model spec files,
   - scripts,
   - data files,
   - package imports,
   - hard-coded paths,
   - missing posterior artifacts,
   - expensive execution paths.
6. Do not install old package dependencies in this phase.

DynareMCP tests/checks:

- `triage_replication` returns a static manifest,
- blockers are classified by layer,
- pydsge dependency is optional/blocked unless a later phase approves runtime work.

Outputs:

- `03_dynaremcp/replication_triage.json`,
- `03_dynaremcp/source_manifest.json`,
- `07_process_logs/replication_source_decisions.md`.

Success criteria:

- executable sources and data evidence are inventoried,
- runtime/install blockers are known,
- no environment mutation was required.

Veto:

- stop before cloning if user does not approve,
- stop if source license or size makes the pilot inappropriate,
- stop if meaningful triage would require old package installation before static audit.

## Phase 3 - Forensic Equation, Notation, And Assumption Ledger

Motivation:

- The main scientific risk is not parser failure; it is semantic mismatch: paper notation,
  derivation shortcuts, code equations, timing, and measurement conventions may differ.
- The paper and code may both be wrong. The ledger must therefore represent witnesses, derived
  equations, and candidate worlds separately.

Instructions:

1. Create a LaTeX working note in `04_model_note/bgs_annotated_model_note.tex`.
2. For each model block, create witness records:
   - paper equation ID/page,
   - transcribed equation,
   - code/YAML/source counterpart if any,
   - related-literature counterpart if available,
   - witness reliability grade,
   - whether the witness is literal, parsed, derived, executable, or metadata-only.
3. For each model block, create candidate worlds:
   - literal paper world,
   - derivation-from-primitives world,
   - code/YAML world,
   - standard-literature world,
   - implementation-shortcut world,
   - paper-error/code-bug world.
4. For each world, record:
   - variables and timing,
   - assumptions,
   - implied equations,
   - tests to run,
   - expected failures if the world is wrong,
   - status.
5. Use MathDevMCP to index the note:
   - `search_latex`,
   - `latex_label_lookup`,
   - `audit_derivation_v2_label` where applicable.
6. Use MathDevMCP temporal contract audit for DSGE timing-sensitive equations:
   - current vs lagged vs expected variables,
   - predetermined states,
   - exogenous shocks,
   - measurement timing.
7. Use DynareMCP `paper_code_audit` only as a witness-comparison aid, not as truth.
8. Keep issue language forensic:
   - "world W1 rejected by algebra",
   - "code/YAML witness inconsistent with derived block",
   - "paper-error candidate after paper-correct worlds fail",
   - "code-bug candidate after code world fails",
   - not "paper is wrong" or "code is right" without the world-test ledger.

Outputs:

- `04_model_note/bgs_annotated_model_note.tex`,
- `02_mathdev/equation_label_map.json`,
- `02_mathdev/assumption_manifest.json`,
- `02_mathdev/temporal_contract_audits/`,
- `03_dynaremcp/paper_code_audit.json`,
- `04_model_note/issue_ledger.csv` or `.json`,
- `04_model_note/world_hypothesis_ledger.json`,
- `04_model_note/witness_reliability_ledger.json`.

Success criteria:

- each important equation has a stable label,
- each witness is separated from each derived claim,
- each proposed reconstruction has provenance, tests, and status,
- timing and assumptions are explicit enough to decide whether implementation is a meaningful test.

Veto:

- stop only if equation transcription is too uncertain to support any source-anchored witness
  record. If it is too uncertain for implementation but still usable as a noisy witness, record
  review debt and continue forensic testing.
- do not stop merely because a correction or branch requires economic judgment. Record explicit
  competing assumption nodes and continue with tests. Stop only if a definitive correction,
  implementation-ready claim, or public claim would require human judgment not supplied by the
  ledger.

Phase 3a/3b execution refinement after the first pilot run:

- Phase 3a raw-YAML intake is complete and should not be repeated unless hashes change or the user
  explicitly requests a refresh.
- The Phase 3a worklist is not a reviewed equation ledger and cannot justify Phase 4 by itself.
- Phase 3b must manually transcribe a bounded set of paper equations into a controlled note before
  MathDevMCP derivation audits or DynareMCP paper-code audits are treated as meaningful.
- Use MathDevMCP only on reviewed/transcribed equations, not on raw parser output.
- Phase 3c and 3d add automatic world formulation and mathematical validation. Use their outputs to
  upgrade worlds, reject specific mappings, and identify remaining cross-world blockers.
- Stop before Phase 4-full if Phase 3 cannot identify a surviving reconstructed world or a
  deliberately scoped surviving subset. A paper/YAML match alone is not enough.

## Phase 4 - Reconstructed Model World Specification

Motivation:

- Before writing Dynare code, the pilot needs a reconstructed model-world specification that
  separates witnesses from derivations and says which world survives which tests. "Corrected" means
  "best current reconstruction under explicit tests", not "paper intent guessed".

Instructions:

1. Organize the annotated model note into blocks:
   - households,
   - firms,
   - banking/intermediation/QE block,
   - monetary/fiscal policy,
   - market clearing,
   - shocks,
   - measurement equations,
   - data transformations,
   - parameter definitions.
2. For each block, include:
   - original paper expression,
   - code/YAML witness expression,
   - derived expression from primitives or local algebra,
   - surviving world expression,
   - issue explanation,
   - evidence source,
   - rejected worlds and why they fail,
   - Dynare implementation notes,
   - TFP implementation notes.
3. Run MathDevMCP derivation/claim audits on labeled correction claims where possible.
4. Create a cross-world blocker checklist for unresolved model choices.
5. For each blocker caused by a missing primitive derivation, automatically open a derivation task
   card and attempt the local derivation/test frontier before marking the blocker as stopped:
   - derive from primitives where possible;
   - formulate at least two plausible worlds when the derivation is ambiguous;
   - run local algebra, dimensional, timing, or closure tests when allowed;
   - update problem cards and branch cards with derived, rejected, surviving, or blocked status.
6. If the frontier needs public external evidence, collect bounded evidence with citations and
   update the external evidence ledger.
7. If the frontier needs hidden assumptions, turn them into explicit assumption nodes and branch
   choices.
8. Mark `blocked` only after the automatic derivation/evidence/assumption frontier is exhausted or
   would require private evidence, large downloads, external runtime execution, destructive repo
   actions, untraceable assumptions, or overclaiming.

Outputs:

- `04_model_note/bgs_annotated_model_note.tex`,
- `04_model_note/bgs_annotated_model_note.pdf` if LaTeX builds,
- `04_model_note/model_block_status.json`,
- `04_model_note/human_review_checklist.md`.

Success criteria:

- the note can be read as a reconstruction spec,
- all unresolved choices are visible,
- no correction is hidden inside code only.

Veto:

- stop before Dynare implementation if major equilibrium conditions remain ambiguous after the
  automatic primitive-derivation continuation has been attempted and recorded.

## Phase 5 - Dynare Reconstruction Test Harness

Motivation:

- Dynare is a test harness for a surviving reconstructed world, not proof that the paper or code is
  right. It gives equation/timing/residual diagnostics before TFP complexity.

Instructions:

1. Create `05_dynare_model/reconstructed_bgs_world.mod` only after a closed world or deliberately
   reduced closed world is specified.
2. Start with a minimal test world if the full model is too large:
   - declarations,
   - parameters,
   - steady-state placeholders,
   - core equilibrium conditions,
   - shocks.
3. Use DynareMCP:
   - `analyze_model_source`,
   - `extract_symbol_table`,
   - `list_equations`,
   - `inspect_timing`,
   - `evaluate_residuals` or `evaluate_dynare_residuals`,
   - `run_model` only when syntax/timing passes.
4. Feed model errors back into the world hypothesis ledger and annotated note.
5. Do not force the model to solve by hiding equations, changing economics silently, or adding
   unexplained residual wedges.
6. If DynareMCP or static checks reveal a missing primitive, timing ambiguity, or closure ambiguity,
   do not stop immediately. Return to the automatic primitive-derivation continuation loop:
   - create or update a derivation task card;
   - derive/test what can be derived locally;
   - revise the branch card;
   - retry only diagnostics justified by the revised branch.
7. If the branch would need public evidence, collect bounded evidence with citations. If it would
   need hidden closures or economic assumptions, convert them into explicit assumption nodes and
   branch choices. Stop only when the branch would need private evidence, large downloads, external
   runtime execution, destructive repo actions, untraceable assumptions, or overclaiming to
   continue.
8. Maintain `05_dynare_model/mod_candidate_portfolio.md` throughout Phase 5. It must list every
   branch report and every generated `.mod` candidate, with branch-world meaning, pros, cons,
   included/excluded equations, diagnostics run, diagnostics blocked, score, and next tests.

Outputs:

- `05_dynare_model/reconstructed_bgs_world.mod`,
- `05_dynare_model/mod_candidate_portfolio.md`,
- `03_dynaremcp/model_ir_v2.json`,
- `03_dynaremcp/dynare_analysis.json`,
- `03_dynaremcp/dynare_run_result.json`,
- `04_model_note/implementation_delta_log.md`.

Success criteria:

- Dynare source parses or fails with documented blockers,
- symbol/equation/timing reports are available,
- residual or run diagnostics are connected back to issue records.
- failures are interpreted as world-test results, not as automatic paper/code truth.

Veto:

- stop if successful Dynare execution requires undocumented economic changes,
- stop if the model cannot be meaningfully reduced and the full system remains under-specified.

## Phase 6 - Data And Measurement Contract

Motivation:

- A macro-finance model can be algebraically coherent and still empirically wrong if observables,
  dates, units, scaling, missing data, and transformations are wrong.

Instructions:

1. Inventory data evidence from the paper and replication scripts.
2. Use DynareMCP:
   - `inspect_observation_mapping`,
   - `draft_data_contract`,
   - `validate_data_contract`,
   - `preview_data_contract_transforms`.
3. Record decisions for:
   - observable ordering,
   - sample start/end,
   - frequency,
   - units,
   - scaling,
   - ELB/ZLB transformations,
   - missing-data policy,
   - measurement-noise covariance.
4. For every assumption that affects likelihood/filter behavior, create explicit assumption nodes
   and data-contract choices. Do not silently approve production behavior. Human review is required
   before a production likelihood/filter claim, but exploratory formula/data-contract branches may
   be documented and scored.

Outputs:

- `03_dynaremcp/data_contract_draft.json`,
- `03_dynaremcp/data_contract_approved_or_blocked.json`,
- `03_dynaremcp/transform_preview.json`,
- `04_model_note/data_measurement_appendix.tex`.

Success criteria:

- likelihood/filter validation has an approved or explicitly blocked data contract,
- no data transform is inferred silently.

Veto:

- stop only if data semantics would require private data, large downloads, untraceable
  transformations, or production likelihood/filter claims. Otherwise document alternative
  data-contract assumption nodes for later human review.

## Phase 7 - State-Space And Fixed-Parameter Likelihood/Filter Readiness

Motivation:

- The bridge from Dynare to TFP should pass through fixed-parameter state-space and filter
  validation before any posterior/HMC work.

Instructions:

1. If Dynare decision-rule artifacts exist, use DynareMCP `generate_state_space_skeleton`.
2. Create an LGSSM/readiness payload where the model block permits linear-Gaussian diagnostics.
3. Run controlled likelihood/filter checks only under an approved data contract.
4. If pydsge runtime is later approved and available, treat it as an optional reference backend; do
   not make it a prerequisite.
5. Record whether TFP port can start:
   - `ready_for_tfp_scaffold`,
   - `ready_with_caveats`,
   - `blocked`.

Outputs:

- `03_dynaremcp/state_space_skeleton.json`,
- `03_dynaremcp/reference_likelihood_validation.json`,
- `06_tfp_contract/tfp_port_contract.md`,
- `06_tfp_contract/blocked_items.json`.

Success criteria:

- TFP-port decision is evidence-backed,
- any finite likelihood result is not confused with posterior readiness.

Veto:

- stop if likelihood/filter validation depends on unapproved transformations or ambiguous
  observable ordering.

## Phase 8 - TFP Porting Plan And Skeleton

Motivation:

- TFP implementation should begin only after the Dynare model, data contract, and state-space
  evidence identify what should be ported.

Instructions:

1. Use DynareMCP `draft_python_model` and `draft_tfp_estimation` only for approved model subsets.
2. Create a TFP module plan:
   - residual functions,
   - parameter transforms,
   - steady-state/calibration functions,
   - transition and measurement functions,
   - likelihood/filter wrapper,
   - posterior/HMC placeholders marked blocked until parity evidence exists.
3. Create tests to preserve correspondence:
   - equation residual parity,
   - timing/order parity,
   - data-contract materialization,
   - fixed-parameter likelihood/filter parity.

Outputs:

- `06_tfp_contract/tfp_module_plan.md`,
- `06_tfp_contract/generated_scaffold_manifest.json`,
- `06_tfp_contract/tfp_test_plan.md`.

Success criteria:

- TFP port has a test-first roadmap,
- unsupported posterior/HMC claims remain blocked.

Veto:

- stop if generated code would outrun verified model/data evidence.

## Phase 9 - Process Recording And MCP Improvement Backlog

Motivation:

- The pilot should improve the three MCPs. Every friction point is data.

Instructions:

1. Maintain one process log per phase under `07_process_logs`.
2. For each tool call or manual step, record:
   - command/tool,
   - inputs,
   - outputs,
   - elapsed time where useful,
   - success/failure/blocker,
   - whether the output was directly useful,
   - missing capability.
3. Create improvement backlogs per tool:
   - ResearchAssistant gaps,
   - MathDevMCP gaps,
   - DynareMCP gaps,
   - cross-MCP orchestration gaps.
4. Classify each gap:
   - blocker,
   - high-value improvement,
   - nice-to-have,
   - false alarm/user education.
5. Convert top gaps into separate implementation plans only after the pilot summary is reviewed.
6. Maintain an external evidence ledger for every bounded public source collected in post-doc mode:
   URL, citation, access date, source type, hash if downloaded, result summary, reliability, and
   linked problem/branch IDs.
7. Maintain an assumption-node ledger for every explicit economic assumption set introduced during
   the search.
8. Prepare the raw material for the final detailed LaTeX report, including tables for witnesses,
   assumptions, derivations, branch tests, blocked tests, and MCP gaps.
9. Prepare the Phase 10 Claude Code meta-review packet seed:
   - master program path;
   - Phase 9 subplan path;
   - Phase 10 subplan path;
   - thesis governance path;
   - monograph execution plan path;
   - consistency audit path;
   - current completion standard summary;
   - known weak points Claude should attack;
   - exact acceptance question for Claude;
   - maximum loop count of ten.
10. Prepare an objective-class ledger that marks every backlog, handoff, and Phase 10 seed item as
    `tool_design`, `research_salvage`, or `local_bgs_repair`, with rationale.

Outputs:

- `08_mcp_improvement_backlog/research_assistant_gaps.md`,
- `08_mcp_improvement_backlog/mathdevmcp_gaps.md`,
- `08_mcp_improvement_backlog/dynaremcp_gaps.md`,
- `08_mcp_improvement_backlog/cross_mcp_orchestration_gaps.md`,
- `07_process_logs/tool_call_trace.jsonl`,
- `07_process_logs/external_evidence_ledger.json`,
- `04_model_note/assumption_node_ledger.json`,
- `04_model_note/monograph_work/phase9_handoff/claude_meta_review_packet_seed.md`,
- `04_model_note/monograph_work/phase9_handoff/objective_class_ledger.md`,
- `07_process_logs/final_pilot_report.md`.

Success criteria:

- every proposed MCP improvement is tied to observed pilot evidence,
- no improvement request is based only on hypothetical discomfort,
- Phase 10 has a Claude Code meta-review packet seed covering the master program, Phase 9,
  Phase 10, and completion standard,
- the objective-class ledger exists and no `local_bgs_repair`-only item is approved without
  separate user approval.

## Phase 10a - Research Dossier Construction

Motivation:

- The previous report failed because Phase 10 tried to perform research, derivation, evidence
  collection, writing, audit, and final synthesis in one phase.
- A thesis-grade monograph must be assembled from admitted research dossiers, not from raw logs,
  partial ledgers, or a last-minute writing pass.
- Phase 10a is the missing research/write/audit loop between process recording and final review.

Instructions:

1. Read `docs/plans/dynaremcp_bgs_real_test_phase_10a_research_dossier_construction_2026-05-16.md`.
2. Create a dossier index under `04_model_note/research_dossiers/dossier_index.md`.
3. Build one dossier per required economic block or disputed object:
   - original-model atlas and mechanism;
   - notation, timing, units, normalizations, and measurement dictionary;
   - household block C.52-C.57;
   - real-side block C.58-C.68;
   - banking/intermediary block including C.71, C.75, C.76, and C.77;
   - policy/QE/OBC/lower-bound block including C.80;
   - measurement/data/likelihood target including Appendix A;
   - annotated candidate specification and equation-status table;
   - alternative-world tree and branch-pruning evidence;
   - Dynare `.mod` candidate portfolio and promotion ladder;
   - TFP/state-space/likelihood readiness contract;
   - tool-design lessons and MCP requirements.
4. For each dossier, run the loop:
   `research -> think -> collect evidence -> derive -> write dossier -> audit -> revise`.
5. Use ResearchAssistant for source/citation/page/witness packets, MathDevMCP for derivations and
   proof checks, and DynareMCP for equation inventory, timing, diagnostic `.mod`, and readiness
   gates.
6. Require every dossier and work item to declare
   `objective_class: tool_design | research_salvage | local_bgs_repair` and
   `objective_rationale`.
7. Forbid `local_bgs_repair`-only dossiers or tasks unless the user separately approves BGS repair
   as an objective.
8. Send each dossier to an independent critic. A veto creates research/evidence/proof work, not
   prose smoothing.
9. Admit a dossier only if it is self-contained, cites its witnesses, proves or blocks its
   mathematical claims, states alternative worlds, records implementation implications, and has no
   unresolved critic veto.
10. If a dossier cannot be admitted, write a precise blocked status and the exact evidence/proof or
    human-decision requirement.
11. Write `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`.
12. For every dossier, record target chapter(s), admission status, allowed integration mode
    `full_chapter_input` or `blocked_docket_only`, and exact unmet chapter-package requirements
    when blocked.

Outputs:

- `04_model_note/research_dossiers/dossier_index.md`,
- `04_model_note/research_dossiers/<dossier_id>/research_plan.md`,
- `04_model_note/research_dossiers/<dossier_id>/source_packet.md`,
- `04_model_note/research_dossiers/<dossier_id>/hypothesis_tree.md`,
- `04_model_note/research_dossiers/<dossier_id>/derivation_report.md`,
- `04_model_note/research_dossiers/<dossier_id>/diagnostic_report.md`,
- `04_model_note/research_dossiers/<dossier_id>/chapter_dossier.tex`,
- `04_model_note/research_dossiers/<dossier_id>/critic_review.md`,
- `04_model_note/research_dossiers/<dossier_id>/author_response.md`,
- `04_model_note/research_dossiers/<dossier_id>/admission_decision.md`,
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`.

Success criteria:

- every planned monograph chapter maps to an admitted or precisely blocked research dossier,
- every blocked dossier is marked `blocked_docket_only` and lists exact missing chapter-package
  elements,
- every admitted dossier has witness packets, derivations/proof status, alternative-world status,
  implementation implications, objective class, critic review, and author response,
- no Phase 10 prose is allowed to substitute for a missing dossier,
- the dossier matrix makes clear whether Phase 10 can assemble a thesis-grade candidate or only a
  blocked thesis dossier.

Veto conditions:

- a dossier requires private/restricted evidence,
- a dossier requires unapproved local BGS repair,
- a claim would require unsupported definitive paper-correction judgment,
- a proof/test requires unsafe runtime, package installation, or external code execution,
- the critic vetoes and no allowed research/evidence/proof action remains.

## Phase 10 - Final Review And Decision

Motivation:

- The pilot should end with a clear research and product decision, not a pile of artifacts.
- The pilot must not end by accepting a merely improved report. The final report must pass
  `docs/plans/dynaremcp_bgs_thesis_standard_governance_2026-05-16.md`, or it must be explicitly
  labelled `draft_with_review_debt` or `blocked_thesis_dossier`.

Instructions:

1. Review all phase outputs.
2. Review Phase 10a research dossiers and
   `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`.
3. Stop final monograph assembly if any planned substantive chapter lacks an admitted or precisely
   blocked research dossier. Convert the missing item back to Phase 10a research/write/audit work.
4. For every blocked dossier, verify the integration mode is `blocked_docket_only`; it may only
   populate a constrained blocked section, blocked-work docket, or appendix, not a nominal
   substantive chapter body.
5. Execute the monograph-dossier readiness audit from
   `docs/plans/dynaremcp_bgs_thesis_grade_monograph_auto_writing_plan_2026-05-16.md`.
6. Produce or update the claim registry, proof-obligation ledger, source-to-chapter map, `.mod`
   candidate-to-chapter map, model-atlas status file, chapter outline, chapter acceptance matrix,
   and thesis-gate review.
7. Run chapter admission control before drafting or integration. Every substantive chapter needs a
   work package with model exposition, definitions, equation/status coverage, proof obligations,
   source/citation packets, alternative-world obligations, implementation implications, and critic
   admission review. The work package must be backed by a Phase 10a research dossier. Thin
   substantive chapters are vetoed unless classified as front matter, an index, or a blocked
   docket.
8. Convert missing thesis substance into queued Phase 10a derivation/evidence/data/implementation
   research-dossier work packages. Execute all safe compatible items before final prose integration;
   block only with evidence.
9. Produce the final detailed LaTeX research-salvage report by assembling admitted dossiers and
   precisely blocked dossier summaries:
   - `04_model_note/final_bgs_forensic_reconstruction_report.tex`;
   - `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX builds.
10. Produce a concise final process report with:
   - what was successfully reconstructed,
   - what was corrected,
   - what remains ambiguous,
   - whether the Dynare prototype is implementable,
   - whether TFP porting can start,
   - what the three MCPs did well,
   - what the three MCPs failed to support.
11. The LaTeX report must fully document:
   - the original model atlas and economic mechanism;
   - notation, timing, units, normalizations, and measurement conventions;
   - the equation-by-equation status table;
   - the claim registry and proof-obligation logic;
   - all assumptions and assumption nodes;
   - all hypotheses and candidate worlds;
   - all external evidence collected with citations;
   - all derivations attempted;
   - all tests and experiments, including blocked tests;
   - all branch scores and pruning decisions;
   - all unresolved evidence needs;
   - all MCP/tool-design lessons.
12. Decide the next action:
   - continue model implementation,
   - add missing MCP capabilities first,
   - request human economic choices,
   - stop because the paper/code evidence is insufficient.
13. Run the thesis-standard governance review before any final label:
   - model atlas gate,
   - equation completeness gate,
   - proof/citation gate,
   - alternative-world gate,
   - implementation gate,
   - human-intervention precision gate,
   - adversarial-review gate,
   - review-debt gate,
   - chapter-admission/thin-chapter gate,
   - ten-round author/critic loop gate,
   - build/usability gate.
14. Use an independent Claude Code or equivalent critic as a skeptical dissertation examiner when
   available. The critic has hard veto power. If no independent critic is available, label the
   output `unreviewed_draft`; it cannot pass thesis grade.
15. Run at least ten substantive author/critic revision-audit rounds before any
   `thesis_grade_candidate` claim. Empty rounds and cosmetic copyediting rounds do not count. If
   round 10 still has a veto or failed gate, continue into round 11 and beyond until gates pass or a
   true stop condition fires.
16. Run the Claude Code meta-review loop on the governing plan set and completion standard:
   - prepare the packet from the master program, Phase 9, Phase 10, thesis governance, monograph
     plan, and consistency audit;
   - call Claude Code as an independent skeptical program-design examiner;
   - require an explicit `accepted`, `revise`, or `blocked` decision;
   - have Codex audit Claude's review and patch valid or ambiguous concerns;
   - count a vetoed iteration only when Codex makes a concrete plan patch or cites existing plan
     evidence and asks for re-review;
   - rerun Claude review until accepted or until iteration 10;
   - if iteration 10 still has a veto, label the result
     `blocked_pending_claude_plan_acceptance`.
17. Write `final_unresolved_meta_review_matrix.md` if Claude does not accept by iteration 10.
18. Convert every failed gate into a concrete Phase 10a research dossier or proof/evidence/citation/
   derivation/data/tooling work package. Do not patch the prose to hide missing substance.

Outputs:

- `07_process_logs/final_pilot_report.md`,
- `04_model_note/final_bgs_forensic_reconstruction_report.tex`,
- `04_model_note/final_bgs_forensic_reconstruction_report.pdf` if LaTeX builds,
- `04_model_note/final_bgs_annotated_model_note.tex`,
- `04_model_note/monograph_work/claim_registry.json`,
- `04_model_note/monograph_work/proof_obligation_ledger.json`,
- `04_model_note/monograph_work/source_to_chapter_map.md`,
- `04_model_note/monograph_work/mod_candidate_to_chapter_map.md`,
- `04_model_note/monograph_work/model_atlas_status.md`,
- `04_model_note/monograph_work/chapter_outline.md`,
- `04_model_note/monograph_work/chapter_acceptance_matrix.md`,
- `04_model_note/monograph_work/research_dossier_acceptance_matrix.md`,
- `04_model_note/monograph_work/thesis_gate_review.md`,
- `04_model_note/monograph_work/review_rounds/round_01/` through at least `round_10/`,
- `04_model_note/monograph_work/chapter_work_packages/`,
- `04_model_note/monograph_work/claude_plan_meta_review/`,
- `04_model_note/monograph_work/objective_class_ledger.md`,
- `05_dynare_model/final_or_blocked_dynare_status.md`,
- `06_tfp_contract/final_tfp_port_decision.md`.

Success criteria:

- final decision is explicit,
- product-learning backlog is actionable,
- research claims remain conservative.
- thesis-standard governance gates pass, or the artifact is honestly labelled as a draft/blocked
  dossier with exact missing work,
- monograph work products exist before any final-report status claim,
- Phase 10a research dossiers exist for every substantive chapter, or the missing dossiers are
  precisely blocked,
- missing model atlas, proof, citation, data, Dynare, TFP, or tool-design content is treated as
  thesis debt and not hidden by polished prose,
- no chapter with material review debt is marked accepted,
- independent critic review is recorded before any thesis-grade claim,
- all critic vetoes are resolved by evidence/proof/revision or precise blocked-work dockets,
- at least ten substantive author/critic rounds are logged before any thesis-grade claim,
- no thin substantive chapter is counted as accepted,
- objective-class governance passes and no unapproved `local_bgs_repair`-only work is executed,
- Claude Code explicitly accepts the governing plan set and completion standard after Codex audit
  and patch loops, or the result is blocked as `blocked_pending_claude_plan_acceptance`.

## Cross-MCP Handoff Contract

Use these handoff objects between MCPs:

```text
paper_context_export.json
  Produced by ResearchAssistant.
  Consumed by MathDevMCP and DynareMCP.

equation_issue_ledger.json
  Produced jointly by MathDevMCP and researcher review.
  Consumed by DynareMCP for implementation.

assumption_manifest.json
  Produced by MathDevMCP.
  Consumed by DynareMCP data/model contract steps.

dynare_model_ir_v2.json
  Produced by DynareMCP.
  Consumed by MathDevMCP for doc-code consistency and by TFP scaffold planning.

tfp_port_contract.md
  Produced by DynareMCP with MathDevMCP references.
  Consumed by future Python/TFP implementation work.

tool_call_trace.jsonl
  Produced by the orchestration process.
  Consumed by all three MCP improvement plans.
```

## Issue Ledger Schema

Each issue record should include:

```json
{
  "issue_id": "bgs-issue-0001",
  "status": "requires_review",
  "severity": "blocking | high | medium | low",
  "layer": "paper | derivation | notation | timing | code | data | dynare | tfp",
  "paper_location": {"page": null, "section": null, "equation": null},
  "source_location": {"path": null, "line": null, "object": null},
  "quoted_claim": "",
  "parsed_expression": "",
  "problem": "",
  "proposed_correction": "",
  "evidence": [],
  "mathdev_status": "not_run | checked | inconclusive | mismatch",
  "dynaremcp_status": "not_run | parses | residual_issue | run_ok | blocked",
  "research_assistant_status": "quoted | parsed | needs_review",
  "human_decision": null,
  "next_action": ""
}
```

## Problem Card Schema

Every nontrivial anomaly should have a problem card. A problem card is different from a bug report:
it is a forensic object that drives hypothesis formation, mathematical derivation, and test design.

```json
{
  "problem_id": "bgs-problem-0001",
  "salvage_question": "Does this affect whether the useful economic mechanism can be reconstructed?",
  "status": "problem_recorded | hypotheses_formulated | derivation_attempted | tests_designed | tests_run | surviving_world | dominant_world | blocked_by_missing_evidence | paper_error_candidate | code_bug_candidate | tool_gap",
  "anomaly": "",
  "layer": "paper | parser | notation | derivation | timing | normalization | data | code | dynare | tfp | orchestration",
  "witnesses": [
    {"kind": "paper | parser | yaml | code | literature | algebra | runtime | data", "location": "", "claim": "", "reliability": ""}
  ],
  "hypotheses": [
    {"id": "H0", "world": "literal_paper", "claim": "", "test_plan": "", "result": "not_run | supported | rejected | blocked"}
  ],
  "primitive_derivation": {
    "attempted": false,
    "artifact": "",
    "assumptions": [],
    "result": ""
  },
  "tests": [
    {"id": "T1", "type": "algebra | dimension | timing | steady_state | closure | literature | dynare | data_contract | tfp_shape", "allowed_in_phase": true, "result": "not_run | pass | fail | blocked", "interpretation": ""}
  ],
  "surviving_worlds": [],
  "rejected_worlds": [],
  "tool_design_lessons": [],
  "next_forensic_action": "",
  "stop_reason": null
}
```

Required discipline:

- a problem card should usually be updated before asking the human for help;
- "blocked" must name the missing evidence or missing tool capability;
- a paper/code error candidate requires rejected reasonable author-correct/code-correct worlds;
- prototype work is allowed only if the problem cards show a closed surviving world or a deliberately
  closed reduced world.

## Branch Card Schema

When the workflow enters bounded model-tree-search mode, each candidate branch should be represented
by a branch card. A branch card records a candidate forensic guess clearly enough that a separate
agent can test it without turning it into a truth claim.

```json
{
  "branch_id": "bgs-branch-iter01-a",
  "iteration": 1,
  "status": "candidate_world | candidate_closed_world | diagnostic_branch | branch_survived | branch_failed | branch_pruned | dominant_surviving_world | loop_back_to_phase4",
  "salvage_hypothesis": "",
  "problem_choices": [
    {"problem_id": "bgs-problem-0001", "chosen_world": "shadow_rate_plus_obc", "rationale": ""}
  ],
  "included_equations": [],
  "excluded_equations": [],
  "assumptions": [],
  "closures": [],
  "witness_support": [],
  "primitive_derivations_required": [],
  "diagnostic_artifacts": [
    {"kind": "diagnostic_candidate_mod", "path": "", "status": "not_generated | generated | parsed | failed"}
  ],
  "tests": [
    {"id": "B1-T1", "type": "symbol_count | timing | residual | steady_state | determinacy | simulation | data_contract", "result": "not_run | pass | fail | blocked", "evidence": ""}
  ],
  "score": {
    "algebraic_consistency": null,
    "witness_consistency": null,
    "closure_without_invention": null,
    "diagnostic_success": null,
    "minimal_assumptions": null,
    "economic_plausibility": null,
    "tfp_portability": null
  },
  "prune_reason": null,
  "loop_back_actions": [],
  "tool_design_lessons": []
}
```

Required discipline:

- a branch is a candidate world, not a corrected model;
- closures are allowed for diagnostics only when they are explicit and labelled as branch
  assumptions;
- multiple branches can be tested in parallel by agents only when the user explicitly asks for
  parallel agents;
- failed diagnostics update the problem cards and branch ledger rather than being silently patched;
- a dominant branch must survive scoring and audit before any final prototype or TFP contract claim.

## Immediate Execution Recommendation

Start with Phases 0 and 1 only.

Reason:

- the pilot should first test whether ResearchAssistant can create a useful evidence bundle from
  the PDF and whether the paper extraction quality is adequate,
- poor extraction quality changes the rest of the plan,
- cloning/running source code should wait until the paper evidence bundle and user permissions are
  recorded.

First stop/go decision:

- continue to Phase 2 if paper metadata, section outline, and equation candidates are usable;
- otherwise switch to a manual transcription subplan for the core equations before code triage.
