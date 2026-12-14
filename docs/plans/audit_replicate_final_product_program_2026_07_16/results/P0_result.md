# P0 Result: Baseline And Architecture

Date: 2026-07-16  
Status: `PASS_WITH_REVIEW_PENDING`

## Decision

Extend the compact event/artifact core with a versioned, manifest-driven
research recipe and production scientific adapters. Preserve paper-specific
equations, transformations, candidate definitions, targets, and runtime/no-run
instructions in the recipe; keep orchestration, provenance, execution policy,
veto evaluation, candidate ranking, restart, and report/package assembly
target-neutral.

The HP filtering paper is accepted as the development unseen-paper candidate,
subject to the P4 source-sufficiency gate. It has a durable primary PDF and
targeted citation-reading evidence but no Audit-Replicate case plugin, run, or
completed report package. The prior Hansen work is disclosed context, not an
input completed HP reconstruction.

## Gap Feasibility

| Gap group | Feasibility verdict |
| --- | --- |
| nine controller gaps | technically closeable under P1-P5 and P7 |
| complete printed Aguiar Table 5 | evidence-contingent |
| delta-method standard errors | evidence-contingent; likely true blocked without covariance/convention source |
| specification-1 `mu_g` provenance | evidence-contingent |
| historical author-runtime identity | evidence-contingent |
| empirical data/GMM replication | evidence- and authority-contingent |
| two nonmatching cells | investigable; definitive explanation not guaranteed |

## Architecture Findings

- `AuditRunStore` already provides event/state replay, locking, content-addressed
  artifacts, and non-idempotent invocation boundaries.
- `AuditWorkflow` is target-neutral but its request context carries only a case
  plugin ID; manifest recipes need a snapshotted config identity.
- `service.py` always rehydrates through the static case registry; it needs a
  manifest-plugin route.
- existing adapter protocols are adequate interfaces but production adapters
  are reviewed-evidence readers only.
- reporting hard-codes reviewed-evidence numerical language and needs evidence-
  class-aware ledgers plus reader/package artifacts.
- no core replacement is justified; additive modules and bounded changes to
  service/workflow/reporting are the lowest-risk route.

## Skeptical Audit

The strongest false-positive risk is a recipe that embeds completed answers.
P2-P5 prevent this by requiring source artifacts, method/candidate definitions,
an executable or precise no-run route, independently declared targets/vetoes,
fresh stage outputs, and an unseen-paper run. Test counts and stage counts stay
explanatory.

The HP PDF appears image-based in the relevant window, so P4 must use page
image inspection/OCR or a precise access record rather than treating empty
`pdftotext` output as source inspection.

## Review State

A bounded Claude Opus max-effort read-only review was launched from
`docs/reviews/audit_replicate_final_product_architecture_review_bundle_2026_07_16.md`.
It had not returned a verdict at phase close. This is recorded as
`review_pending`; local evidence, not reviewer silence, carries the phase gate.
Any later material finding will enter the focused repair loop before the
affected architecture is promoted.

## Decision Table

| Field | Result |
| --- | --- |
| Decision | accept manifest-driven recipe architecture and proceed to P1 |
| Primary criterion | passed: every controller gap has a feasible behavioral closure path |
| Veto status | passed locally; no replay-as-fresh, generic-math, or unsafe-runtime architecture accepted |
| Main uncertainty | HP source page extraction and reviewer verdict pending |
| Next action | fix default test isolation and narrow Milestone 14 clean-checkout claim surface |
| Not concluded | any gap closed, final controller complete, HP science validated, Aguiar evidence recovered |

## Run Manifest

- Git baseline: current dirty working tree at `9e26921a...` plus Audit-Replicate
  candidates;
- environment: Python 3.11, no GPU/runtime/model process;
- inspected artifacts: core source/tests, prior programs/results, mission gap
  ledger, HP source inventory, visible-runbook template;
- network/install/publication/commit/push: none;
- other lane: not edited.

## Handoff

P1 entry conditions pass. The architecture review remains pending and cannot
authorize or block routine local P1 engineering work.
