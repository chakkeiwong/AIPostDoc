# ResearchAssistant Seed-Campaign Repair: Reboot Memo

Date: 2026-07-29
Status: `REPAIR_IMPLEMENTED_LIVE_VALIDATED_AND_FULL_SUITE_GREEN_WITH_HELDOUT_LIMIT`

## Mission

Repair ResearchAssistant's `survey seed-papers` workflow before running another
formal Maliar literature campaign.

The active frontier is deterministic tool repair and regression testing. It is
not another provider search, source survey, MathDevMCP pass, or neural-solver
experiment.

Governing plan:

`docs/plans/researchassistant_seed_campaign_correctness_repair_2026_07_29.md`

## Verified State

The network-policy issue is resolved. A trusted retry established:

- Crossref exact DOI: HTTP 200;
- OpenAlex exact DOI: HTTP 200;
- Semantic Scholar exact DOI: HTTP 200;
- arXiv title query: HTTP 200 with a valid empty result;
- Crossref and OpenAlex broad campaign access: successful but capped;
- Semantic Scholar broad search: HTTP 429/rate-limited; and
- all three retry campaign directories: locally replay-valid.

The metadata shortlist failed scientific relevance checks. The exact Maliar
paper was recovered but not selected, while unrelated papers were selected.

Authoritative result:

```text
TRANSPORT_GATE_PASSED_METADATA_RELEVANCE_GATE_FAILED
```

Consequences:

- provider access is not the current blocker;
- ResearchAssistant correctness repair is required;
- WP1 literature closure remains incomplete;
- no improvement family is selected; and
- training, HMC, filtering, posterior experiments, and publication remain
  closed.

## Read First

1. `/home/chakwong/python/DynareMCP/AGENTS.md`
2. `docs/AIpostdoc/mission_control.md`
3. `docs/AIpostdoc/mission_control_state.json`
4. `docs/AIpostdoc/scholarly_readability_mission_control.md`
5. `docs/plans/researchassistant_seed_campaign_correctness_repair_2026_07_29.md`
6. `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/wp1_network_retry_result_2026_07_29.md`
7. `/home/chakwong/python/ResearchAssistant/CLAUDE.md`

Run immediately:

```bash
cd /home/chakwong/python/DynareMCP
python3 docs/AIpostdoc/validate_mission_control.py
python3 docs/AIpostdoc/validate_scholarly_readability_mission_control.py
git status --branch --short

git -C /home/chakwong/python/ResearchAssistant status --branch --short
git -C /home/chakwong/python/ResearchAssistant rev-parse HEAD
```

## Repository State

ResearchAssistant was observed at:

```text
branch: main
commit: 9c0008f5c41b860cc958a23652aee54168248154
```

Its shared checkout contains pre-existing untracked LaTeX byproducts:

```text
proposal/research_development_assistant_design.bbl
proposal/research_development_assistant_design.blg
proposal/research_development_assistant_design.dvi
proposal/research_development_assistant_design.fdb_latexmk
proposal/research_development_assistant_design.fls
```

These files belong to the user. Do not delete, restore, ignore, stage, or
commit them as part of this repair.

Do not edit the shared ResearchAssistant checkout in place. Create or obtain a
dedicated writable branch/worktree from commit `9c0008f5...`. If writable
isolation is unavailable, stop and report that blocker.

## Bugs In Scope

1. No first-class DOI/arXiv/title seed authority in `seed-papers`.
2. Routes named `exact_*` perform broad searches.
3. HTTP 429, HTTP failures, and transport failures collapse into
   `not_available`.
4. A single incidental token can satisfy a compound facet.
5. Numeric/year overlap can become topical evidence.
6. Query-route purpose leaks into inferred scholarly role.
7. Contaminated abstracts can supply automatic relevance evidence.
8. Citation, provider, role, and coverage ranking can elevate weak matches.
9. `max_selected` is treated too much like a quota instead of a cap.
10. Existing tests omit the observed adversarial cases.

The retry also incorrectly supplied `Maliar Maliar Winant 2021` as a topical
facet. Bibliographic identity must instead enter through the new seed-authority
interface. Do not add a Maliar-specific production exception.

## Exact Restart

Execute Phase 0 of the governing plan:

1. Create the writable isolated ResearchAssistant worktree.
2. Add minimized deterministic fixtures reproducing the observed failures.
3. Add failing tests before changing production code.
4. Preserve the failing pre-repair test output.
5. Implement the versioned contract, provider, relevance, role, and selection
   repairs only after reproduction is established.

Do not begin by running another live campaign. Existing artifacts already
reproduce the problem.

## Acceptance Gate

The repair is not complete until all of the following hold:

- the Maliar DOI/title is retained as seed authority;
- fractional Brownian motion is rejected or review-only;
- unrelated parameter-estimation papers are not auto-selected;
- plausible neural-DSGE candidates remain nominations or review rows;
- numeric/year-only and generic-token-only facet matches fail;
- route purpose alone cannot establish a paper role;
- citation count cannot upgrade relevance class;
- returning zero or fewer candidates than the cap is valid;
- `rate_limited`, DNS, timeout, HTTP error, empty, capped, and available are
  distinct outcomes;
- historical v1/v2 artifacts replay through legacy validators;
- the existing generic benchmark passes;
- focused tests and the full ResearchAssistant suite pass; and
- a new trusted canary and one fresh bounded campaign replay locally.

Passing these gates repairs the tool. It does not prove literature
completeness, technical relevance, paper correctness, or method superiority.

## Protected Evidence

Do not modify or overwrite:

- the original seed campaign;
- the original adaptive, derivative, competitor, and variance campaigns;
- any `retry_20260729_*` campaign;
- `provider_canary_retry_2026_07_29.json`;
- `wp1_network_retry_result_2026_07_29.md`;
- the supplied Maliar PDF and official notebook; or
- the shared `/home/chakwong/python/dsge_hmc` checkout.

Any post-repair live run must use a fresh dated directory.

## Authority Boundaries

Local deterministic ResearchAssistant code and test work is authorized once a
writable isolated worktree exists. This memo does not authorize:

- private/paywalled data or credentials;
- unbounded retrieval or large downloads;
- GPU use or numerical/neural training;
- HMC, filtering, likelihood, or posterior experiments;
- changes to shared `dsge_hmc`;
- default or scientific-claim promotion;
- publication; or
- commit/push.

The final public-provider canary and campaign must run through the trusted
network-access gate in the governing plan.

## Required Handoff

Before resuming WP1 source inspection, record:

- changed ResearchAssistant files and schema versions;
- legacy-replay decision;
- focused, benchmark, and full-suite test results;
- fresh canary and campaign manifests;
- transport-versus-relevance decision table; and
- the bounded primary-source inspection queue.

## 2026-07-30 Reboot Closeout

Status: `REPAIR_IMPLEMENTED_LIVE_VALIDATED_AND_FULL_SUITE_GREEN_WITH_HELDOUT_LIMIT`.

Resume from the result file, not from this pre-implementation memo:

`docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/researchassistant_seed_campaign_repair_result_2026_07_30.md`

The implementation was committed and pushed as
`06e393d2d1e14ee04ebfbe4726190789667e10b0` on branch
`repair/seed-campaign-correctness`; it is not merged into `main`. Post-review focused verification is green
at `45 passed in 0.72s` and `162 passed in 23.21s`; the generic benchmark is
green; the live campaign is v3 and replay-valid; and the post-review complete
CPU-only suite is green at `1900 passed, 229 skipped in 926.16s` (886 s shell
wall time). The final run compared Git status before and after execution and
found no change; the Phase 7 harness test writes only to its `tmp_path`.

The follow-up fixed the 104 baseline failures without blanket skips. Historical
M20/M21 contracts now use deterministic test-owned evidence, M23 builds offline
without the undeclared `build` frontend, and document-QA success tests use a
frozen compatible provider. Current DynareMCP has retired the historical
`document-utility` command, so live document-QA compatibility is unsupported.

The held-out relevance artifact records `5/8` descriptive agreement and three
unrepaired routing errors. Do not tune production logic against that held-out
set. A further relevance repair requires new development examples and a new
untouched confirmation set.

Local skeptical review is complete. One concrete defect was repaired: a v2
provider row could previously validate without any request observations. The
validator now requires one to 36 request rows, with a regression test. External
Claude review was blocked by tenant policy and must not be retried or routed
around.

The bounded technical queue inspection is complete for the minimum role set.
Kase, Melosi, and Rottner
(2022) is technically inspected from a 56-page EconStor PDF and classified as
a parameter-conditioned neural solver plus downstream likelihood-network
method. Azinovic, Gaegauf, and Scheidegger's DEQN is technically inspected
from a public working-paper PDF and author-linked code repository, with an
explicit boundary that the snapshot is not asserted identical to the journal
version. Frenzel remains a newer direct-solver nomination but its SSRN PDF
route returned HTTP 403. Shiono remains an unresolved neural Bayesian
estimation nomination, and the separate Scheidegger 2026 script remains a
survey/tutorial nomination.

The downstream filtering/HMC boundary is now source-grounded by the durable
Corenflos et al. (2021) differentiable-filter audit and a technical reading of
Alenlov, Doucet, and Lindsten (2019) pseudo-marginal HMC. The latter requires a
nonnegative unbiased likelihood estimator and differentiable auxiliary
parameterization for target-preserving inference. Do not call Kase's likelihood
network the exact particle-filter likelihood, do not let residual cutoffs
silently redefine posterior support, do not claim held-out relevance quality,
and do not touch `dsge_hmc`.

The next decision surface is
`docs/plans/maliar_target_specific_comparison_plan_2026_07_30.md`. It is a
source-grounded, unexecuted plan. Execution still requires separate authority
for a dedicated `dsge_hmc` worktree and target-specific compute budget.

## 2026-07-30 Provenance Closeout

Two local corpus SHA-256 transcription errors were corrected without changing
any source bytes or scientific classification:

- DEQN working paper: `dcc0fd48ec8dfe47fe7f1dd84103cfedca06bb39a494bcacaa5d43e31adc84cb`.
- Frenzel Crossref metadata: `a0a597d7d2834fe450a6991ba9e3d1509d53f5829a163c65cfd50f362563584d`.

The corrected values agree across the corpus manifest, source reading or
retrieval records, and fresh local SHA-256 computation. Verification passed:

- mission-control validator;
- scholarly-readability validator;
- mission-control milestone snapshot with `PYTHONPATH=src`;
- 135 JSON documents and 23 JSONL rows parsed;
- 23 corpus rows, 21 local paths, and 21 declared hashes checked with zero errors;
- DEQN working-paper, README, and benchmark-source hash assertions;
- stale-hash negative search;
- isolated ResearchAssistant `compileall` and `git diff --check`.

This is a metadata/provenance repair only. ResearchAssistant remains unmerged;
the repair commit is preserved on the remote repair branch. Held-out relevance is
still limited to the recorded `5/8` descriptive agreement; no source ranking,
solver implementation, training, filtering, likelihood, HMC, posterior, or
default-promotion claim is made.
