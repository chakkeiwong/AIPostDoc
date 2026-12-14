# Panel Russian-Doll Proposal Architecture Patch Close Record

Date:

```text
2026-06-07
```

Status:

```text
closed_accept_invocation_guard_repaired
```

## Objective

Patch the AI-Postdoc master/subplans so funding-panel proposals are treated as layered
due-diligence dossiers, not compressed pitch decks.

## Skeptical Plan Audit

Before closing, the patch was checked for the main ways this repair could become fake progress:

| risk | audit verdict |
| --- | --- |
| wrong genre baseline | repaired: target is `panel_due_diligence_proposal`, not short pitch deck |
| proxy metric promotion | repaired: page count, appendix count, artifact count, and review count do not certify readiness |
| hidden review-routing assumption | repaired in Round 02: panel work must explicitly invoke `panel_russian_doll_proposal_architecture_review` |
| governance residue | repaired: internal scaffold must be translated into panel questions and evidence roles |
| artifact mismatch | bounded: current PDF is only a Layer 1 prototype / understandable outer shell |
| overclaim risk | bounded: no funding readiness, panel readiness, product capability, or proposal acceptance is certified |

## Patched Plan Surfaces

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
```

## New Stage

```text
MS10P-G panel_russian_doll_proposal_architecture
```

## New Review Target

```text
panel_russian_doll_proposal_architecture_review
```

## Claude Review

```text
ROUND_01_ACCEPT
```

Review file:

```text
docs/plans/reviews/panel_russian_doll_proposal_architecture_2026_06_07/claude_review_round_01_accept.md
```

Round 01 caveat:

```text
Future panel-proposal execution prompts must explicitly invoke
panel_russian_doll_proposal_architecture_review rather than relying on weaker generic proposal
reviews.
```

Round 02 repair review:

```text
ROUND_02_ACCEPT
```

Review file:

```text
docs/plans/reviews/panel_russian_doll_proposal_architecture_2026_06_07/claude_review_round_02_invocation_guard_accept.md
```

Round 02 finding:

```text
The invocation/discoverability guard closes the Round 01 caveat. The review target is now listed in
the Required Review Targets table, and future panel/funder/working-group proposal packets must name
panel_russian_doll_proposal_architecture_review rather than relying on generic proposal reviews.
```

## Meaning

The current revised PDF should be treated as:

```text
Layer 1 prototype / understandable outer shell
```

not as:

```text
panel-ready proposal
funding-ready dossier
product acceptance evidence
implementation readiness evidence
```

## Invocation Guard

Future panel-proposal execution prompts must explicitly invoke:

```text
panel_russian_doll_proposal_architecture_review
```

Otherwise the execution packet is non-authoritative for panel-dossier readiness and should block as:

```text
panel_dossier_execution_without_panel_architecture_review
```

## Non-Claims

This patch does not certify:

```text
product acceptance
proposal acceptance
funding readiness
panel readiness
product capability
implementation readiness
production readiness
thesis progress
BGS correctness
Snapshot authorization
monograph completion
```
