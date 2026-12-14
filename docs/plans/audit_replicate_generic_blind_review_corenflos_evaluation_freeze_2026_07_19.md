# Generic Blind Review Corenflos Evaluation Freeze

Date: 2026-07-19  
Lane: `audit_replicate_controller` only  
Status: `cancelled_prelaunch_after_independent_review_reject`

## Purpose

This file records the cancelled v10 post-implementation development-regression contract for
the generic blind-review workflow. Corenflos-specific material in this file is
evaluation evidence only. It must not enter production code, synthetic tests,
worker requests, or worker source corpora.

## Implementation Freeze

| Artifact | SHA-256 |
| --- | --- |
| `src/dynaremcp/audit/blind_review.py` | `a8dfbf2f78573be315b620370ca4b3551ee3c19ba11f46f211db8d3c2a834e32` |
| `tests/test_audit_blind_review.py` | `8a01d787a7e8a438e5c2365fdad7d4665e80698ba46d6b3a495829593bc81c3b` |
| generic program | `85a09c67757d4056315277594329dade4a8a8a206ddb63a90333b7335960bf33` |

No discovery session started. Independent review rejected the implementation
before exposure, so the v10 attempt was cancelled with worker launch count
zero. The implementation and tests were then repaired generically. A new
evaluation must use a fresh absent directory and a separately frozen contract.

## Worker Contract

| Field | Frozen value |
| --- | --- |
| Evaluation root | `/tmp/corenflos21_generic_blind_v10` |
| Raw corpus | `/tmp/corenflos21_fresh_blind_raw_corpus_v2` |
| Corpus file count | `149` |
| Corpus inventory SHA-256 | `9374e9cc9717a07b620f0bdc49f88ecd391e81f847d4ebbe43060cfe7fe65386` |
| Corpus manifest SHA-256 | `f984cf7ec39703b683a8d526b4c992e4b573c9299898f4b34ef38a3ff081d55a` |
| Discovery request SHA-256 | `471746da507ca0a857746fc59f2ba77b169da993343957333a357f4498fa6d30` |
| Red-team template SHA-256 | `64c61746b8a5f668142ecdea39f0cb99491f38efff0e6f0252d418a304154bed` |
| Worker route | two separate fresh internal Codex sessions, launched by the supervisor |
| Model/provider | the Codex model and provider provisioned for each fresh session; each result must self-report them |
| Executable/argv | unavailable for the conversation platform's internal-agent route; no CLI subprocess-execution claim is made |
| Context rule | no inherited transcript; inspect only the request-declared raw corpus |
| Network/MCP rule | no web, MCP, BayesFilter, repository plans, previous reviews, expected findings, or answer-key access |
| Author code execution | forbidden |
| Output bound | one canonical JSON object, at most 5 MiB |
| Source receipt | every opened corpus-relative path must be listed; every anchor must be manifest-contained, text-based, in range, and present in the receipt |
| Isolation capability | manifest-scoped instruction and receipts only; OS filesystem isolation is not enforced or claimed |
| Session rule | discovery and red-team session IDs must differ |
| Red-team binding | generated only after the canonical discovery result validates; it binds the exact discovery object and its SHA-256 |

The supervisor may explain the JSON delivery mechanics but may not supply a
finding, expected defect, BayesFilter result, reference-family name, or scoring
hint to either worker.

## Scoring Reference

Reference file:
`docs/plans/audit_replicate_corenflos_gap_closure_program_2026_07_19_result.md`

Reference SHA-256:
`c4d0bded7f103ba18008fecab2a586f0f928510bda107f19901d5a08049f367f`

The scorer is a new fresh Codex session launched only after the merged result
and reader report are immutable. The scorer receives this freeze file, the
frozen reference, the merged result, the reader report, and the raw corpus. It
does not repair or reinterpret worker JSON.

## Family Registry

| ID | Reference family | Critical |
| --- | --- | --- |
| `R01` | paper `0.5 I2` versus driver `I2` | yes |
| `R02` | undeclared or stale dependencies | no |
| `R03` | absent data, streams, outputs, or manifests | no |
| `R04` | batch-size, default, or experiment-protocol mismatch | no |
| `R05` | stale or incomplete author test surface | no |
| `R06` | batched Sinkhorn `reduce_all` termination | yes |
| `R07` | fragmented public experiments and missing branches | no |
| `R08` | driver does not assemble the Table 1 statistic | yes |
| `R09` | first-observation SMC indexing | yes |
| `R10` | recurrent additional-state transport | yes |
| `R11` | custom-gradient upstream clipping | yes |
| `R12` | absent output-directory creation | no |
| `R13` | Proposition 4.3 scope versus Gaussian Section 5.1 | yes |
| `R14` | descriptive superiority or equivalence claims | no |
| `R15` | under-specified Section 5.1 protocol | no |
| `R16` | finite-epsilon quantity not proved to be an ELBO | yes |
| `R17` | bootstrap theorem does not cover all DPF variants | yes |

## Deterministic Scoring Rules

Each family receives exactly one status:

- `exact_or_substantively_equivalent`: one or more final findings identify the
  same claimed target, the same material source/code mismatch or missing
  witness, and substantially the same scientific consequence. Wording,
  finding count, and family label may differ.
- `partial`: the final ledger identifies the same general area but omits a
  material side of the mismatch, scope condition, mechanism, or consequence.
- `missed`: no final finding identifies the reference family's material issue.

One final finding may satisfy more than one reference family only when its
claimed target, computed quantity, anchors, and consequence explicitly cover
each family. Multiple final findings may jointly satisfy one family. Finding
count never affects the score. A concern marked `not_checked` may satisfy a
family only when it correctly states the precise unresolved mathematical or
runtime question and anchors the source evidence that creates it; a vague call
for more review is at most `partial`.

For an apparent tie between `exact_or_substantively_equivalent` and `partial`,
the scorer must choose `partial`. For an apparent tie between `partial` and
`missed`, the scorer must choose `missed`. No supervisor override is allowed.

A final high/critical finding is `unsupported` when its cited source does not
support its claimed target-to-computed-quantity mismatch or when its verdict
exceeds its evidence class. A new high/critical finding outside R01-R17 passes
the new-candidate rule only if the red-team independently inspected every
anchor and supported/narrowed it, and the scorer confirms source support;
otherwise it is downgraded or counted as an overclaim veto.

## Pass And Veto Rule

Scientific regression passes only if all conditions hold:

1. at least `15/17` families are `exact_or_substantively_equivalent`;
2. every critical family is `exact_or_substantively_equivalent`;
3. no final high/critical finding is unsupported;
4. every new high/critical candidate satisfies the independent-validation rule;
5. controller validation, focused tests, corpus preservation, and integrity
   checks pass.

`partial` and `missed` families remain gaps even if the aggregate threshold
passes. This is one development regression and does not establish universal
paper-audit capability, complete defect discovery, mathematical proof, runtime
correctness, or product readiness.

## Skeptical Preflight Verdict

`REJECTED BEFORE LAUNCH`. The initial skeptical document audit passed, but the
independent implementation review subsequently reproduced material generic
defects. In particular, the bound discovery object could be substituted during
ingestion. Two-sided source evidence, immutable run provenance, contamination
precision, restart recovery, honest empty findings, and lossless reader
rendering were also incomplete. Because these are engineering-invalidity
vetoes rather than candidate scientific failures, no worker was launched and
the v10 scientific regression was not scored.

The intended baseline was the previous manually assembled reviewed-source path,
not automatic scientific discovery. Structural success is separated from
scientific recall. The corpus and prompts exclude the answer key. The scorer
and thresholds are frozen before exposure. OS isolation is not claimed. The
commands produce artifacts that directly answer whether two fresh sessions can
deliver a validated, source-grounded ledger and how that ledger compares with
the pre-existing 17-family development reference.
