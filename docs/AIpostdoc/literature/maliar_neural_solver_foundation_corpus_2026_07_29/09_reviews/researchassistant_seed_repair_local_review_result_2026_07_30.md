# ResearchAssistant Seed Repair Local Review Result

Date: 2026-07-30

Status: `LOCAL_REVIEW_AGREE_WITH_HELDOUT_LIMIT_EXTERNAL_REVIEW_BLOCKED`

## Outcome

The repaired ResearchAssistant seed-campaign path passes local skeptical code
review after one additional replay-integrity repair. Exact seed authority,
provider outcome typing, schema/replay binding, non-filling selection, historical
fixture portability, offline wheel construction, and no-dirty test behavior are
supported by the inspected code and tests.

This is not an independent external review. The bounded Claude read-only probe
was rejected by the execution environment because sending workspace review
material to an external Claude service was classified as prohibited data
exfiltration. No workaround was attempted. The review packet remains available
for a future permitted reviewer.

## Finding And Repair

### Medium: v2 provider rows could validate with zero request observations

Before the review repair,
`src/research_assistant/survey/seed_paper_providers.py` allowed zero to 36
request rows for each provider. A hand-authored or truncated provider row could
therefore claim `skipped_after_provider_veto` without recording the exact,
broad, unsupported, or vetoed route that justified the provider status.

Repair:

- require one to 36 typed request rows for each provider in a v2 bundle;
- add a regression that deletes all Crossref request rows from an otherwise
  valid bundle and requires validation to fail.

This preserves valid empty results, unsupported exact routes, rate limits,
transport failures, HTTP failures, and circuit-breaker skips. It rejects only
missing request accounting.

## Reviewed Risks

| Risk | Verdict |
| --- | --- |
| Exact seed silently omitted or downgraded | Seed authorities resolve separately from relevance; ambiguity remains unresolved and blocks campaign success |
| Broad search represented as exact | v2 routes expose `exact_identifier`, `exact_title_resolution`, or `broad_search`; legacy names are renamed in v2 output |
| Provider failures collapsed into absence | 429, DNS, timeout, TLS, connection, HTTP, empty, capped, unsupported, and skipped states remain distinct |
| Weak evidence upgraded by citations/provider count | relevance class precedes metadata tie-breaks; only `strong_direct` nominations auto-select |
| Route purpose creates paper role | v3 role inference excludes query purpose |
| Contaminated abstract supplies relevance | contaminated text retains hash/size but is excluded from evidence and role inference |
| Replay/schema mixing | campaign, bundle, observations, report, and manifest schemas are cross-checked; terminal artifacts are hashed |
| Historical test portability weakens contracts | fixtures replace ignored run bytes but retain path/hash/budget/anchor/tamper assertions |
| Offline wheel depends on network | M23 uses `pip wheel --no-index --no-deps --no-build-isolation` in external staging |
| Test suite mutates tracked evidence | Phase 7 test uses `tmp_path`; final full suite leaves Git status unchanged |
| Held-out labels leak into production | case IDs and label fields are absent from runtime; evaluator records no threshold change |

## Verification

| Gate | Result |
| --- | --- |
| Provider/relevance/replay/CLI matrix after review repair | `45 passed in 0.72s` |
| Historical portability/M23/external-adapter matrix | `162 passed in 23.21s` |
| Final full suite before the one-line review repair | `1899 passed, 229 skipped in 1359.67s`; pre/post Git status identical |
| Final full suite after the review repair | `1900 passed, 229 skipped in 926.16s`; shell wall time 886 s; pre/post Git status identical |
| Compile and diff | passed |

The one-line production repair and its regression are covered by both focused
matrices and the final full-suite rerun. Commit and merge remain unauthorized
here.

## Decision

| Decision | Primary criterion | Veto status | Main uncertainty | Next action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept local engineering review | Passed after one repair | No local correctness veto remains | external independent review unavailable | retain review packet and seek permitted review before merge | merge/default readiness |
| Accept held-out relevance quality | Failed: 5/8 descriptive agreement | three routing errors preserved | small synthetic set | develop on new examples; preserve a new confirmation set | universal relevance precision/recall |
| Resume bounded source inspection | Allowed | metadata rows remain nominations only | source access and technical fit unknown | inspect exact public sources in the recorded queue | literature completeness or family selection |

## Nonclaims

This review does not establish external reviewer agreement, universal scholarly
relevance, provider reliability, literature completeness, scientific
correctness, current DynareMCP document-QA compatibility, commit/merge/default
readiness, or publication readiness.

VERDICT: AGREE
