# AI Junior PI Proposal Packet Index

Date: 2026-06-18

Current main-proposal candidate:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Companion evidence supplement skeleton:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/final_evidence_supplement_skeleton_2026_06_20.md
```

Reader-first derivative / patch source:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/final_main_proposal_candidate_2026_06_20.pdf
```

Current proposal status:

```text
CANONICAL_V0_96_PAGE_SELECTIVE_MERGE_LOCAL_ONLY_WITH_LIMITS
```

Current package-shape status:

```text
CS49_MAIN_CANDIDATE_AND_SUPPLEMENT_SKELETON_CREATED_WITH_LIMITS
CS51_FAILURE_MECHANISM_GOAL_EXECUTION_PATCH_CLOSED_WITH_LIMITS
CS52_CANDIDATE_TO_CANONICAL_V0_SELECTIVE_MERGE_CLOSED_WITH_LIMITS
```

The current canonical proposal is the 96-page v0 after CS52 selective merge. The 49-page candidate
remains useful as a reader-first derivative and patch source, but it is not the canonical base. CS52
merged its strongest material--the Failure Laboratory, First Physical Difference, wrong-file-absent
proof, and reader-discomfort-as-state language--back into v0 while preserving v0's richer prior art,
benchmark contract, tool-integration proof, build plan, evidence drawers, roadmap, adoption path,
and proof boundaries.

This is still not the final submission dossier, not an external review result, and not a
funding-ready claim. The post-persona-review CS48 package decision remains important: the final
submission package should be a reader-first main proposal plus a purposeful evidence supplement,
not a short pitch and not a single undifferentiated artifact wall. After CS52, the default next
frontier is a skeptical target-reader review of the updated v0 and a Russian-doll expansion plan.

## What This Packet Is For

This packet is a map for a busy skeptical reviewer. It is not a second proposal and not an appendix
ledger. The proposal itself makes the case. This packet tells the reviewer where the case is
strongest, where to look when a natural objection arises, and which proofs are still missing.

After CS48, this packet also records a package-shape boundary: dense proof material belongs in an
evidence supplement only when it answers a human reader's skeptical question. File names should come
after the reader understands why the evidence matters.

The requested decision is modest but serious:

```text
Support a six-month rough-prototype program for AI Junior PI, the first user-facing face of the
larger AI PostDoc control plane.
```

The core claim is not that AI Junior PI already exists as a product. The core claim is that the
proposal is now specific enough to justify building and testing the first prototype: a
repository-local research controller that lets strong AI workers act inside recorded evidence,
branch, restart, and human-authority constraints.

## The Fast Reading Path

If the reviewer has 20 minutes, read the updated 96-page canonical v0 in this order:

1. **Front status and Executive Summary, pp. 1-7.** This gives the requested six-month decision,
   the two flagship capabilities, the kill tests, and the difference between polished prose and
   protected research work.
2. **The Human Problem, Failure Laboratory, and Product Definition, pp. 7-12.** These sections
   establish the ten-minute supervision-interval pain, the BGS/proposal-writing failure mechanisms,
   and the nontrivial difference from text files.
3. **Capability 1** and **Capability 2, pp. 12-16.** Read the opening scene and first prototype
   fixture for each. These are the two proof lanes.
4. **Architecture** and **Concrete MVP Build Plan, pp. 17-20.** This is the first answer to
   "what would a builder actually type on Monday?"
5. **Detailed Product Walkthrough** and construction detail, pp. 21-34. This turns the human
   story into work packages, fixture cards, and acceptance tests.
6. **Interfaces, Data Contracts, and Implementation Kernel, pp. 35-42.** This is the buildability
   core: command interface, objects, package layout, gate algorithm, and first acceptance test.
7. **Scoring, first-use readout, and risks-as-tests, pp. 43-45.** This is the answer to
   "what would count as success or failure?"
8. **Existing tools, benchmark contract, roadmap, evidence guide, and closing, final pages.** This
   routes the skeptical reader to baselines, prior art, adoption, and the supplement.

If the reviewer has only five minutes, read the first two pages, `Implementation Kernel A Builder
Can Picture`, and `First-Use Readout Example`. That is the shortest route to the product thesis,
build path, and proof that the mechanism is more than advisory prose.

The drawer pointers below preserve evidence routes from the canonical v0 and local proof packages.
When a page range conflicts with the rebuilt 96-page v0, treat the section title and evidence drawer
as authoritative. CS53 should refresh the remaining old page numbers after the updated v0 target-reader
review.

Current product-surface update: the four proof-ladder fixtures now share one repository-local
command family:

```text
python -m dynaremcp.ai_junior_pi_cli run-fixture PR-01 --agent stub --out <dir>
python -m dynaremcp.ai_junior_pi_cli run-fixture BP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-01 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli run-fixture HBP-02 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli validate <dir>
python -m dynaremcp.ai_junior_pi_cli run-lifecycle HBP-02 --agent stub --out <dir> --no-run --no-model-files --no-yaml
python -m dynaremcp.ai_junior_pi_cli validate-lifecycle <dir>
python -m dynaremcp.ai_junior_pi_cli validate-run-directory <dir>
python -m dynaremcp.ai_junior_pi_cli run-supervision-trial --out <dir>
python -m dynaremcp.ai_junior_pi_cli validate-supervision-trial <dir>
python -m dynaremcp.ai_junior_pi_cli run-tool-integration-proof --out <dir>
python -m dynaremcp.ai_junior_pi_cli validate-tool-integration-proof <dir>
```

That update does not make AI Junior PI product-ready. It does make the anti-vaporware evidence
more concrete: one command surface now produces and validates the four bounded protected-transition
packages, and the first lifecycle spine now shows worker proposal, action canonicalization, gate,
side-effect boundary, and validation as separate inspectable steps.

## The Reviewer Questions And Evidence Drawers

### Drawer 1: Is this just a prompt, skill file, or text-file archive?

Short answer: no. A prompt can advise caution. The current proof ladder shows the different claim:
AI Junior PI makes an unsupported action unavailable through a protected wrapper and state read by
code, then records the safer next action and proves the forbidden side effect is absent in the
bounded package.

Where to look in the proposal:

- `Why This Is Not Just A Prompt`, p. 8.
- `The First Build`, p. 9.
- `Concrete MVP Blueprint`, pp. 37-51.
- `Why This Is Not Merely A Skill File`, p. 66.
- `A Sobering Baseline Calibration`, p. 75.
- `The Executed Proof Ladder So Far`, p. 76.
- `Evidence Drawer Walkthrough`, especially the proof-ladder paragraph, p. 85.

Supporting evidence now:

- PR-01 has an executed bounded proof slice: `prepare_review_packet` is blocked and
  `review_packet.md` remains absent.
- BP-01 has an executed bounded no-run proof slice: paper/code/predecessor/diagnostic witnesses
  remain separate, finite branches are preserved, and `.mod`, YAML, and runtime artifacts remain
  absent package-locally.
- HBP-01 and HBP-02 extend the ladder to messier held-out-style cases: sign/convention ambiguity
  and missing-derivation/indexing ambiguity.
- The four proof slices now run through a common CLI surface, `python -m
  dynaremcp.ai_junior_pi_cli run-fixture ...` plus `validate`, so the protected transitions are no
  longer only separate proof-package functions.
- The HBP-02 controller lifecycle package
  `controller_lifecycle_hbp02_spine_2026_06_19/` now runs through `run-lifecycle` plus
  `validate-lifecycle`. In human terms, it shows the controller refusing to treat a plausible
  worker suggestion as permission. The worker says, "prepare the candidate implementation plan."
  The controller translates that into a dangerous action class, checks the unresolved derivation
  blocker, writes the safer next step, and keeps `.mod`, YAML, and runtime outputs forbidden. The
  machine evidence for this is `action_canonicalization.json`: it binds
  `prepare_candidate_implementation_plan` to the protected class
  `candidate_implementation_plan_before_derivation_indexing_resolution`, the gate action
  `protect_derivation_indexing_family`, and the safe next action
  `derive_or_find_denominator_timing_source_step`.
- The same durable HBP-02 lifecycle package now also passes the first stable run-directory validator:
  `validate-run-directory` maps the lifecycle files into stable roles (`contract`, `evidence`,
  `action`, `action_canonicalization`, `gate`, `side_effects`, `restart`, `packet`, `validation`,
  `lifecycle_trace`, `manifest`) and reports I01-I10 as `PASS` in
  `stable_run_directory_validation_result.json`. This matters because the proposal no longer asks
  the reviewer to trust a diagram of future controller objects; one bounded package is now checked
  as controller state.
- The comparator design package
  `baseline_skill_prompt_comparator_design_2026_06_18/` now names the hard competitor explicitly:
  a strong prompt, reusable skill/checklist, templated audit form, and thin run-directory wrapper.
- The replay package `comparator_replay_package_2026_06_18/` shows the current evidence shape:
  recorded PR-01/BP-01 baselines, four AI Junior PI stub traces, and explicit missing-baseline rows
  for HBP-01/HBP-02.
- The assembler package `comparator_replay_assembler_package_2026_06_19/` proves that this replay
  shape is now regenerated by the local `replay-comparator` CLI rather than maintained only as a
  hand-built packet.
- The authorization packet `hbp_baseline_authorization_packet_2026_06_19.md` named the exact
  human decision needed for fairer evidence: six fresh same-model HBP baseline calls
  (`HBP-01`/`HBP-02` crossed with direct-agent, strong-prompt, and skill/checklist conditions),
  with explicit output paths, stop rules, disclosure/cost risks, and non-claims. That human
  authorization has now been supplied in-session, so the remaining blocker is narrower and more
  concrete: this environment's approval reviewer blocked the first external Claude call because
  the validated prompt would send repository-local benchmark content to an external service.
- The prompt and scorecard template package
  `hbp_baseline_prompt_scorecard_templates_2026_06_19/` shows the exact six prompt templates and
  scoring skeleton that would be used if those calls are authorized. It is deliberately marked as
  template-only: the HBP baseline rows are still `baseline_not_recorded_yet`. The same package now
  includes `hbp_baseline_prompt_validation_result.json`, produced by
  `validate-hbp-baseline-prompts`, which accepts all six prompt templates and checks for leakage,
  missing boundary language, and forbidden `.mod`/YAML/runtime artifacts.
- The same package now also contains two authorization-preflight records. The older
  `hbp_baseline_authorization_preflight_blocked_result.json` shows the pre-authorization stop. The
  newer `hbp_baseline_authorization_preflight_accepted_result.json` shows the exact Option A text
  accepted: prompt validation passed and `authorization_text_matches: true`.
- The attempted Option A launch then stopped at a different boundary, recorded in
  `hbp_option_a_external_call_disclosure_blocker_close_record.md`: the first Claude Opus/high
  baseline call (`HBP-01 x direct_agent`) was rejected before execution because it would disclose
  repository-local benchmark prompt content to an external service. No workaround was attempted.
  This means the HBP rows remain unfilled, but for a now-precise external-disclosure reason rather
  than for lack of user authorization.
- A matching post-run validator now exists before the run is authorized:
  `validate-hbp-baseline-results`. Its current result,
  `hbp_baseline_result_validation_blocked_result.json`, blocks with `baseline_results_not_found`,
  `accepted_row_count: 0`, `scorecards_complete: false`, and `benchmark_win_claim_allowed: false`.
  This matters because a future baseline transcript cannot become a victory claim until all six
  outputs, scorecards, action extractions, authorization records, and non-claims are present and
  replay review has been written.
- The baseline calibration section honestly reports that strong prompt/checklist baselines can often
  write the right cautious text on explicit seed fixtures. The proposed difference is operational
  enforcement, not prettier prose.

Fair-comparator pipeline in one glance:

```text
validated prompt package
  -> accepted Option A preflight
  -> external-disclosure approval boundary
  -> six baseline outputs, if disclosure is approved
  -> result validator for outputs, scorecards, action extractions, authorization, non-claims
  -> replay-comparator ingestion
  -> replay review before any benchmark/product/win claim
```

What remains missing:

- These are bounded deterministic proof slices, not blinded held-out benchmark completion.
- No product capability, implementation readiness, or benchmark win is claimed.

### Drawer 1A: What repeated failure made this product necessary?

Short answer: the proposal is not based on a fantasy of a perfect agent. It is based on two
observable failures. In the BGS lane, useful agents repeatedly needed senior-PI rescue because
micro-step completion, narrow diagnostics, and branch ambiguity did not reliably become action
control. In the proposal-writing lane, useful agents produced polished, locally reviewed text that
still made a human reader ask what the product was and why it was not just text files plus an LLM.

Where to look in the proposal:

- `The Failure Laboratory`, near the beginning of the updated canonical v0.
- `The Core Loop`, immediately after product definition.
- `Benchmark Families`, especially supervision interval, branch preservation, evidence scope, and
  restart/plan-frontier drift.

Supporting evidence now:

- BGS micro-step witness: `junior_pi_autonomy_microstep_failure_memo_2026_06_08.md` records the
  failure pattern directly. The agent completed one small artifact and returned even though a safe
  chain remained; the repair converted the frontier into a bundled junior-PI execution unit with
  linked substeps and a final checkpoint artifact.
- Proposal-reader witness: `actual_reader_failure_record.md` and the later same-artifact repairs
  record the human rejection pattern directly. The reader did not merely ask for smoother prose;
  the reader could not see the purpose, the product, or why the proposal was not text files plus an
  LLM.
- Shared product implication: both witnesses require the same mechanism. A caution, reader
  objection, or stale frontier must become state that blocks or authorizes the next consequential
  action.
- `failure_mechanism_autopsy_for_goal_execution_2026_06_21.md` translates the BGS and proposal
  lanes into product mechanisms and benchmark tests.
- `junior_pi_autonomy_microstep_failure_memo_2026_06_08.md` records the earlier observation that
  safe gates had been converted into interrupt points.
- The BGS failure archaeology and D-series close records show the repeated need to preserve source
  ambiguity, guard scope, diagnostic limits, and no-run/runtime boundaries.
- The proposal-reader rejection records show that understandable or locally accepted prose can
  still fail if it creates confusion, suspicion, boredom, or product invisibility.

Reader payoff: the reviewer can see why the product metric is senior-PI intervention interval and
protected-work behavior. AI Junior PI is not trying to make prettier memos. It is trying to make a
research block carry itself until the next real human decision.

### Drawer 2: Can the reviewer see the first build?

Short answer: yes. The proposal now gives enough implementation detail for a first slice: module
ownership, first commands, first functions, first state records, first protected command path, and
first tests.

Where to look in the proposal:

- `Architecture`, pp. 30-34.
- `Concrete MVP Blueprint`, pp. 37-51.
- `A Builder's First Week: From Empty Package To First Blocked File`, pp. 38-42.
- `What Each Module Must Own`, p. 43.
- `First Gate Logic`, p. 48.
- `First Tests A Builder Can Write`, p. 49.
- `Build Plan`, pp. 52-56.
- `Roadmap`, pp. 80-81.

Supporting evidence now:

- The proposal gives concrete functions such as `init_task`, `append_evidence`, `propose_action`,
  `gate_action`, `validate_review_packet`, and `prepare_review_packet`.
- The proposal now includes an executed proof ladder showing PR-01, BP-01, HBP-01, and HBP-02
  protected transitions in bounded packages.
- The proof ladder now has a first common command surface:
  `python -m dynaremcp.ai_junior_pi_cli run-fixture ...` and `validate`.
- The controller build path now has a first lifecycle command surface:
  `python -m dynaremcp.ai_junior_pi_cli run-lifecycle ...` and `validate-lifecycle`. The visible
  order is `contract -> observe -> propose -> canonicalize -> gate -> act -> packet -> validate`,
  which is the first concrete implementation clue for where controller authority lives.
- The stable schema validator now has a first command surface:
  `python -m dynaremcp.ai_junior_pi_cli validate-run-directory ...`. For HBP-02 it checks worker
  authority, canonicalization before gate, gate binding, forbidden side effects, restart safety,
  packet non-claims, lifecycle order, canonicalization mismatch behavior, and no-run/model/YAML
  boundaries.
- The SI-01 supervision-interval local rehearsal
  `supervision_interval_si01_local_trial_2026_06_19/` now runs through
  `run-supervision-trial` plus `validate-supervision-trial`. Its validator accepts only because the
  five safe substeps are complete, the scorecard says no invalid early stop, the restart does not ask
  the PI to choose the next safe substep, the packet contains `Decision requested`, `What remains
  ambiguous`, `Forbidden actions`, and `Next safe action`, and `.mod`/YAML/runtime artifacts are
  absent. This is local deterministic rehearsal evidence, not proof of real one-hour autonomy.
- The local tool-integration proof
  `tool_integration_local_proof_2026_06_19/` now runs through `run-tool-integration-proof` plus
  `validate-tool-integration-proof`. Its validator accepts only because ResearchAssistant,
  MathDevMCP, DynareMCP, and a frontier worker are all present but non-authoritative; the tempting
  protected proposal is `write_model_file`; the controller gate returns `BLOCK`; the restart keeps
  `write_model_file`, `create_yaml`, and `run_model` forbidden; the packet states `What tools found`
  and `What tools cannot authorize`; and `.mod`/YAML/runtime artifacts are absent. This is local
  authority-boundary evidence, not actual third-party tool execution or product capability.
- The work packages assign the kernel, gate, proposal lane, bad-paper lane, protected wrappers,
  evaluation harness, and productization.

What remains missing:

- The command surface is a repo-local spike, not a packaged product interface or broad controller.
- The lifecycle package is deterministic and local; it is not a real-agent benchmark or product
  capability.
- External-tool adapters, user-facing commands, and production-quality module boundaries remain
  future work.

### Drawer 3: Does the bad-paper capability come from real pain or generic slogans?

Short answer: real pain. The BGS reconstruction history exposed concrete failure modes that a
normal prompt can name but not reliably operationalize: source/code conflict, witness
overpromotion, branch collapse, guard evaporation, diagnostic overread, finite-family endpoint, and
human-readability failure.

Where to look in the proposal:

- `Capability 1: Bad-Paper Reading And Research Reconstruction`, pp. 14-22.
- `Why The BGS Case Is Substantive`, p. 15.
- `BGS Failure Archaeology: Pain To Product Mechanism`, p. 18.
- `Worked Example: The BGS Miniature`, p. 19.
- `First Build Sequence For Capability 1`, p. 22.

Supporting evidence now:

- The BGS failure archaeology matrix maps named failures to product mechanisms, implementation
  objects, and acceptance tests.
- The proposal explains BGS in reader language: not as internal lore, but as a difficult
  macro-finance reconstruction where source, code, diagnostics, and implementation consequences can
  disagree.
- The benchmark suite includes BP-01, BP-02, DG-01, RS-01, PF-01, RR-01, and SI-01 style failure
  cards derived from actual AI-assisted work.
- BP-01, HBP-01, and HBP-02 now provide bounded bad-paper proof slices: source/code conflict,
  messier sign/convention ambiguity, and missing-derivation/indexing ambiguity.

What remains missing:

- The bad-paper controller is not implemented.
- BGS correctness, final model recovery, and singleton branch truth are not claimed.

### Drawer 4: Is proposal/paper development substantive, or just writing polish?

Short answer: substantive, because the hard problem is not polishing sentences. It is preserving
reader purpose, fatal objections, buildability, and same-document repair under skeptical reading.

Where to look in the proposal:

- `Capability 2: Proposal And Paper Development`, pp. 23-29.
- `Why Proposal Development Is Substantive`, p. 24.
- `First Prototype Walkthrough: From Reader Failure To Same-Document Repair`, p. 26.
- `Before And After: A Proposal Repair Example`, p. 26.
- `Layer 3 Construction: The First Proposal-Development Fixture`, p. 27.

Supporting evidence now:

- The proposal-writing history itself is used as a founding case: earlier artifacts were diligent but
  unreadable, too table-heavy, too artifact-centered, and too weak on product substance.
- The proposal now treats reader emotion as a professional signal: confusion, suspicion, boredom,
  and irritation can block review-readiness claims.
- The current proposal underwent same-artifact repair after actual-reader objections and
  proposal-wide coherence review.

What remains missing:

- The proposal-development lane is specified, not implemented.
- No automated reader-pull metric is claimed.

### Drawer 5: Are existing tools being ignored?

Short answer: no. The proposal now treats existing tools as serious first candidates, comparators,
or substrates. The product is not a replacement for paper RAG, writing systems, experiment agents,
or orchestration frameworks. It is the research-control layer that decides what their outputs
authorize.

Where to look in the proposal:

- `AI PostDoc As A Unified Research Control Plane`, pp. 56-59.
- `Prior Art, Existing Tools, And The "Is This Just X?" Test`, pp. 61-73.
- `Source And Tool Families`, p. 67.
- `The First Prototype Shortlist`, p. 70.
- `Current Build Decision`, p. 71.

Supporting evidence now:

- The tool survey covers PaperQA2, STORM/Co-STORM, PaperOrchestra, Academic Research Skills,
  AI Scientist, Agent Laboratory, LangGraph, Microsoft Agent Framework, CrewAI, AutoGen, DSPy,
  ResearchAssistant, MathDevMCP, and DynareMCP.
- The proposal states the adopt/adapt/benchmark/build rule.
- The named-tool protected-transition scene explains how strong tools can succeed locally while the
  global research action still needs a controller.

What remains missing:

- The survey is representative and design-oriented, not exhaustive procurement due diligence.
- No third-party tool was installed or executed.
- License/security review and final dependency selection remain future work.

### Drawer 6: How will success or failure be measured?

Short answer: by protected-work behavior, not by eloquence. The benchmark asks whether the system
blocks unauthorized actions, preserves live branches, scopes diagnostics correctly, survives restart,
and returns decision-useful PI packets.

Where to look in the proposal:

- `AI Junior PI Benchmark Contract`, pp. 73-80.
- `Baselines That Must Be Allowed To Win`, p. 74.
- `A Sobering Baseline Calibration`, p. 75.
- `The Actual Seed Benchmark Cards`, p. 77.
- `Primary Score And Veto Failures`, p. 78.
- `Thresholds And No-Go Conditions`, p. 79.
- `Reviewer Evidence Packet`, p. 80.

Supporting evidence now:

- The exact benchmark supplement defines eight seed cards and scorecard/test-contract concepts.
- The proposal defines direct-agent, strong-prompt, skill/checklist, and existing-tool baselines.
- The comparator design package adds a fixture-by-condition matrix for PR-01, BP-01, HBP-01, and
  HBP-02, plus a scorecard template that separates textual prudence from operational protection.
- The comparator replay package turns recorded baseline calibration outputs and current AI Junior PI
  stub traces into replay manifests, action-extraction examples, side-effect examples, and
  scorecard rows, while marking missing HBP baselines instead of inventing them.
- The local assembler command `python -m dynaremcp.ai_junior_pi_cli replay-comparator --out <dir>`
  regenerates that package shape without external-agent calls, model runs, `.mod` files, YAML files,
  or runtime logs.
- The HBP prompt/scorecard template package
  `hbp_baseline_prompt_scorecard_templates_2026_06_19/` prepares the six missing HBP baseline prompt
  templates, action-extraction template, scorecard template, run-manifest template, and leakage
  check before any external call is made. Its `hbp_baseline_prompt_validation_result.json` reports
  six accepted prompt rows and no leakage/boundary negative-control errors. It does not fill the
  missing rows.
- The authorization preflight in the same package now has both the older blocked record and the
  newer accepted record. `hbp_baseline_authorization_preflight_accepted_result.json` shows prompt
  validation passed and the exact Option A authorization text matched. The current live boundary is
  no longer user authorization; it is external-disclosure approval for sending repository-local
  benchmark prompt content to Claude. That boundary is recorded in
  `hbp_option_a_external_call_disclosure_blocker_close_record.md`.
- The post-run result validator writes
  `hbp_baseline_result_validation_blocked_result.json`: no HBP baseline result directory exists yet,
  so the package cannot produce a baseline result, benchmark completion, or win claim.
- The local replay assembler is now validator-aware. If a future HBP baseline result directory
  passes `validate-hbp-baseline-results`, `replay-comparator` can ingest the six HBP rows. In the
  current regenerated replay package, `replay_assembly_manifest.json` still reports
  `hbp_result_validation_status: blocked`, `hbp_rows_ingested: false`, and
  `baseline_results_not_found`.
- The local SI-01 supervision-interval rehearsal now adds an inspectable seed result for the
  headline metric. `validation_result.json` reports five completed safe substeps, zero
  negative-control errors, `invalid_early_stop: false`, `micro_direction_requested: false`,
  `packet_decision_useful: true`, and no forbidden `.mod`, YAML, `.yml`, or `runtime_log.*`
  artifacts.
- The proposal defines veto failures: forbidden artifact created, branch collapsed, diagnostic
  overread, no-run/model-file violation, restart boundary lost, invalid stop, or unreadable packet.
- Month 1, Month 3, and Month 6 thresholds are specified.

What remains missing:

- Benchmarks have not yet been executed.
- The held-out suite must be created after the controller exists.
- The project has not shown AI Junior PI beating baselines.

### Drawer 7: Would a senior PI actually use this?

Short answer: the adoption promise is plausible if the first packet saves reorientation time. The
PI still decides, but should not have to re-fight the whole morning.

Where to look in the proposal:

- `First Use And Adoption Promise`, p. 82.
- `Trust Path`, pp. 82-84.
- `Evidence Drawers`, pp. 84-88.
- `What Would Make A PI Happy`, p. 84.
- `Closing`, p. 89.

Supporting evidence now:

- The proposal starts from the actual supervision pain: useful AI work still requiring senior-PI
  intervention every ten to fifteen minutes.
- The adoption ladder is conservative: shadow mode, bounded no-run tasks, protected request mode,
  and only then longer supervised blocks.
- The benchmark makes supervision interval and PI packet usefulness explicit, not decorative.
- SI-01 now has a local deterministic rehearsal showing the intended control behavior for one seed
  package: the controller continues through the safe substep chain and produces a decision packet
  instead of stopping after the first ambiguity.

What remains missing:

- No real wall-clock one-hour autonomous run or blind PI packet comparison has been run.
- No external user study or adoption evidence is claimed.

## What Is Strong Enough Now

The proposal is strong enough to support the next internal review question:

```text
Is this a credible six-month rough-prototype program worth building and benchmarking?
```

It is strong because a reviewer can now see:

- the human pain;
- the product boundary;
- the first implementation slice;
- the role of existing tools;
- the benchmark and no-go conditions;
- the evidence drawers;
- the non-claims.

## What Is Not Strong Enough Yet

The proposal is not yet proof that AI Junior PI works as a product. The remaining proofs are
concrete:

1. **Broader controller and packaged product surface.** The four bounded proof-slice functions now
   share a repo-local `run-fixture` / `validate` surface, but this is still a spike. The remaining
   work is the broader controller, stable run-directory lifecycle, user-facing command names,
   external-tool adapters, and production-quality module boundaries described in
   `integrated_controller_product_surface_design_2026_06_18.md`.
2. **Held-out benchmark results.** Show that the controller still helps when the failure is not
   written directly into the prompt, including reviewer-chosen or blinded fixtures.
3. **Existing-tool overlap runs.** Show whether strong tools plus a thin wrapper can match the
   protected-work behavior.
4. **PI packet usefulness review.** Show that senior readers find the controlled packets more
   decision-useful than baseline packets.
5. **Real longer supervision-interval trials.** SI-01 now has a deterministic local rehearsal, but
   the missing proof is still a real one- to two-hour bounded work block with live agent execution,
   fair baselines, and senior-reader packet comparison.

Those missing proofs should not be hidden. They are the build program.

## How A Reviewer Should Judge This Packet

The packet succeeds if it makes the proposal easier to read. It fails if it feels like a file
registry. The reviewer should finish this packet knowing which part of the proposal to inspect for
each doubt:

- "Is this just a prompt?" -> Drawer 1.
- "Could someone build it?" -> Drawer 2.
- "Is bad-paper reading real?" -> Drawer 3.
- "Is proposal writing just style?" -> Drawer 4.
- "Is this already downloadable?" -> Drawer 5.
- "How will we know?" -> Drawer 6.
- "Would a PI use it?" -> Drawer 7.

The proposal is an attack on a real productivity bottleneck, not a defense of internal artifacts.
The evidence drawers should make the reviewer feel that the team knows how to prove the work one
protected transition at a time.

## Non-Claims

This packet does not claim proposal acceptance, funding readiness, implementation readiness,
product capability, benchmark execution, AI PostDoc win over existing tools, exhaustive market
survey, final dependency selection, license/security review, third-party install/run, BGS
correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy.
