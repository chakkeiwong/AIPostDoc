# Generic Blind Review v2 Unseen Ramey Evaluation Result

Date: 2026-07-22  
Plan: `docs/plans/audit_replicate_generic_blind_review_v2_unseen_ramey_evaluation_2026_07_21.md`  
Lane: `audit_replicate_controller` only  
Decision: `engineering_pass_source_audit_complete_with_limits`

## Direct Result

The v2 mechanism-level blind-review workflow completed on the unseen Ramey
2011 source package. Discovery inspected all 7 declared files, all 12 families,
and all 39 mechanisms, producing 5 findings. A distinct fresh red-team session
inspected the same 7 files, repeated all 39 mechanism rows, supported all 5
discovery findings, and added 2 source-grounded findings. The controller merged
7 final findings and validated the result twice.

This demonstrates a successful source-review delivery path on one unseen paper
package. It does not establish complete defect discovery, exact replication,
runtime correctness, or universal capability. No author code was executed.

## Frozen Run Manifest

| Artifact | SHA-256 |
| --- | --- |
| corpus inventory | `1d96af80e829b708ed2a7479886c96c4fc7d10c22a51bc5760f1bd75e4806247` |
| discovery request | `d6f3902bc620ce9341bb695abe48d6831ef68fd511d9ffb9fedd18b3c906d7fa` |
| discovery result | `a0cb0f4696e9a1a9489994b5436f8c56199933781d2a296621b5225a9e5cc466` |
| bound red-team request | `a65011d7f0169b938d0eeaeca4063ee5ee21d18a757a4c41d9e974f89f12b2c9` |
| red-team result | `594aba6f4945e25bb696beb5249d16c17590541dffa9ebf2821378b31a19f324` |
| merged result | `07357d3baeb8efaafc5365a52822021d369d91abc32e56e0a15f3e02887d5945` |
| reader report | `408c34d4d4efac898ea9c483d5a532f7fa8314275d8e3585f5ba24118140cee2` |
| integrity manifest | `a6568eb6f1c452cf5c4e132c113428cdcec850838eb43d8d5570b2f8ea215e9` |
| run manifest | `26dd7b0220179870917f9e7a52cb93a864b5083aa877525b49850404a681ae7b` |

The raw corpus is `/tmp/ramey2011_blind_v2_raw`; the run is
`/tmp/ramey2011_blind_v2_run`. Both are ephemeral evaluation artifacts and
were not copied into the repository.

## Finding Summary

| ID | Severity | Evidence | Verdict |
| --- | --- | --- | --- |
| `RAMEY-V2-DISC-001` | high | source_proven | wrong relative to stated target |
| `RAMEY-V2-DISC-002` | high | source_proven | wrong relative to stated target |
| `RAMEY-V2-DISC-003` | medium | source_gap | unsupported |
| `RAMEY-V2-DISC-004` | medium | source_gap | unsupported |
| `RAMEY-V2-DISC-005` | medium | source_gap | unsupported |
| `RAMEY-V2-RED-001` | high | source_proven | wrong relative to stated target |
| `RAMEY-V2-RED-002` | medium | source_gap | unsupported |

The discovery/red-team records preserve target anchors, computed/source-gap
anchors, mechanism IDs, consequences, discriminating checks, and nonclaim
boundaries. The red-team made exactly one disposition per discovery finding;
none were rejected or silently dropped.

## Decision Table

| Decision | Primary criterion | Veto status | Next justified action | Not concluded |
| --- | --- | --- | --- | --- |
| v2 engineering contract | complete mechanism rows, source receipts, deterministic merge, integrity | passed | preserve v2 as the current generic source-review baseline | complete defect discovery |
| Ramey source audit | 7 source-anchored final findings independently challenged | no unsupported high/critical finding identified in red-team record | bounded technical follow-up if a runtime/data question becomes material | paper error certainty, exact replication |
| scientific generalization | no frozen answer key or independent reference ledger | not evaluated | use another explicitly scoped unseen paper before any capability claim | universal audit capability |

## Inference Status

| Evidence class | Status |
| --- | --- |
| hard veto screen | controller and source-boundary checks passed; author-code execution was not performed |
| statistically supported ranking | none; no stochastic comparison or re-estimation was run |
| descriptive-only evidence | 7 findings, 39 mechanism rows, and one successful unseen-paper run |
| default readiness | not established |
| next evidence needed | independent reference-based scoring or multiple predeclared unseen-paper evaluations, plus runtime witnesses where claims require them |

## Worker And Environment Limits

- Discovery and red-team were distinct fresh internal Codex sessions.
- Blindness is manifest-scoped; OS hostile-worker isolation was not enforced or
  claimed.
- The direct Codex CLI probe failed before inspection because its configured API
  key was invalid; it is recorded as a route failure, not scientific evidence.
- An independent read-only scorer subsequently checked the frozen corpus,
  merged result, and reader report. It returned `PASS_WITH_LIMITS`: all 7
  findings had valid source anchors and mechanism IDs, with no unsupported
  high/critical claim. This is an independent engineering/source-support
  check, not a recall score or completeness claim.
- No network retrieval, package installation, GPU use, author-code execution,
  source mutation, publication, commit, push, or destructive action occurred.

## Checks

| Check | Result |
| --- | --- |
| controller validation | accepted twice |
| affected tests | `81 passed` |
| Python compilation | passed |
| Audit-Replicate mission validator | accepted |
| `git diff --check` | passed |
| raw corpus preservation | unchanged during review |

## Post-Run Red Team

The strongest alternative explanation is that both workers were influenced by
the same broad mechanism prompt and therefore could share omissions. The
distinct red-team session and source receipts reduce but do not eliminate that
risk. Because no frozen answer key exists, this result cannot quantify recall.
The appropriate next step is another predeclared unseen evaluation or a
reference-scored benchmark, not a claim of universal audit capability.
