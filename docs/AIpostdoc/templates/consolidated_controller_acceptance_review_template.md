# Consolidated Controller Acceptance Review Template

Target class: `ai_postdoc_consolidated_controller_installation_review`

Review round:

Prompt path:

Claude command:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

## Verdict

```text
ACCEPT | REJECT | INVALID_NO_TOP_LEVEL_VERDICT | REVIEW_UNAVAILABLE
```

## Artifacts Inspected

| artifact | inspected? | relevant finding |
| --- | --- | --- |
| `AGENTS.md` | | |
| `CLAUDE.md` | | |
| master program and subplans | | |
| automatic execution plan and subplan | | |
| AI-PostDoc skill spec | | |
| automatic execution templates | | |
| prior controller review report | | |
| unseen-paper closure report | | |
| automatic execution plan-review records | | |

## Required Checks

| check | verdict | evidence |
| --- | --- | --- |
| original controller rejection narrowed to unseen-paper loophole | | |
| unseen-paper closure execution review accepted | | |
| controller installation acceptance distinct from product-capability acceptance | | |
| automatic execution mode installed | | |
| consolidated controller review loop fully automatic | | |
| BGS micro-step review loops fully automatic after controller acceptance | | |
| Claude review loops do not require fresh PI approval when specified | | |
| BGS remains benchmark fixture, not master objective | | |
| Snapshot 08 remains authorization-gated | | |
| product capability requires actual unseen-paper benchmark execution package and verdict | | |

## Failure Handling

If `REJECT`, name the exact valid gap:

Required patch:

If invalid/no-verdict:

```text
rerun | tighten_prompt | embed_inspection_transcript
```

If review unavailable:

Infrastructure evidence:

Independent safe work remaining?

```text
yes | no
```

## Certification Scope

If `ACCEPT`, this review certifies:

```text
controller_installation_acceptance_only
```

It does not certify:

```text
BGS_benchmark_success
Snapshot08_authorization
Snapshot08_quality
AI_PostDoc_product_capability
unseen_paper_benchmark_execution
```
