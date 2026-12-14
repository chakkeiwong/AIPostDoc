# ResearchAssistant Seed Repair Independent Review Packet

Status: `READY_FOR_READ_ONLY_REVIEW`

Date: 2026-07-30

## Role Contract

Codex is supervisor and executor. Claude is a read-only reviewer only. Claude
must not edit files, run experiments, launch agents, use network tools, or
change state.

## Question

Does the uncommitted ResearchAssistant repair correctly implement exact seed
authority, typed provider outcomes, conservative relevance routing, immutable
replay, and self-contained tests without weakening historical integrity checks
or overclaiming the held-out result?

## Scope

ResearchAssistant worktree:

`/tmp/ResearchAssistant-seed-repair`

Production files:

- `src/research_assistant/survey/seed_paper_providers.py`
- `src/research_assistant/survey/seed_papers.py`
- `src/research_assistant/cli_actions/survey.py`
- `src/research_assistant/cli_registration/survey.py`
- `src/research_assistant/survey/m23_operational_acceptance.py`
- `scripts/literature_survey_phase7_validation_harness.py`

Key test and fixture files:

- `tests/unit/test_seed_paper_providers.py`
- `tests/unit/test_seed_paper_relevance.py`
- `tests/unit/test_seed_relevance_heldout.py`
- `tests/integration/test_seed_papers_cli.py`
- `tests/integration/test_seed_papers_benchmark.py`
- `tests/scripts/conftest.py`
- `tests/unit/conftest.py`
- `tests/fixtures/seed_papers_benchmark/maliar_adversarial.json`
- `tests/fixtures/seed_papers_benchmark/heldout_relevance.json`
- `scripts/evaluate_seed_relevance_heldout.py`

Durable evidence:

- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/researchassistant_seed_campaign_repair_result_2026_07_30.md`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/researchassistant_seed_repair_run_manifest_2026_07_30.json`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/10_orchestration/researchassistant_seed_relevance_heldout_result_2026_07_30.json`

Out of scope:

- `dsge_hmc` implementation or scientific correctness;
- universal paper relevance, recall, or literature completeness;
- current DynareMCP `document-utility` compatibility;
- commit, merge, push, or default promotion;
- provider reliability beyond the recorded bounded canary and campaign.

## Changed Surface

- Repeated CLI `--seed` accepts DOI, arXiv, OpenAlex, Semantic Scholar, and
  title authorities.
- Exact provider routes precede broad topic routes.
- Provider outcomes distinguish available, empty, capped, rate-limited,
  transport failure, HTTP failure, unsupported exact route, and circuit-breaker
  skips.
- Campaign, report, manifest, provider bundle, and observation schemas are
  versioned; legacy v1/v2 replay remains supported without implicit migration.
- Relevance uses source-visible evidence classes; years and generic words do
  not establish compound facets; contaminated abstracts do not supply
  automatic evidence; query purpose does not create a semantic paper role.
- `max_selected` is a cap rather than a fill target.
- Historical M20/M21 tests use deterministic test-owned evidence while keeping
  path, hash, budget, semantic-anchor, replay, and tamper checks.
- M23 uses the installed offline `pip wheel` PEP 517 path rather than requiring
  an undeclared `build` frontend.
- The Phase 7 harness accepts an output root so its test writes to `tmp_path`
  instead of deleting and rebuilding tracked validation evidence.

## Evidence

| Command | Exit | Key output | Artifact |
| --- | ---: | --- | --- |
| `CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3 -m pytest -q` plus pre/post status equality | 0 | `1899 passed, 229 skipped in 1359.67s`; Git status unchanged | run manifest/result |
| focused repair matrix | 0 | `164 passed in 29.67s` | result note |
| focused seed and held-out matrix | 0 | `44 passed in 0.90s` | result note |
| generic seed benchmark | 0 | 6/6 cases, 9/9 must-find, zero forbidden selection | benchmark JSON |
| trusted canary and direct/foundation campaign | 0 | Maliar DOI first as `SEED_AUTHORITY`; fractional-Brownian control not selected; replay exact | canary/campaign artifacts |
| held-out relevance evaluator | 0 | 5/8 descriptive agreement; no threshold change | held-out JSON |
| `compileall`, `git diff --check`, mission validators | 0 | passed | local output/result note |

Run manifest:

| Field | Value |
| --- | --- |
| Git commit | `9c0008f5c41b860cc958a23652aee54168248154`; dirty isolated repair branch |
| Branch | `repair/seed-campaign-correctness` |
| Environment | Python 3.11, source worktree via `PYTHONPATH=src` |
| CPU/GPU | CPU-only; `CUDA_VISIBLE_DEVICES=-1` |
| Random seeds | N/A for deterministic metadata normalization and tests |
| Plan | `docs/plans/researchassistant_seed_campaign_correctness_repair_2026_07_29.md` |
| Result | `10_orchestration/researchassistant_seed_campaign_repair_result_2026_07_30.md` |
| Held-out | `10_orchestration/researchassistant_seed_relevance_heldout_result_2026_07_30.json` |

## Skeptical Review Questions

1. Can an exact seed be silently omitted, ambiguously matched, or downgraded by
   topical evidence?
2. Can a broad search route still be represented as exact, or can 429/DNS/
   timeout/HTTP/empty outcomes collapse into one state?
3. Can query purpose, citation count, provider count, or quota pressure upgrade
   a weak row into automatic selection?
4. Are contaminated abstracts, numeric tokens, or generic one-token overlaps
   still capable of establishing a compound facet?
5. Can schema mixing, duplicate rows, ordering drift, or artifact tampering pass
   replay?
6. Do test-owned historical fixtures weaken the production contract or merely
   remove dependency on ignored historical output bytes?
7. Does the held-out evaluator leak labels or case IDs into production, tune
   against the held-out set, or overstate 5/8 agreement?
8. Does the M23 `pip wheel` change preserve offline/no-dependency behavior?
9. Does the Phase 7 output-root change preserve default CLI behavior while
   preventing test mutation of tracked evidence?

## Pass And Block Criteria

Pass only if:

- exact authorities and provider outcomes are correctly typed and replay-bound;
- weak evidence cannot be upgraded by ranking metadata or selection pressure;
- legacy behavior remains explicit and immutable;
- test portability does not weaken integrity checks;
- the final suite and no-dirty evidence are consistent with the code; and
- limitations and held-out errors are reported without scientific promotion.

Block if any material correctness defect, silent schema drift, replay bypass,
label leakage, weakened tamper check, unsafe provider classification, or
unsupported claim remains.

## Known Limitations

- Held-out routing agrees on 5/8 cases. Two single-facet rows are over-selected;
  one unrelated neural-network row is routed to review.
- The held-out set is small and synthetic. It was not used to tune production.
- Current DynareMCP no longer exposes the historical `document-utility` CLI;
  ResearchAssistant tests only the frozen adapter contract.
- `ruff` and `mypy` were unavailable; no installation was authorized.
- The work remains uncommitted and unmerged.

## Nonclaims

Even if this review passes, do not conclude:

- universal relevance precision or recall;
- literature completeness or paper correctness;
- current DynareMCP document-QA compatibility;
- scientific validity of Maliar improvement candidates;
- merge, default, publication, product, or funding readiness.

## Requested Verdict

Findings first, ordered by severity with file and line references. End with
exactly:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
