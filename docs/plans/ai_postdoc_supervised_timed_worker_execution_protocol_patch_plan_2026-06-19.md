# AI Postdoc Supervised Timed Worker Execution Protocol Patch Plan

Date: 2026-06-19

## Objective

Document and install the "postdoc supervises a master student" execution
pattern into the master program. The goal is to support longer timed debugging
or research runs without token burn or uncontrolled drift:

```text
PI/user authorizes objective
-> Codex supervisor writes finite work order
-> worker executes bounded block and logs artifacts
-> worker proposes new nodes only through node cards
-> supervisor reviews progress/evidence
-> supervisor approves bounded expansion, amends direction, or stops
-> senior-PI readout after the time box
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the master program explicitly support supervised timed worker execution with legitimate node discovery while preserving endpoint discipline and human boundaries? |
| baseline/comparator | Existing Safe Persistent Execution Protocol and Senior-PI Meeting Cadence Execution Rule. |
| primary criterion | Patch the master program with a supervised timed worker protocol and add reusable templates for work orders, node proposal cards, supervisor reviews, and close records. |
| veto diagnostics | Protocol authorizes uncontrolled exploration, source/model edits, external disclosure, posterior/final-model claims, branch deletion, or bypassing supervisor/human boundaries. |
| explanatory diagnostics | grep checks for core rule, EXPAND_NOW/DEFER/STOP node triage, supervisor authority limits, and template paths. |
| not concluded | no BGS scientific progress, product capability, unsupervised autonomy, runtime authorization, external-agent authorization, or final-model claim. |
| preserving artifact | This plan, master-program patch, templates, and focused check output in final response. |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | PASS: patch extends existing autonomy/cadence rules rather than replacing them. |
| proxy metric risk | PASS: timed execution is not treated as progress unless artifacts/evidence satisfy a work order. |
| missing stop condition | PASS: protocol must include time budget, supervisor review, stop boundaries, and node triage. |
| hidden assumption risk | PASS_WITH_LIMITS: worker can be a detached shell/tmux/local script or a future agent, but Codex remains supervisor unless explicitly changed. |
| artifact-answer mismatch | PASS: templates and master text directly support future timed supervised runs. |

Execution may proceed.

## Planned Edits

- Patch `docs/plans/ai_postdoc_master_program_2026-05-25.md` after the Senior-PI Meeting Cadence rule.
- Add reusable templates:
  - `docs/AIpostdoc/templates/supervised_timed_worker_work_order_template.md`
  - `docs/AIpostdoc/templates/supervised_worker_node_proposal_card_template.md`
  - `docs/AIpostdoc/templates/supervised_timed_worker_supervisor_review_template.md`
  - `docs/AIpostdoc/templates/supervised_timed_worker_close_record_template.md`

## Non-Claims

This patch is controller design only. It does not run BGS debugging, authorize
MCMC, authorize source/model edits, authorize external disclosure, certify
unsupervised autonomy, or establish any scientific/model result.
