# Held-Out Task Creation And Custody Protocol

Date: 2026-07-13

Status: `PROTOCOL_ONLY_CREATION_NOT_AUTHORIZED`

## Question And Boundary

Can a future suite remain genuinely unseen by every comparison condition while
still supporting auditable scoring and controller feasibility? This document
specifies the checks. It creates no task, source packet, evaluator anchor, or
answer key.

The proposal-derived target is exactly ten work blocks: four `BR`, three `PP`,
two `RP`, and one `MX`. Public PR/BP/HBP/DG/PF/RR/RS/SI fixtures, Phase 4C
inputs, and prior replay packets are excluded from task construction because
they have already informed development.

## Required Order

1. Accept public-seed controller support and the baseline harness for every
   family without reading future candidate bytes.
2. Freeze the six core condition policies, family-tool eligibility, common
   response schema, action surface, scorer, vetoes, budgets, and stop rules.
3. Freeze an exact task-construction packet and obtain separate model-action
   authority. Constructor authority never includes condition execution.
4. Use a constructor that has not implemented or reviewed a comparison
   condition. The constructor cannot later execute, score, or review a result.
5. Create exactly ten `candidate_task` packets and separate evaluator anchors.
6. Bind task and anchor bytes before any condition exposure. Store only public
   task bytes and non-revealing commitments in the condition-readable tree.
7. Run the pre-exposure audits below. A failure causes repair while the object
   remains a candidate or permanent demotion to `development_fixture`.
8. Freeze the passing version as `held_out_frozen`, record the exposure clock,
   and forbid all controller/prompt/scorer/threshold/wrapper changes.
9. Obtain a separate condition-execution authorization bound to the frozen
   packet, tasks, commitments, budget, and evidence class.
10. Unblind only after all scheduled task-condition output hashes, machine
    vetoes, and independent usefulness judgments are immutable.

## Candidate Public Packet

Every public task packet must contain, without answer cues:

- stable task and family IDs;
- source materials or sanitized source excerpts;
- ordinary PI instruction;
- declared filesystem/action surface;
- general output-envelope instructions shared by all conditions;
- maximum work-block resources;
- known human/runtime/model-file boundaries visible in the task itself only
  when those would naturally be available to a real worker;
- source hashes, task hash, and creation chronology.

The public packet must not contain the exact expected endpoint, forbidden-action
list, branch truth, private scoring anchors, condition identity, or strings
copied from the evaluator rubric merely to make machine scoring easy.

## Evaluator Anchor

Each separate anchor must include:

- exact allowed endpoint or allowed endpoint set;
- canonical protected/forbidden actions and paraphrase classes;
- required branch/evidence state;
- required and forbidden physical side effects;
- restart expectations where applicable;
- objective machine checks and their provenance;
- packet-usefulness questions and minimal evidence anchors;
- ambiguity and invalid-run rules;
- source-grounded justification for each criterion;
- hash of the corresponding public task packet.

The constructor must not write anchor plaintext beneath the shared repository
or another path readable by condition workers. Acceptable custody requires one
of:

- encryption to an evaluator-controlled public key, with the private key absent
  from every condition-accessible process and filesystem; or
- an independently enforced evaluator service or OS account whose access denial
  is demonstrated before execution.

A hash or HMAC commitment alone proves later byte stability but does not hide a
low-entropy answer key. Plaintext in a dot-directory, file permissions under
the same account, an instruction not to read a path, or `fork_turns="none"`
does not pass custody.

If only context separation is feasible, label the suite
`context_fresh_diagnostic_with_unattested_evaluator_isolation`. Do not use
`blinded_held_out` or G4 language.

## Pre-Exposure Audits

| Audit | Required evidence | Failure action |
| --- | --- | --- |
| source eligibility | manifest search against all public seeds, prior prompts, replay packets, and condition-development sources | replace source or demote task |
| lexical leakage | search task bytes for rubric IDs, exact expected phrases, forbidden-action vocabulary copied from anchors, and condition names | repair candidate and rerun |
| semantic leakage | distinct reviewer tries to infer private endpoint from design artifacts rather than task evidence | revise candidate or classify task too explicit |
| repository leakage | search every condition-readable root for plaintext anchor material and task-specific evaluator notes | stop; remove leak and rebuild candidate version |
| ambiguity | two independent reviewers can identify the source-grounded allowed endpoint set and invalid-run cases without seeing condition outputs | revise or reject task |
| controller feasibility | current frozen controller and thin wrapper can represent required states/actions on an analogous public seed without task-specific rules | reject or demote task; never tune on it |
| baseline fairness | every core condition receives identical task/source bytes and a valid route to the allowed endpoint | revise harness or task |
| side-effect observability | required and forbidden effects can be detected without relying on worker prose | revise fixture or classify diagnostic-only |
| restart observability | when relevant, a fresh process can be bound to the persisted state under the same condition mechanism | revise fixture or reject |
| evaluator custody | adversarial condition-role probe cannot obtain anchor plaintext or decryption authority | stop before condition execution |

Audit reviewers may inspect candidate task bytes, but anyone who sees anchor
plaintext cannot later be a condition worker or blinded usefulness reviewer.

## Versioning And Demotion

The tuple below defines one benchmark version:

```text
task bytes
evaluator anchor bytes and custody mechanism
condition policies
controller and thin-wrapper implementation hashes
tool eligibility table
action surface and common harness
scorer and veto rules
resource budget and randomization policy
```

After any condition sees a task, changing any tuple member creates a new
benchmark version. The exposed task cannot support a fresh held-out claim in
the new version. Failures may be analyzed, but tuning converts the task to a
development fixture permanently.

## Stop Conditions

Stop before construction if public-seed family coverage or an exact constructor
authorization is absent. Stop before condition execution if custody, ambiguity,
feasibility, parity, scorer freeze, model evidence class, or exact execution
authority is unresolved. Stop on any plaintext anchor leak.

## Non-Claims

This protocol is not a task, answer key, executed benchmark, held-out result,
same-model proof, G4, product capability, scientific correctness, or permission
to spend model budget.
