# Audit-Replicate Grouped MathDev Anchor Restart Audit Result

Date: 2026-07-25
Lane: `audit_replicate_controller` only
Milestone: `arc_milestone_20_generic_scientific_audit_engine`
Decision: `engineering_repair_accepted_v5_scientific_result_invalid_fresh_v6_required`

## Outcome

The resumed Phase 10d implementation is coherent and passes its complete
focused engineering surface, including the repaired physical-source-coordinate
contract. The frozen grouped v5 scientific result is nevertheless invalid:
its packets were built before that repair and include
`04_text_extracts/corenflos21a_supplement_layout.txt:743`, while the bound file
has only 737 LF-delimited physical lines. Current engine validation rejects the
old v5 sidecar as `mathdev_sidecar_corpus_inventory_drift`.

The code repair and the old scientific output therefore have different
statuses:

```text
physical-line implementation: accepted
old grouped-v5 packets/reviews/score: historical diagnostic only, invalid
Phase 10e: not unlocked
next action: fresh absent grouped-v6 Phase 10d rerun
```

## Skeptical Audit

The restart audit checked for a stale baseline, proxy promotion, missing stop
conditions, hidden defaults, environment mismatch, and artifacts that would
not answer the scientific question.

- The adjudicated v3 aggregate (`0 exact / 1 partial / 16 missed`) remains the
  comparator. The old v5 score is not an accepted comparator.
- Nomination, supported-row, and mapped-candidate counts remain explanatory.
- Any out-of-bounds source anchor is an experiment-validity continuation veto,
  not a repairable envelope detail.
- Old results cannot be rebound because repaired graph and obligation
  identities differ.
- A fresh run must use two absent output paths and require byte-identical
  scientific artifacts before reviewers launch.
- The frozen reference, aliases, threshold, and production logic remain
  unchanged.

Verdict: `PASS_FOR_FRESH_V6_RERUN_AFTER_CONTROL_PLANE_CORRECTION`.

## Default And Assumption Audit

| Choice | Provenance/status | Failure mode | Early diagnostic |
| --- | --- | --- | --- |
| LF-delimited physical source rows | ordinary text-file coordinate contract; accepted repair | form feeds or CRLF shift reviewer anchors | LF, CRLF, trailing-newline, empty-file, and form-feed checks plus span bounds |
| Existing pinned MathDevMCP checkout | Phase 10c experimental dependency | checkout or imported module drift | sidecar commit, origin, module-hash, and inventory validation |
| Corenflos development corpus | exposed regression only | answer-key overfitting | production identifier scan; unchanged reference; validation remains blocked |
| Four packet-only roles | existing specialist substrate | missing ownership or incomplete group disposition | packet and result validators |
| Static source review | smallest authorized diagnostic | runtime effects inferred from syntax | require `runtime_required` or explicit source-only nonclaims |

No setting is promoted to a default by this rerun.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the grouped optional MathDev sidecar improve the generic adjudicated development result when every source anchor is physically valid? |
| Baseline | Adjudicated v3 aggregate: `0 exact / 1 partial / 16 missed`; old v5 is invalid historical evidence. |
| Primary engineering criterion | Two fresh run paths produce byte-identical source graph, paper graph, code graph, sidecar, obligations, and packets; all packet anchors are in bounds. |
| Scientific criterion | Unchanged frozen 17-family scorer over only source-supported adjudicated rows. |
| Promotion gate | At least 15/17 exact and every critical family exact. |
| Continuation veto | Out-of-bounds anchor, contaminated corpus, nondeterminism, invalid or incomplete result, adapter mutation, adjudication authority failure, or reference/scorer drift. |
| Explanatory only | Question/group counts, status counts, supported rows, mapped candidates, and unmatched candidates. |
| Not concluded | Runtime correctness, validation or held-out generalization, complete recall, arbitrary-paper capability, or product readiness. |

## Checks

| Check | Result |
| --- | --- |
| Focused Audit-Replicate suite | `69 passed in 2.48s` |
| Audit package compileall | passed |
| Audit-Replicate mission validator | accepted, zero errors |
| Repository mission validator | accepted, zero errors |
| `git diff --check` | passed |
| Generic production scan | no development-paper identifier, package identifier, frozen family ID, or known-answer phrase in the generic production surface |
| Old v5 engine validation | rejected with `scientific_engine_mathdev_invalid:mathdev_sidecar_corpus_inventory_drift` |
| Old v5 physical-anchor check | failed: cited line 743 exceeds physical line count 737 |

The accepted source hashes at audit time are:

| File | SHA-256 |
| --- | --- |
| `source_graph.py` | `999850ec066c253e834362e3e9c2420e2ad27a5f9aec81065224ce35c30a3561` |
| `scientific_graphs.py` | `87ce99aaafafac46d44dc5e38330e74ff50624942e05ec35419f52425d4d3c8c` |
| `mathdev_sidecar.py` | `df1c6ac931230900ac6ba2a0daccc9e2a3d3275abc8e9aa991c755724362b18b` |
| `evidence_obligations.py` | `4d9611d20a236656b639556e26b3f096122e2606849e85006c22c7d7ca191455` |
| `scientific_engine.py` | `4512a2acc69cbbd1908845a9ea7268224ab06c4fc663edaf4119e4d1b961dda8` |
| `specialist_review.py` | `6be051b301f2ec6aefe6b3c00d99a2539cb29e23b550079381f449fadb392a9e` |
| `adjudication.py` | `48b8a374006baf779079decca50149dad61a489a5c0cd46cb8f98a22b2fe8638` |

## Decision Table

| Decision field | Status |
| --- | --- |
| Primary criterion | engineering repair passes; old scientific execution invalid |
| Veto status | source-anchor validity veto fired for v5 |
| Main uncertainty | what fresh physically valid reviewers and the unchanged scorer will establish |
| Next justified action | prepare fresh absent grouped-v6 and repeat paths, validate all anchors, then launch four fresh packet-only reviews |
| Not concluded | v5 improvement, runtime correctness, validation, held-out generalization, or product capability |

## Restart Boundary

Fresh execution paths are:

```text
/tmp/corenflos21_fresh_blind_raw_corpus_v6_mathdev_grouped
/tmp/corenflos21_generic_scientific_engine_v6_mathdev_grouped
/tmp/corenflos21_generic_scientific_engine_v6_repeat_mathdev_grouped
/tmp/corenflos21_specialist_workers_v6_mathdev_grouped
```

The v4/v5 paths remain immutable historical diagnostics. No old packet or
review may be reused or rebound.
