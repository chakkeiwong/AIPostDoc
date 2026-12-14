# AI Postdoc Scholarly Web And Paper Search Default Authorization Plan

Date: 2026-06-11

Status:

```text
EXECUTED_WITH_CLAUDE_REVIEW_BLOCKED_AND_LOCAL_REVIEW_ACCEPTED
```

## Objective

Install a durable AI-Postdoc rule that public web, paper, source, erratum, appendix, replication-code,
and official model-file searches are default-authorized and expected for serious scholarly work.
The rule should reduce PI prompt fatigue and prevent local-only forensics from masquerading as
academic reconstruction.

The rule must not weaken existing evidence gates. External retrieval is an evidence branch and
corpus-building step, not a truth oracle, progress claim, or permission to run code or collapse
model hypotheses.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the master program and local agent instructions make public scholarly search an autonomous default while preserving Step 0 corpus discipline? |
| baseline/comparator | current master program and repo instructions already require durable corpus, citation closure, PI-style reading, ResearchAssistant preference, and source/code audit, but do not explicitly say public search/retrieval is expected and default-authorized |
| primary criterion | patch introduces a clear `SCHOLARLY_WEB_AND_PAPER_SEARCH_DEFAULT_AUTHORIZATION` rule with allowed actions, blocked actions, durable capture duties, failure labels, and master-program integration |
| pass criterion | future agents know to search public web/paper/source/code records before local-only forensics can close; search results must be captured in corpus/access records and remain non-authoritative until Step 0/substrate/review gates pass |
| veto diagnostics | policy allows private/paywalled/large downloads without approval; policy treats search hit count, downloaded code, or absence of hits as proof; policy bypasses ResearchAssistant/durable corpus; policy permits code execution/cloning/installation under search authorization; policy creates broad progress claims |
| explanatory diagnostics | targeted `rg` confirms new rule appears in `AGENTS.md`, `CLAUDE.md`, and the master program; review and closeout record exact patch surface |
| artifact preserving result | this plan, Claude review result, patched governance files, closeout record |
| not concluded | AI-Postdoc product capability, BGS correctness, literature review completion, foundation readiness, thesis progress, unseen-paper benchmark success, or any specific paper/source truth claim |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | pass: the baseline is the existing Step 0 corpus policy, not an assumption that search alone is enough |
| proxy metric drift | pass: number of search hits, PDFs, code files, or citations cannot certify correctness or progress |
| missing stop conditions | pass: stop after plan review, patch, targeted verification, and closeout; do not start a paper-specific literature run here |
| unfair comparison | pass: local corpus, public web, ResearchAssistant, official code, author pages, repositories, errata, and stable access blockers are all allowed evidence witnesses |
| hidden assumptions | pass with limit: public search cannot prove no private source exists; paywalled/private access remains approval-gated |
| stale context | pass: motivated by BGS line-64 external retrieval, but installed as a generic scholarly-work rule |
| environment mismatch | pass: policy authorizes research behavior; actual network commands still obey tool/sandbox approval and project storage rules |
| artifact mismatch | pass: the output is governance and plan text, not a foundation chapter, `.mod`, runtime result, or PDF |

Audit verdict:

```text
PASS_TO_REVIEW_AND_PATCH_IF_CLAUDE_ACCEPTS
```

## Proposed Patch Surface

| target | intended change |
| --- | --- |
| `AGENTS.md` | add project-local rule after the durable corpus section, so every agent sees search as default scholarly behavior |
| `CLAUDE.md` | add matching reviewer rule requiring Claude to reject local-only scholarly closure when public search/capture was skipped |
| `docs/plans/ai_postdoc_master_program_2026-05-25.md` | add milestone `0.98` and a section integrating the rule before the Mandatory Step 0 gate |

## Proposed Rule Content

The installed rule should state:

1. Public web and paper/source search is default-authorized and encouraged for serious AI-Postdoc
   scholarly synthesis, thesis, monograph, DSGE/model reconstruction, paper analysis, and
   research-salvage tasks.
2. Agents should search for public paper versions, appendices, errata, author pages, DOI/RePEc/NBER/
   arXiv/SSRN/Zenodo/OSF records, official repositories, Dynare model databases, GitHub/GitLab
   source records, replication packages, readmes, issue threads, and predecessor/successor papers
   when such sources could affect foundation choice, equation interpretation, code alignment, or
   hypothesis branching.
3. Agents should use ResearchAssistant when helpful, and otherwise use bounded public retrieval.
4. Small public PDFs, raw text/code files, readmes, model specs, and stable access records may be
   captured into `.localresources/` or the active durable corpus. Each material source needs a
   manifest/access row with URL/identifier, retrieval date, local path or access-blocker, hash or
   access-hash status, role, and non-claim boundary.
5. Search and retrieval cannot certify truth. External code is a witness, not an oracle. Absence of
   public results is not proof of absence. Search-hit count, repository freshness, or author-code
   existence cannot collapse model branches without source-specific reasoning.
6. Separate approval remains required for private credentials, paywalled access, emailing authors,
   unusually large downloads, broad repository clones when small raw files suffice, package installs,
   runtime execution, model-file creation, destructive actions, publication, or any action that
   crosses existing tool/sandbox policy.
7. Local-only scholarly closure must be labeled:

```text
local_forensics_without_external_source_search
```

when public search was feasible and material.

## Execution Steps

1. Create this plan and Claude review prompt.
2. Run Claude read-only review with the bounded worker wrapper.
3. If Claude accepts, patch the three governance surfaces.
4. If Claude rejects with material concerns, revise the plan or patch scope and rerun one bounded
   review round before patching.
5. Verify with targeted `rg`.
6. Record closeout with files changed, review verdict, non-claims, and next use of the rule.

## Execution Result

Claude review was attempted but blocked by the escalation reviewer as external workspace-data
disclosure. No Claude acceptance is claimed. The plan proceeded under the repo's independent-safe-
work rule with `review_pending`, after a local skeptical substitute review accepted the patch
boundary.

Patched files:

```text
AGENTS.md
CLAUDE.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
```

Closeout:

```text
docs/plans/reviews/ai_postdoc_scholarly_web_paper_search_default_authorization_2026_06_11/closeout.md
```

## Non-Claims

```text
NO_FOUNDATION_READY_CLAIM
NO_LITERATURE_REVIEW_COMPLETION_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_SPECIFIC_PAPER_TRUTH_CLAIM
NO_CODE_CORRECTNESS_CLAIM
NO_PRIVATE_SOURCE_ABSENCE_PROOF
NO_BYPASS_OF_SANDBOX_OR_HUMAN_APPROVAL_BOUNDARIES
```
