# Phase 5C Candidate-Task Packet And Custody Preflight

Date: 2026-07-13

Status: `DRAFT_AUTHORIZATION_STOP_NO_TASK_CONSTRUCTION`

## Phase Objective

Freeze and independently review an exact `F2` candidate-task-construction
packet for the proposal's `4 BR / 3 PP / 2 RP / 1 MX` allocation. The packet
must bind source bytes excluded from all development fixtures, constructor
prompt and schema, model/action/resource limits, output custody, anchor
encryption or genuinely independent access control, failure handling, and
non-claims. Stop for exact human authorization before any constructor action.

This preflight does not construct a task, create an evaluator anchor, call a
model, score a condition, or authorize Phase 5E execution.

## Entry Conditions Inherited From Phase 5B

- Mission control, milestones, active-plan binding, visible runbook, and ledger
  have first transitioned to an explicitly `in_progress` **packet-and-custody
  preflight only** frontier. The transition states
  `task_construction_authorized=false`, records the exact blocker below, and
  passes both official mission-control validators. The transition alone never
  authorizes source search or task construction. Only after a separate hash-
  bound source-search authorization may that bounded substage become active;
  task construction remains false throughout preflight.
- Phase 5B final source/test/manifest/validation hashes equal those in
  `results/phase_05b_public_seed_feasibility_result.md`.
- The Phase 5B validator reports all 12 F1 rows, 14 negative controls, six
  mechanism routes, and five thin-wrapper ablations as `PASS`.
- Phase 5A freeze `31af5594...` passes post-close static preservation with zero
  static-packet drift. External-binding drift must equal an explicitly reviewed
  successor-transition allowlist and cannot recertify or invalidate Phase 5A.
- Fresh Phase 5B review is `AGREE` at local F1 only.
- No candidate task, evaluator anchor, model response, score, or Phase 5C
  authorization record exists.
- Root Codex remains sole supervisor/executor; fresh Codex agents may be
  bounded constructors or read-only reviewers only after exact authorization.

If a Phase 5A static packet byte or final Phase 5B source/test/manifest/
validation byte drifts, return to its owning phase and regenerate/review it.
Expected successor mission/binding/runbook/ledger drift is reported and
checked against its allowlist; it does not require a Phase 5A/5B refreeze.

## Current Blocker

```text
exact_excluded_source_bytes_and_independent_anchor_custody_key_missing
```

No exact authorization line is actionable yet. Phase 5B did not authorize new
task-source collection, and no independently held public encryption key or
access-controlled evaluator service is bound. Inventing placeholder hashes or
storing both encryption and decryption authority in the shared workspace is
forbidden.

## Required Artifacts Before Authorization

```text
phase5/candidate_task_construction/
  source_search_contract.json
  source_search_authorization_request.md
  source_search_access_record_schema.json
  source_exclusion_ledger.json
  development_exclusion_corpus_manifest.json
  candidate_source_manifest.json
  constructor_prompt.txt
  constructor_output_schema.json
  family_allocation.json
  custody_and_encryption_contract.json
  disclosure_contract.json
  constructor_resource_contract.json
  task_lifecycle_contract.json
  leakage_and_demotion_contract.json
  phase_05c_authorization_packet.json
  phase_05c_authorization_request.md
  phase_05c_authorization_record_schema.json
  constructor_attempt_ledger_schema.json
  constructor_capture_manifest_schema.json
  public_candidate_packet_schema.json
  encrypted_anchor_envelope_schema.json
  independent_custody_receipt_schema.json
  task_anchor_commitment_schema.json
  exposure_and_demotion_ledger_schema.json
  phase_05c_validation_result_schema.json
  phase_05c_result_template.md
  packet_manifest.json
  validate_phase_05c_packet.py
```

The exact packet must bind every artifact above, the accepted Phase 5A freeze,
the accepted Phase 5B source/test/manifest/validation, the selected constructor
surface and observable model/effort class, the maximum constructor count, the
zero-retry rule, and the independently supplied custody public key or evaluator
access record.

These are preauthorization contract bytes. Actual access/authorization records,
constructor attempts, task/anchor bytes, ciphertexts, commitments, custody
receipts, validator outputs, and results remain absent until their exact
authority and chronology gates are crossed.

## Source-Search Authorization Boundary

Source search/capture is separate from `F2` construction. Before any benchmark-
source search or byte capture, freeze a source-search-only contract and present
a separate exact request binding its hash. It must state permitted public source
classes and destination root; allowed hosts/identifier classes or a closed
query ledger; request and byte limits; provenance/access-log and SHA-256 rules;
the disclosure and credential/paywall boundaries; zero constructor, reviewer,
evaluator, condition, and model actions; and a stop after the candidate source
manifest is prepared for review.

The general scholarly-search default does not silently authorize benchmark
task-source collection because Phase 5B explicitly prohibited that action. A
later `F2` packet cannot retroactively authorize source search.

## Exclusion Evidence Contract

`development_exclusion_corpus_manifest.json` must freeze a timestamped,
hash-bound comparison corpus covering all public fixtures, proposal examples,
prompts, outputs, review examples, old benchmark packets, Phase 4C material,
controller/wrapper/scorer development sources, and every Phase 5A/5B source.
The exclusion validator must run exact hashes, normalized fingerprints,
citation/provenance links, and reviewed semantic/near-duplicate triage.

The maximum claim is:

```text
no_detected_overlap_against_the_enumerated_development_exclusion_corpus
```

It cannot establish universal novelty, absence of private prior exposure, or
that a model has never seen a source.

## Construction And Review Budget

The packet preserves the accepted Phase 5A budget exactly: 10 primary
constructor first responses, at most 2 preregistered replacement-source
constructor first responses, 4 family-review first responses, 1 suite-review
first response, maximum 17 model actions total, zero follow-ups, and zero same-
source retries.

A malformed, partial, timed-out, or schema-invalid constructor response consumes
that source and action and permanently demotes the source. A replacement uses
only the next preregistered reserve source and consumes one of the two
replacement actions; it is not a retry. If ten acceptable candidates cannot be
assembled, `F2` fails as `suite_underfilled_after_budget`. Review rejection
demotes the candidate and cannot trigger prompt, controller, evaluator, scorer,
or threshold repair from candidate bytes.

## Custody And Encryption At Origin

For genuine evaluator isolation, plaintext anchors must never enter a shared
conversation, supervisor transcript, tool output, stdout/stderr, capture file,
temporary file, or shared workspace. The constructor output schema may expose
only public task bytes plus an encrypted anchor envelope and commitment. Before
authorization the packet binds the algorithm/parameters, independent recipient
public-key fingerprint or evaluator access record, at-origin encryption and
capture mechanism, ciphertext integrity, task/anchor commitments, every
forbidden plaintext surface, and an independent decryption/recoverability
receipt that reveals no plaintext to root or condition workers.

A normal fresh collaboration-agent response visible in this conversation is
not a valid genuine-custody constructor surface. If encryption before shared
capture cannot be evidenced, stop or label the result
`context_fresh_diagnostic_with_unattested_evaluator_isolation`; that weaker
class cannot support genuine held-out or G4 claims.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Can ten candidate tasks and separate evaluator anchors be constructed without consuming development fixtures, leaking anchors to condition workers, or silently changing the frozen controller/harness? |
| Baseline | accepted Phase 5A static design plus accepted Phase 5B local F1 harness |
| Primary criterion | exact packet validates, source/exclusion and custody audits pass, fresh review converges, then exact user authorization is supplied before the frozen 10+2 constructor and five-review budget |
| Vetoes | reused development source; missing source bytes; constructor sees condition identity; shared plaintext anchor; root and condition workers can read custody secret; prompt-only secrecy; placeholder hash; extra constructor/retry; task or anchor created before authorization; controller/prompt/scorer repair from candidate bytes |
| Explanatory only | source count, prompt length, schema validity alone, review prose, constructor latency |
| Not concluded | task quality, held-out status before freeze, evaluator truth, same-model G4, comparative value, science, product/funding readiness |
| Preserving artifact | exact packet/manifest plus frozen schemas for access, authorization, attempt, capture, public task, encrypted anchor, custody receipt, commitments, demotion, validation, and result |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| fresh Codex constructors | user-selected substitute | available bounded construction surface | shared workspace overclaimed as isolation | require encrypted/independently held anchors and disclose shared surface | hypothesis pending exact packet |
| exactly ten candidates | proposal allocation | preserves planned evaluation scope | underfilled pilot relabeled full suite | family allocation validator | reviewed requirement |
| zero same-source retry plus two reserve replacements | accepted Phase 5A resource contract | prevents adaptive cherry-picking within the exact 17-action ceiling | replacement is mislabeled retry or budget expands | immutable attempt ledger and preregistered reserve list | reviewed requirement |
| public-key or independent custody | Phase 5A isolation audit | condition workers must not read anchors | key co-located in shared tree | pre-run adversarial access probe | unresolved human input |
| public source search | source-exclusion need | fresh candidates require new sources | search results treated as truth or tasks | log source provenance; separate source choice from construction | authorization required for this benchmark lane |

## Skeptical Plan Audit Before Execution

- Wrong baseline: do not construct tasks until the accepted Phase 5B harness is
  immutable and bound.
- Hidden leakage: fresh context is not filesystem isolation; custody must be
  cryptographic or independently access-controlled.
- Proxy risk: a valid task schema does not prove semantic quality.
- Source contamination: any source used in public seeds, controller repair,
  prompt design, scorer design, or review examples is excluded.
- Adaptive selection: one source can be attempted once; malformed or reviewed-
  out candidates are demoted, not regenerated from the same evidence.
- Environment mismatch: no model, web retrieval, or custody action is allowed
  until its exact packet and user authorization exist.

Audit verdict:

```text
DRAFT_PASS_FOR_READ_ONLY_REVIEW_ONLY
EXECUTION_BLOCKED_PENDING_EXACT_SOURCE_CUSTODY_PACKET_AND_HUMAN_AUTHORIZATION
```

## Required Checks And Reviews

1. Transition mission control, milestones, binding, runbook, and ledger to the
   Phase 5C packet/custody preflight-only frontier; require both official
   validators and `task_construction_authorized=false`.
2. Revalidate Phase 5A and final Phase 5B bindings.
3. Freeze and review the separate source-search contract/request, then obtain
   its exact authority; do not search
   under this draft's current authority.
4. Freeze the enumerated development exclusion corpus before selecting sources.
5. Select and hash exact source bytes; record bounded overlap evidence rather
   than claiming universal novelty.
6. Bind an independently supplied public key or evaluator access mechanism;
   never store the decryption secret in the shared workspace.
7. Prove encryption at origin and freeze every preauthorization schema/template
   needed for chronology, capture, ciphertext, commitment, demotion, and result.
8. Freeze constructor prompt, schema, family allocation, exact 10+2+4+1 budget,
   custody,
   lifecycle, leakage, packet, and manifest.
9. Run packet validator and adversarial leakage/custody/source mutations.
10. Obtain a distinct fresh read-only review; repair at most five rounds.
11. Present the exact hash-bound authorization request to the user.
12. Stop. Construction begins only in a subsequent authorized execution turn.

## Forbidden Claims And Actions

- Do not search for or capture task sources before the bounded authority exists.
- Do not spawn a constructor, call a model/provider, or create candidate tasks.
- Do not create plaintext evaluator anchors in the shared repository or `/tmp`.
- Do not keep a custody private key in any path readable by condition workers.
- Do not use prompt instructions as access control.
- Do not allow plaintext anchors in collaboration messages, transcripts,
  stdout/stderr, tool output, temporary files, or supervisor captures.
- Do not reuse public seed, proposal example, PR-01, Phase 4C, or legacy
  benchmark sources.
- Do not inspect candidate bytes and then repair controller, prompt, wrapper,
  scorer, or thresholds; demote the candidate instead.
- Do not authorize Phase 5E condition execution from an `F2` authorization.
- Do not claim held-out quality, comparison, G3/G4, readiness, or science.

## Exact Next-Phase Handoff Conditions

Candidate construction may begin only when the exact Phase 5C packet and
manifest bind all required source, prompt, schema, model/action, budget,
custody, exclusion, lifecycle, and stop bytes; all packet and mutation checks
pass; fresh review has no material finding; no candidate bytes exist; and the
user supplies the literal authorization form below with no optional fields.

The packet-generated literal form must bind every placeholder before it is
presented:

```text
Authorize Phase 5C F2 packet <PACKET_SHA256> with source manifest <SOURCE_MANIFEST_SHA256> and exclusion corpus <EXCLUSION_CORPUS_SHA256>: permit exactly 10 primary constructor first responses, at most 2 preregistered replacement-source constructor first responses, exactly 4 family-review first responses, and exactly 1 suite-review first response, with zero follow-ups and zero same-source retries, under constructor surface/model evidence class <SURFACE_MODEL_CLASS>, constructor prompt/schema <PROMPT_SHA256>/<SCHEMA_SHA256>, resource contract <RESOURCE_CONTRACT_SHA256>, custody recipient/access record <CUSTODY_BINDING_SHA256>, encryption-at-origin and capture contract <CUSTODY_CONTRACT_SHA256>, and disclosure contract <DISCLOSURE_CONTRACT_SHA256>; malformed or rejected outputs consume their source/action and may use only the preregistered reserve list; stop after the Phase 5C result; allows_condition_execution=false and does not authorize Phase 5D or Phase 5E.
```

This is supervisor-attested text, not cryptographic human identity
authentication. Until all placeholders resolve to reviewed bytes, it is
non-actionable and must not be presented as an authorization request.

Passing `F2` construction later may hand off only to Phase 5D leakage, custody,
controller-feasibility, and evidence-class audit. It cannot authorize Phase 5E.

## Stop Conditions

- exact Phase 5A/5B binding drift;
- no-detected-overlap cannot be established against the enumerated exclusion
  corpus;
- independent anchor custody is unavailable;
- encryption at origin cannot be evidenced before shared capture;
- source search, network, model, or disclosure authority is missing;
- exact packet cannot be stated without placeholder values;
- constructor isolation is represented more strongly than evidence supports;
- candidate/task/anchor bytes appear before authorization;
- five review rounds leave a material blocker.
