# Audit-Replicate V39 Phase 03A Lock-Unification Review History

Date: 2026-07-12

Status: `R4_AGREE_TRANCHE1_ACCEPTED`

Evidence class: fresh internal Codex read-only fallback review. This is not
Claude-equivalent evidence.

## External Review Disposition

The approved bounded Claude review gate was attempted with the exact review
bundle. External-disclosure policy rejected it before process creation because
the bundle contains repository code, tests, and plans. No probe ran and no
repository content was sent. No workaround was attempted.

## Exact Reviewed Binding

The reviewer independently recomputed and matched the superseded five-file
aggregate:

```text
e946a5dcc5763a60f507accc1c261825e5c4c4a904c6fd437fcb38d05d9c4447
```

## Findings

### Material: Pre-Lock Dangling-Symlink Mutation

The three initializer paths called `_ensure_initialization_lock_parent` before
acquiring the frontier lock. That helper resolved a dangling output symlink
and created the missing target parent before `_frontier_mutation_lock`
rejected the symlink. A blocked initialization therefore mutated the
filesystem before lock acquisition.

Repair on the successor candidate: `_ensure_initialization_lock_parent` now
rejects a final-path symlink before resolving or creating its target parent,
and a regression proves neither the target parent nor lock sidecar appears.

### Material: Static Inventory Blind Spots

The R1 AST gate recognized only five named helper calls with literal direct
targets. It could miss `Path.write_*`, replacement/unlink primitives,
attribute or aliased calls, and variable-bound authority paths.

Repair on the successor candidate:

- a runtime guard requires the exact resolved run lock before either write
  primitive can target any of the 12 bound authority filenames;
- nested/re-entrant frontier lock acquisition fails closed;
- negative tests prove no-lock and wrong-run-lock authority writes fail before
  file creation;
- the AST gate inventories every public controller mutator, every direct
  filesystem mutation form, direct `open`, and mutation aliases/imports;
- the full focused suite runs under the runtime guard to expose missed current
  writers.

## R1 Boundary

R1 returned `REVISE`. The old aggregate did not and cannot unlock quarantine
implementation. A fresh exact-binding R2 review is required.

VERDICT: REVISE

## R2 Review

### Exact Reviewed Binding

The reviewer independently recomputed and matched:

```text
5d9054b8803c6b766cfb06480a291cb60e793dc6a15aca497ef1317850eb1620
```

The reviewer also matched the then-immutable R1-only record:

```text
2ec0ed0a53d29902a75997a3a3324054be565ac3a841fd9aafa464785c4d0f89
```

### Closed R1 Finding

Dangling output symlinks are rejected before resolution or parent creation.
The focused regression proves no target parent or lock sidecar is created.

### Material: Parent Lock Authorized Nested Child Run

The R2 runtime guard accepted any authority filename below the held run root.
A lock for `parent_run` could therefore authorize
`parent_run/child_run/controller_state.json`, even though the child run has a
different sibling lock.

Repair on the successor candidate: authority writes are permitted only at the
12 exact root authority paths or the explicitly enumerated transition and
migration transaction backup/staging paths. A regression proves a parent-run
lock cannot authorize a nested child-run write and the child lock can.

### Material: Static Mutation Inventory Remained Evasible

The R2 static gate omitted several plausible mechanisms including
`Path.open(...).write`, `io.open`, `os.fdopen`, copy/link/truncate routes, and
dynamic/callback aliasing. The public-mutator scan still depended on five
named project helpers.

Repair on the successor candidate:

- the sensitive-call scanner inventories every `os`, `shutil`, `tempfile`,
  path/open/write/copy/link/truncate/rename-like, and dynamic-dispatch call;
- exact module imports, callable-parameter invocation, and mutation aliases
  are closed;
- the complete module semantic AST has an exact SHA-256 promotion veto;
- the runtime exact-relative-path guard remains the enforcement layer even if
  a static spelling were missed.

### R2 Boundary

R2 returned `REVISE`. Aggregate `5d9054b8...` did not and cannot unlock
quarantine implementation. A fresh exact-binding R3 review is required.

VERDICT: REVISE

## R3 Review

### Exact Reviewed Binding

The reviewer independently recomputed and matched:

```text
f86ea0171b9d301952a7807b98669f4061de85d53875c3abd971f1461ce384bf
```

The reviewer also matched the consolidated R1/R2 record:

```text
4e1355e48327e884dfe39483958af5e353b302b7c79f5f9728800707c2b3034a
```

### Closed Prior Findings

The reviewer confirmed the dangling-output-symlink, ordinary nested-child-run,
sensitive-call, import, alias, callable-parameter, and semantic-AST findings
were closed on the R3 candidate.

### Material: Final-Component Symlink Bypassed Exact Relative Path

The runtime guard resolved the complete target path before deriving its
relative path. Under a parent-run lock, a nested child authority symlink such
as `child_run/controller_state.json -> ../controller_state.json` therefore
resolved to the allowed parent-root authority path. The atomic replacement
would then replace the child symlink without holding the child-run lock.

Repair on the successor candidate:

- the guard rejects a symlinked final authority component before authorization;
- authorization is derived from the normalized absolute lexical path rather
  than the fully resolved target;
- the resolved parent plus lexical filename must equal that lexical path,
  rejecting symlinked parent aliases;
- a regression proves the parent-run lock cannot replace a nested child
  authority symlink and the parent authority bytes remain unchanged.

### R3 Boundary

R3 returned `REVISE`. Aggregate `f86ea017...` did not and cannot unlock
quarantine implementation. A fresh exact-binding R4 review is required.

VERDICT: REVISE

## R4 Review

### Exact Reviewed Binding

The reviewer independently recomputed and matched:

```text
76ebf64ae1dc32c94d1cfa476eb9e724f414d8fbf92a49dd45b6e7cbe63d739e
```

The reviewer also matched the consolidated R1/R2/R3 history:

```text
be911e3416c7a40810fdf22b98e8fac2d55a399d8188a1bb0ea77efac870efa4
```

### Findings

No material findings.

The reviewer confirmed all five prior blockers are closed: dangling output
symlinks fail before mutation; authority writes require one exact matching
lock and allowed lexical relative path; parent-lock/nested-child paths fail;
final-component and parent-path symlink aliases fail; and sensitive calls,
imports, aliases, callable parameters, public mutators, and the complete
semantic AST remain exact-inventoried.

### R4 Boundary

This verdict accepts only Tranche 1 lock unification. It does not review
quarantine implementation, worker behavior, Phase 3B, product readiness, or
scientific validity.

VERDICT: AGREE
