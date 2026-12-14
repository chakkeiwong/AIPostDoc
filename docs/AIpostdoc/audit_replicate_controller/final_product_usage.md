# Audit-Replicate Final Product Usage

Status: `IMPLEMENTATION_COMPLETE_COMMIT_REPRODUCIBILITY_PENDING`

## Run A Paper Corpus

Prepare a paper metadata JSON file and a corpus directory containing an
`audit_research_recipe.v2` `audit_recipe.json` plus the recipe-declared
sources, foundation notes, candidates, code, checks, and report contract. Then
run:

```bash
aipostdoc audit-replicate run \
  --paper <paper.json> \
  --corpus <corpus-directory> \
  --out <new-output-directory>
```

`--out` must not exist and must be outside the corpus. A command-mode recipe
is CPU-only, uses a declared timeout and outputs, and cannot contain an
arbitrary shell string. The controller snapshots the inputs, validates source
hashes, owns the nine workflow transitions, records artifacts and vetoes,
ranks declared candidates, and emits the reader report and close package.
The recipe cannot declare `completion_outcome`; the controller derives the
outcome from runtime status, primary checks, same-object evidence and checks,
and vetoes. All thirteen mission gates, evidence-contract bindings, package
replay metadata, and the package environment contract are required by v2.

Historical `audit_research_recipe.v1` snapshots remain historical evidence but
are intentionally rejected with `research_recipe_v1_historical_migration_required`.
Migrate a live corpus by removing its declared outcome and adding the v2
primary/same-object check bindings, thirteen gate rows, required artifact-role
contract, replay contract, structured scientific sidecars, and package
environment contract. Do not rewrite a completed historical run in place.

## Review And Compile An L2 Draft

Create a non-executable L2 navigation and inventory bundle:

```bash
aipostdoc audit-replicate draft \
  --paper <paper.json> \
  --corpus <corpus-directory> \
  --out <new-draft-directory>
```

An externally independent source-specific reviewer should then author an
`audit_scientific_review.v1` JSON object. The review binds every L2 artifact,
records checked source locations, findings, limitations, repairs, nonclaims,
and a complete recipe-v2 decision payload. Validate and compile it with:

```bash
aipostdoc audit-replicate review-validate \
  --draft <draft-directory> \
  --review <review.json> \
  --corpus <corpus-directory>

aipostdoc audit-replicate compile-reviewed \
  --draft <draft-directory> \
  --review <review.json> \
  --corpus <corpus-directory> \
  --out <new-candidate-directory>
```

The validator checks that reviewer and producer identities are distinct and
that independence is declared. It cannot prove actual organizational or
cognitive independence; that remains external pilot evidence.

Compilation is static. It preserves the complete L2 bundle and review, checks
the unchanged corpus inventory, and produces a
`reviewed_recipe_candidate_L3_unproven`. It does not run code or establish L3.

A no-run reviewed candidate can enter the existing workflow directly:

```bash
aipostdoc audit-replicate run-reviewed \
  --paper <paper.json> \
  --corpus <corpus-directory> \
  --candidate <candidate-directory> \
  --out <new-output-directory>
```

A command-mode reviewed candidate fails closed unless the operator explicitly
adds `--allow-command-runtime`. That flag authorizes only the declared local
CPU command in that reviewed recipe; it does not authorize new model authoring,
network, GPU, publication, or claim promotion.

Reviewed-candidate repair uses the same candidate and runtime flags on
`audit-replicate repair`. The parent remains immutable, and the child binds the
parent, L2 bundle, review, compiler record, corpus, recipe, and operator opt-in.

For a controlled restart test or operational pause after the non-idempotent
runtime result is durably committed:

```bash
aipostdoc audit-replicate run \
  --paper <paper.json> \
  --corpus <corpus-directory> \
  --out <new-output-directory> \
  --stop-after execution_ready

aipostdoc audit-replicate resume <output-directory>
```

A closed `true_blocked_with_reconstruction` manifest run can seed a fresh,
linked repair attempt without mutating the parent:

```bash
aipostdoc audit-replicate repair <parent-output-directory> \
  --paper <paper.json> \
  --corpus <repaired-corpus-directory> \
  --out <new-output-directory> \
  --reason <specific-repair-reason>
```

Inspect or revalidate a run with:

```bash
aipostdoc audit-replicate status <output-directory>
aipostdoc audit-replicate validate <output-directory>
aipostdoc audit-replicate report <output-directory>
```

## Output Contract

A closed run contains immutable input snapshots, `manifest.json`,
`state.json`, `events.jsonl`, `artifacts.jsonl`, evidence copies, stage
workspace artifacts, `report/run_report.json`, a reader-facing Markdown/PDF,
copied `report/code_package/` files, code-package replay validation, mission-gate
coverage, automated structural readback, `report/final_integrity.json`, and
`report/close_record.md`. Final report-tree hashes are bound to state and the
event log. A successful command-mode package replay must reproduce the
accepted runtime output paths with byte-identical SHA-256 values.

The supported outcome vocabulary distinguishes exact replication, partial
replication, best reconstruction, and true blocker with reconstruction.
Numerical checks can veto a result; command completion alone cannot promote a
scientific claim. A failed runtime, failed veto, or no-run route still proceeds
to ranking, best reconstruction, blocker certificate, report, and close.

`reviewer_readback_result.json` is an automated structural/readability check.
It is not independent scientific review and cannot certify mathematical or
scientific correctness.

## Demonstrated Scope

The fresh Hodrick-Prescott 1981 v2 corpus completed all nine stages from ordinary
paper/corpus inputs, survived pause/resume without duplicate runtime, applied
17 frozen checks, ranked two candidates, and closed as
controller-derived `partial_replication`. The copied package replays without
using the original corpus. The retained controller implementation and evidence
are clean-checkout reproducible at repair commit
`cf3daa280e114cc233945bfebb41330084a0eb3c`: all 587 Audit-Replicate tests and
both mission validators pass in a detached worktree.

The controller executes a source-grounded typed recipe. It does not claim to
invent a correct scientific recipe from arbitrary papers. A new paper may need
new source reading, derivation, local code, or a reusable adapter. When the
required evidence is unavailable, the correct endpoint is the strongest
defensible reconstruction plus a precise true-blocker record.

Milestone 19 adds bounded L3 evidence from two fresh source-specific pilots.
The Baxter-King command path closed as `partial_replication`; the
Grossman-Saffer no-run path closed as `true_blocked_with_reconstruction` and
durably recorded `process_count: 0`. Both used typed fresh-context same-provider
review because the provider-external Claude gate was unavailable. This closes
the literal reusable-controller gaps; it does not make an unreviewed draft
scientifically authoritative or establish cross-provider review portability.

## Nonclaims

- universal or arbitrary-paper exact replication;
- scientific truth or paper correctness;
- autonomous invention of paper mathematics;
- provider-external review portability from the same-provider P5 evidence;
- product, publication, or funding readiness;
- safe unsupervised operation outside validated local runs;
- independent scientific review from automated structural readback.

Canonical program and final evidence:

- `docs/plans/audit_replicate_final_product_program_2026_07_16.md`;
- `docs/plans/audit_replicate_final_product_program_2026_07_16/results/P5_result.md`;
- `docs/plans/audit_replicate_final_product_program_2026_07_16/results/P6_result.md`;
- `docs/plans/audit_replicate_final_product_program_2026_07_16/results/P7_result.md`;
- `docs/plans/audit_replicate_milestone17_scientific_contract_repair_2026_07_16.md`.
- `docs/plans/audit_replicate_milestone19_reviewed_recipe_l3_closure_2026_07_17_result.md`.
