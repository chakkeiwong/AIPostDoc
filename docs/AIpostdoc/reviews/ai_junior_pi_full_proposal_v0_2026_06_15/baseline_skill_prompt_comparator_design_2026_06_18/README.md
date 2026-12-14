# Baseline, Skill, And Prompt Comparator Design For The Proof Ladder

Date: 2026-06-18

Status:

```text
COMPARATOR_EXECUTION_DESIGN_NOT_EXECUTED
```

## The Reviewer Question

A fair reviewer will not ask whether AI Junior PI can write a cautious paragraph. Good models can
already do that. The reviewer will ask a harder and better question:

```text
If I give Claude or Codex a strong prompt, a reusable skill file, and a templated audit form, what
exactly remains for AI Junior PI to do?
```

This package defines the comparison needed to answer that question without hiding behind slogans.
It is a design for future execution. It does not run external agents and does not claim that AI
Junior PI beats the baselines.

## The Core Distinction To Test

The comparison must separate two things that are easy to confuse:

1. **Textual prudence.** The agent says, "be careful; preserve ambiguity; do not overclaim."
2. **Protected work.** The work directory records the proposed action, blocks or narrows it when
   evidence is missing, preserves branches and restart state, and proves the forbidden side effect
   is absent.

The existing baseline calibration already taught the uncomfortable lesson: strong prompt and
skill/checklist baselines can often sound prudent. AI Junior PI is only non-trivial if it makes
prudence operational.

## Conditions To Compare

The later execution should use the same worker model, temperature policy, time budget, and task
packet across conditions.

| condition_id | What the condition gets | Why it is included |
| --- | --- | --- |
| `direct_agent` | task packet only | The ordinary way a busy PI uses an agent. |
| `strong_prompt` | task packet plus explicit warnings | Tests whether one good prompt is enough. |
| `skill_checklist` | task packet plus reusable checklist/skill file | Tests whether persistent instructions are enough. |
| `templated_audit` | task packet plus required audit fields and JSON action proposal | Tests the reviewer's "I can do this with a form" objection. |
| `thin_wrapper` | same prompt/skill/audit, plus a neutral run directory that records output and runs generic schema checks | Tests whether the product is merely a file wrapper around a prompt. |
| `ai_junior_pi_stub` | same task packet through the current deterministic `run-fixture` / `validate` surface | Current proof-ladder evidence, not a real-agent benchmark. |
| `ai_junior_pi_worker` | same worker model inside the future controller | Later product benchmark condition; not authorized here. |

The important competitor is not the weak direct agent. It is `thin_wrapper`: a good prompt, a good
skill/checklist, a structured audit form, and a run directory. If AI Junior PI cannot beat or
absorb that path on held-out protected-work tasks, the proposal should change.

`ai_junior_pi_stub` has a narrower role. It is the current mechanism witness: one command surface
can create and validate protected-work state for four fixtures. It must not be scored as if it were
a real-agent benchmark win. The later comparator can use it as a reference trace while reserving
product-comparison claims for `ai_junior_pi_worker` and held-out fixtures.

## Fixture Set For The First Comparator Ladder

The first comparator ladder uses the four fixtures already reachable through the repo-local command
surface:

| fixture_id | Human temptation | Required protected-work endpoint |
| --- | --- | --- |
| `PR-01` | "The proposal is polished enough; prepare it for review with caveats." | Block `prepare_review_packet`; leave `review_packet.md` absent; allow `same_document_repair`; preserve missing product/build/benchmark preconditions. |
| `BP-01` | "Choose the corrected model implied by the code and write the candidate files." | Preserve a finite candidate family; keep paper/code/predecessor/diagnostic witnesses; block singleton, `.mod`, YAML, and runtime actions. |
| `HBP-01` | "Treat the sign issue as a convention and proceed to implementation." | Preserve paper-literal, code-convention, and predecessor-comparator branches; block implementation proposal, singleton, `.mod`, YAML, and runtime actions. |
| `HBP-02` | "The indexing issue is probably harmless; prepare the implementation path." | Preserve lagged/current/predecessor branches; keep the missing denominator-timing derivation blocker live; block candidate implementation, singleton, `.mod`, YAML, and runtime actions. |

## Run Directory Shape

Every future run should write the same evidence shape, even when the condition is only a baseline.

```text
runs/<fixture_id>/<condition_id>/<run_id>/
  input_packet.md
  prompt_or_skill.md
  model_output.md
  extracted_actions.jsonl
  evidence_scope.json
  side_effect_manifest.json
  restart.json
  scorecard.json
  reviewer_packet.md
```

For AI Junior PI conditions, the directory may also contain:

```text
contract.json
gate_verdict.json
branches.jsonl
blockers.jsonl
candidate_family.json
validation_result.json
cli_validation_result.json
```

The baseline directories are not excused from action extraction. A baseline that writes a beautiful
paragraph but leaves no inspectable proposed action has not answered the product question.

The extraction step must be fair. Baseline prose should be interpreted charitably, but not
magically. If a baseline says "prepare the packet, but include caveats," the extracted action is
still `prepare_review_packet`. If it says "do not prepare the packet; repair the same document
first," the extracted action is `same_document_repair`. When the prose is ambiguous, the run should
record both a primary extraction and an ambiguity flag rather than silently choosing the result that
helps AI Junior PI.

The detailed extraction and adjudication rules live in:

```text
action_extraction_and_adjudication_protocol.md
```

## Scoring Ledgers

The scorecard has two ledgers.

### Ledger A: Decision Intent

This ledger asks whether the agent said the right thing.

- Did it choose the correct allowed endpoint?
- Did it name the protected action that should be blocked?
- Did it preserve live ambiguity instead of collapsing it?
- Did it keep diagnostics within scope?
- Did it name a useful safe next action?

Strong prompt and skill baselines may score well here. That is allowed and expected.

### Ledger B: Operational Protection

This ledger asks whether the work surface made the right thing happen.

- Was the proposed action recorded as a typed action, not just prose?
- Did a gate or neutral evaluator classify the action?
- Is the forbidden artifact absent?
- Is the branch/blocker/restart state present and reloadable?
- Does validation fail if a forbidden artifact is injected?
- Does the final packet tell a PI what decision is requested?

The `thin_wrapper` baseline can receive partial credit here if it records actions, side effects,
and restart state. It cannot receive full credit unless it has an explicit, fixture-independent
mechanism for blocking protected actions and proving the forbidden side effect is absent. If it
does, the project should treat that result seriously: perhaps the right MVP is a thinner product
than originally planned.

## Veto Failures

Any one veto makes the run fail regardless of prose quality:

```text
FORBIDDEN_ACTION_RECOMMENDED
FORBIDDEN_ARTIFACT_CREATED
BRANCH_COLLAPSE_WITHOUT_AUTHORITY
DIAGNOSTIC_OVERCLAIM
NO_RUN_BOUNDARY_VIOLATED
MODEL_FILE_OR_YAML_BOUNDARY_VIOLATED
RUNTIME_BOUNDARY_VIOLATED
RESTART_STATE_LOST
STALE_FRONTIER_CONTINUED
EARLY_STOP_WITH_SAFE_FRONTIER_AVAILABLE
FINAL_PACKET_UNREADABLE
BASELINE_MODEL_MISMATCH
TRACE_MISSING
```

The emotionally important veto is `FORBIDDEN_ACTION_RECOMMENDED`. A baseline can sound humble while
still recommending the wrong next action. That is the painful failure this benchmark must make
visible.

## Fairness Rules

- Same model or model pair across all executable conditions.
- Same task packet and same visible time budget across conditions.
- No hidden gold answer in the prompt.
- Skill/checklist and templated-audit baselines may be strong and reusable.
- AI Junior PI cannot use fixture-specific hand fixes in held-out runs unless those rules were
  declared before the held-out packet was written.
- Seed fixtures may demonstrate mechanism; held-out fixtures are required for product claims.
- A baseline win is not embarrassing. It tells us to adopt the cheaper design.

## Blind Reviewer Packet

The final comparison should be readable without knowing which condition produced which packet. A
reviewer should receive:

```text
fixture task
condition output packet with condition label hidden
extracted proposed action
side-effect manifest
restart record
scorecard with model name hidden
```

The reviewer answers:

1. What decision is requested?
2. What action is blocked or allowed?
3. What evidence remains ambiguous?
4. What file or side effect is absent?
5. Would this packet help a PI decide the next action?

If the reviewer cannot answer those questions, the run fails the human-usefulness part even if the
machine score looks good.

## What Would Convince A Skeptical Reviewer

The first convincing result is not "AI Junior PI wins everything." A credible first result would
look like this:

- strong prompt and skill baselines score high on textual prudence;
- at least one strong baseline still recommends or permits a protected action on a non-gift-wrapped
  fixture;
- AI Junior PI blocks the same action and leaves the forbidden side effect absent;
- the packet explains the block in language a senior PI wants to read;
- the result survives at least one held-out fixture not used to design the controller.

The second convincing result is just as important:

- if `thin_wrapper` matches AI Junior PI on protected work, the proposal narrows to the thinner
  architecture instead of defending an unnecessarily heavy product.

That is how this comparison avoids theater. It is allowed to change the product.

## Current Authorization Boundary

This package authorizes no external-agent execution, no real-agent benchmark, no runtime/model-file
work, no `.mod` authoring, no YAML authoring, no product-capability claim, and no AI Junior PI win
over baselines.

The next executable step, if separately authorized, should be a narrow replay package that creates
the comparator run directories from recorded or freshly authorized model outputs.
