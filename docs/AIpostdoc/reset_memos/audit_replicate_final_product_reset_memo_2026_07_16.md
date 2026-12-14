# Audit-Replicate Final Product Reset Memo

Date: 2026-07-16

## Restart State

The final-product master program is complete:

```text
FINAL_CONTROLLER_COMPLETE_AGUIAR_SCIENCE_PARTIAL_WITH_TRUE_BLOCKERS
```

Canonical program:
`docs/plans/audit_replicate_final_product_program_2026_07_16.md`.

Final phase results:

- `results/P5_result.md`: fresh HP end-to-end controller proof;
- `results/P6_result.md`: Aguiar source closure and true blockers;
- `results/P7_result.md`: final tests, wheel proof, and requirement audit.

## Product

The supported command is:

```bash
dynaremcp audit-replicate run \
  --paper <paper.json> \
  --corpus <corpus-directory> \
  --out <new-output-directory>
```

Use `status`, `validate`, `resume`, and `report` on the output directory. The
operating guide is
`docs/AIpostdoc/audit_replicate_controller/final_product_usage.md`.

The generic core is under `src/dynaremcp/audit/`; `audit_replicate.py` remains
a small compatibility facade and the decomposed legacy implementation remains
under `src/dynaremcp/audit/legacy/`.

## Accepted Evidence

- all nine controller gap rows are closed;
- HP v3: 9 stages, 22 artifacts, one runtime across pause/resume, 17 checks,
  outcome `partial_replication`;
- default-environment Audit-Replicate tests: 557 passed;
- current wheel SHA-256:
  `113cf39686175109f2410af7a330b4b2f4e58b1315583f866eb307b0727514e5`;
- extracted-wheel HP v4 run: accepted and closed, 9/9 stages;
- lane mission validator: accepted before final transition and required again
  after it.

## Aguiar Scientific Frontier

Terminal rows:

- closed: complete 160-cell printed Table 5 target capture;
- closed: specification-1 author-path `Gbar=1.006` provenance;
- true blocked: exact delta-method standard-error regeneration;
- true blocked: byte-identical historical author runtime;
- true blocked: empirical data/GMM replication;
- true blocked: causal explanation of the two unmatched cells.

The archived author HP operator leaves the same two cells unmatched on the
accepted decision rule, so filter approximation alone is ruled out. See
`table5_remaining_gap_evidence_ledger.md` for overturning evidence.

## Shared Worktree Boundary

Do not touch `docs/AIpostdoc/mission_control_state.json` or the concurrent
industry/AIpostdoc lane. This final program did not commit or push. The
worktree remains dirty and contains unrelated concurrent changes that must be
preserved.

## Future Action

There is no automatic successor. Start a new scoped plan only for:

- applying the controller to another scientifically prepared corpus;
- repairing a concrete observed workflow/adapter failure;
- recovering a named Aguiar blocker artifact;
- publication/release/commit/push after explicit human authorization.

Do not restart the historical Born-Pfeifer or Aguiar runtime directories, and
do not relabel the HP proof as universal replication capability.
