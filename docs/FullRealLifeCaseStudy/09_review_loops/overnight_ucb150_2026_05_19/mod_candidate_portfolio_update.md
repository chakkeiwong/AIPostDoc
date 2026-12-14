# Diagnostic `.mod` Candidate Portfolio Update: UCB150

Date: 2026-05-19
Target class: `mod_candidate_promotion`

## Inventory

```text
branch_reports: 17
diagnostic_candidate_mod_files: 14
implementation_ready_mod_files: 0
```

## Badge Updates

| Badge | UCB150 status | Evidence | Claim limit |
| --- | --- | --- | --- |
| parse | `pass_static` for lead broad candidate | `CH_DYN_SS_01/artifact_packet.md#DYN-T03` | static source parsing only |
| count | `pass_static` for `bgs-branch-iter07-b` | `#DYN-T04` | source parity, not closure proof |
| timing | `pass_static` for `bgs-branch-iter07-b` | `#DYN-T05` | static timing only |
| residual | `partial_static` | `#DYN-T06` | zero-placeholder smoke, two unsupported equations |
| steady_state | `blocked` | `#DYN-T08` | no admitted branch steady state |
| determinacy | `blocked_downstream` | `#DYN-T12` | cannot attempt before steady state |
| OBC_runtime | `blocked` | `#OBC-T22` | no runtime validation or typed inspector |
| data_contract | `blocked_child_open` | `#DATA-T22` | observable contract improved but state/covariance missing |
| likelihood_readiness | `blocked` | `#DYN-T15` | no solved state-space/reference likelihood |

## Candidate Ranking

| Candidate group | UCB150 rank | Reason |
| --- | --- | --- |
| `bgs-branch-iter07-b` | lead broad diagnostic | source parity and static timing, but blocked promotion badges |
| `bgs-branch-iter05-a` | reduced financial/QE microscope | useful mechanism slice, not full branch |
| `bgs-branch-iter03-a` | dominant banking microscope | aligns with C.75 minus and paper-bank-held C.77 world |
| `bgs-branch-iter06-*` and `iter07-*` | real-side frontier | useful for source mapping, not implementation readiness |
| `bgs-branch-iter09-obc-*` | semantic fixtures | OBC placeholder/product/max worlds, not full model candidates |

## Decision

No candidate is promoted to `implementation_ready_candidate`. No new `.mod` file is created in this
run because the selected Dynare/OBC nodes require badge evidence and runtime semantics, not more
branch proliferation.

