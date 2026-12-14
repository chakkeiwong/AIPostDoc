# Claude Review Prompt Round 02: Panel Architecture Invocation Guard

You are a read-only reviewer. Do not edit files.

Review only the incremental repair made after Round 01. Round 01 accepted the panel
Russian-doll proposal architecture patch but raised this caveat:

```text
future execution prompts must explicitly invoke panel_russian_doll_proposal_architecture_review
rather than relying on weaker generic proposal reviews
```

Incremental repair to inspect:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
  - MS10P-G Invocation guard
  - failure label panel_dossier_execution_without_panel_architecture_review

docs/plans/ai_postdoc_micro_gated_workflow_subplan_2026-05-25.md
  - MS10P-G Invocation guard
  - failure label panel_dossier_execution_without_panel_architecture_review

docs/plans/ai_postdoc_review_architecture_subplan_2026-05-25.md
  - Panel Russian-Doll Proposal Architecture Review explicit invocation requirement
  - reject condition for missing explicit invocation
  - failure label panel_dossier_execution_without_panel_architecture_review
  - Required Review Targets table row for panel_russian_doll_proposal_architecture_review
```

Review questions:

1. Does the incremental repair close the Round 01 caveat?
2. Does it make `panel_russian_doll_proposal_architecture_review` discoverable in the required
   review-target index?
3. Does it prevent future panel/funder/working-group proposal packets from relying only on generic
   full-proposal, common-sense, reader-pull, rendered-PDF, or governance reviews?
4. Does the repair avoid overclaiming panel readiness, funding readiness, product capability,
   implementation readiness, thesis progress, or proposal acceptance?
5. Is the repair narrow enough that it does not create a new product/proposal execution plan by
   accident?

Return exactly one top-level verdict:

```text
ACCEPT
```

or

```text
BLOCK
```

If `BLOCK`, list the minimal required repairs. If `ACCEPT`, list any non-blocking caveats.
