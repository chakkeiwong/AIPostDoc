# Same-Surface Evaluation Authorization Boundaries

Status:

```text
BOUNDARIES_FROZEN_NO_FRESH_EXECUTION
```

## Fresh HBP Same-Model Baseline Execution

Current state:

```text
not_authorized_in_this_packet
```

Reopen condition:

```text
explicit HBP baseline approval packet or equivalent exact authority that names the six HBP rows,
model/provider/surface, call budget, output root, capture validator, scoring artifacts, stop
conditions, disclosure/cost boundaries, and non-claims.
```

The existing HBP authorization packet is evidence of the required shape, not live approval by
itself. The frozen missing rows are:

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

## Fresh Supervised Runtime Execution

Current state:

```text
not_authorized_in_this_packet
```

Reopen condition:

```text
Authorize the supervised live-worker runtime integration request: permit exactly one PR-01 output-producing live-worker run through the existing wrap-worker-output and work-block-runtime-integration path, writing only the designated UTF-8 worker output file plus the supervisor-created completion sidecar inside the approved run directory, with no .mod/YAML/runtime/review-packet artifacts, no worker file writes outside that path, no criteria changes after output, and no product/benchmark/funding/scientific/live-loop claim until validation and close record are written.
```

## Packet Boundary

This packet freezes current evaluation state only. It does not authorize HBP baseline calls,
supervised runtime, model files, YAML files, runtime logs, review packets, or product/benchmark
claims.

## Non-Claims

- not product readiness
- not benchmark victory
- not heldout benchmark result
- not fresh same-model baseline performance
- not fresh supervised runtime authorization
- not scientific correctness
- not live-loop readiness
- not safe unsupervised autonomy
