# DCM-DATA-OBC-HELPER-CONTRACT-V2

Status: `documented_candidate_model_pending_claude_review`
Source operation: OP-149
Target chapter: Data, measurement, and OBC/runtime

## Scope

This candidate documents a diagnostic data/OBC helper contract, not a production likelihood object.

## Inventory

- YAML observation rows;
- helper equations `dy`, `dc`, `di`, `dw`, `excessreturnkb`;
- YAML constraint block `r=rn`;
- policy feedback rows involving `r-rn`.

## Assumptions

- helper expansion is documentation/design only;
- lead observables require solved-model semantics before production use;
- OBC runtime semantics are blocked until inspected by an appropriate runtime/source tool.

## Known Blockers

- no implemented helper resolver;
- no solved-state manifest;
- no measurement covariance contract;
- no OBC runtime inspector output;
- no reference likelihood.

## `.mod` Disposition

No `.mod` promotion. This candidate supplies badge requirements and observation-contract claim
limits.

## Falsification Rule

Demote if an implemented helper resolver or runtime OBC inspector shows the documented dependency
classes or placeholder interpretation are wrong.
