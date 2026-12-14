# Audit-Replicate Generic Scientific Engine Reset Memo

Date: 2026-07-23
Lane: `audit_replicate_controller` only
Milestone: `arc_milestone_20_generic_scientific_audit_engine`
Phase: `milestone20_p10b_generic_discovery_repair_after_development_failure`

## Mission

The lane turns a paper and its public or package-local evidence into the
strongest defensible forensic replication package:

```text
exact replication where evidence permits;
otherwise best available scientific reconstruction plus a true-blocker certificate.
```

The generic engine frontier is the paper-neutral scientific middle between a
raw paper/code corpus and the existing reviewed-recipe runtime:

```text
normalized corpus -> paper/code graphs -> evidence obligations
-> orthogonal specialist review -> adjudicated findings
-> reviewed recipe -> existing runtime, reconstruction, and report path
```

## Accepted Evidence

The engineering implementation and its local checks are accepted:

- full Audit-Replicate suite: `679 passed`;
- latest focused repaired suite: `46 passed` before the full-suite run;
- mission-control validation: accepted with zero errors;
- `git diff --check`: passed;
- `python3 -m compileall -q src/dynaremcp/audit`: passed;
- production scan found no Corenflos, FilterFlow, or Table-4 identifiers in
  the repaired generic production modules.

The v3 specialist packets and adjudication are structurally valid, but only
eight of 103 selected obligations were source-supported. The remaining 95
selected rows are unresolved or conflicted, and 335 additional rows remain
deferred and explicitly uncleared.

## Development Veto

The fresh paper-neutral v3 development run was valid but failed the unchanged
promotion screen:

```text
exact or substantively equivalent: 0 / 17
partial:                            1 / 17
missed:                            16 / 17
critical_not_exact:                 9
mapped_candidates:                  1 / 8
unmatched_candidates:               7 / 8
```

The result rejects the current candidate engine, not the corpus, harness,
scientific direction, or existing reviewed-recipe runtime. The observed
generic defects are insufficient candidate discovery and evaluation mapping:
shallow paper-to-code nomination, no complete first-class route for code-only
scientific risks, and queue coverage that can defer material mismatch classes.
Morphological normalization and category-balanced selection did not solve the
underlying coverage problem.

Immutable v3 evidence:

| Artifact | SHA-256 |
| --- | --- |
| adjudication | `cec2b104dbb851e769da8dac87889ce55cb906491a38777e670a51106c27fa1e` |
| projected candidate | `5203eba5aa972e49310f08189dfaa96982b1dcef7ddf87ce6f91c098819f952e` |
| development score | `caae9839797d74f98286862cd4c8a0afaa682b51b15935352b73b68f0979f6cf` |

## Restart Frontier

Restart from the unchanged frozen development reference and diagnose candidate
discovery and candidate-to-reference mapping coverage. The next development
version must remain paper-neutral, versioned, and auditable. It must expose
candidate families for covariance identity, batched termination, output
assembly, first-observation indexing, state transport, scope, uncertainty,
finite-epsilon objective status, and variant coverage before any validation or
held-out run is considered.

The governing program and result ledger are:

- `docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22.md`;
- `docs/plans/audit_replicate_generic_scientific_audit_engine_master_program_2026_07_22_result.md`;
- `docs/AIpostdoc/audit_replicate_controller/mission_control.md`;
- `docs/AIpostdoc/audit_replicate_controller/state.json`.

The previous ephemeral preparation directories under `/tmp` are diagnostic
inputs, not repository evidence. A restart must create a fresh versioned
development directory and record its manifest, command, environment, source
hashes, specialist packet hashes, adjudication hash, projected candidate hash,
score hash, and stop decision.

## Boundaries

Do not relabel the v3 development failure as validation or held-out evidence.
Do not begin validation, held-out evaluation, runtime execution, publication,
claim/default/product promotion, provider-external review, or destructive
cleanup from this memo. Do not add paper-specific identifiers or detectors to
generic production logic. The existing reviewed-recipe path remains the only
accepted execution authority.

## Repository Reset

This reset preserves all existing source, tests, plans, mission-control files,
result ledgers, references, scores, reader-facing artifacts, and test fixtures.
Generated files that support claims, validation, reproducibility, or restart
are tracked. Reproducible compiler, cache, runtime, and temporary worker
outputs are ignored by the repository rules. No artifact was deleted or
rewritten as part of the reset.

The next agent should inspect the live mission-control files and validate them
before taking any new action. The safe first action is the paper-neutral
diagnosis described above, not a validation run.
