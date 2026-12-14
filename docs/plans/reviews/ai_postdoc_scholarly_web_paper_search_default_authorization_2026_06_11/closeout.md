# Scholarly Web And Paper Search Default Authorization Closeout

Date: 2026-06-11

Status:

```text
CLOSED_PATCH_INSTALLED_WITH_CLAUDE_REVIEW_PENDING
```

## What Changed

Installed a governance rule that public web, paper, source, erratum, appendix, replication-code,
official repository, Dynare model-file, and predecessor/successor paper search is default-
authorized and expected for serious AI-Postdoc scholarly work when such evidence could affect
foundation choice, equation interpretation, code alignment, errata status, or hypothesis branching.

Patched surfaces:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_scholarly_web_paper_search_default_authorization_plan_2026-06-11.md
```

Review and execution records:

```text
docs/plans/reviews/ai_postdoc_scholarly_web_paper_search_default_authorization_2026_06_11/review_round_01_prompt.md
docs/plans/reviews/ai_postdoc_scholarly_web_paper_search_default_authorization_2026_06_11/review_round_01_blocked_external_disclosure.md
docs/plans/reviews/ai_postdoc_scholarly_web_paper_search_default_authorization_2026_06_11/local_skeptical_review_round_01_accept.md
```

## Review Result

Claude review was attempted using the bounded worker wrapper but was blocked by the approval
reviewer because sending local plan/policy text to the external Claude service was treated as
workspace-data disclosure risk. No workaround was attempted and no Claude acceptance is claimed.

Local skeptical review accepted the patch boundary:

```text
ACCEPT_LOCAL_REVIEW_WITH_CLAUDE_REVIEW_PENDING
```

## Installed Behavior

Future scholarly AI-Postdoc agents should search public external witnesses without repeatedly
asking the PI for ordinary permission. They should use ResearchAssistant when helpful, otherwise
bounded public retrieval, and capture material sources in the durable corpus or `.localresources/`
with manifest/access rows, retrieval date, URL or stable identifier, hash or access-hash status,
source role, branch consequence, and non-claim boundary.

External retrieval updates the evidence tree only. Search results, downloaded files, official code,
repository freshness, and absence of public hits cannot certify truth, source absence, foundation
readiness, thesis progress, product capability, runtime readiness, or branch collapse without the
existing gates.

## Failure Labels Installed

```text
local_forensics_without_external_source_search
external_search_treated_as_truth
external_code_treated_as_oracle
public_source_absence_overclaimed
search_authorization_used_for_runtime_or_model_authoring
durable_capture_missing_after_external_search
```

## Verification

Targeted `rg` confirmed the heading, master-program gate, and failure labels in:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/plans/ai_postdoc_scholarly_web_paper_search_default_authorization_plan_2026-06-11.md
docs/plans/reviews/ai_postdoc_scholarly_web_paper_search_default_authorization_2026_06_11/
```

## Non-Claims

```text
NO_CLAUDE_ACCEPTANCE_CLAIM
NO_FOUNDATION_READY_CLAIM
NO_LITERATURE_REVIEW_COMPLETION_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_SPECIFIC_PAPER_TRUTH_CLAIM
NO_CODE_CORRECTNESS_CLAIM
NO_PRIVATE_SOURCE_ABSENCE_PROOF
NO_BYPASS_OF_SANDBOX_OR_HUMAN_APPROVAL_BOUNDARIES
```
