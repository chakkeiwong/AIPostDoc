# Corenflos v2 Blind Gap Evaluation And Generic Repair Program

Date: 2026-07-22  
Lane: `audit_replicate_controller` only  
Status: `reviewed_execution_plan`

## Objective

Run a fresh post-repair blind audit of the Corenflos (2021) paper/code corpus
using the paper-neutral blind-review v2 mechanism contract. Freeze the source
manifest and worker requests before any scoring, obtain distinct fresh
discovery and red-team reviews, score the immutable result against the
pre-existing Corenflos reference only after the blind result is closed, record
the remaining generic omission gaps, and execute only target-neutral repairs.

This program must not add Corenflos identifiers, filenames, algorithms,
parameters, expected findings, BayesFilter results, or answer-key values to
production code or synthetic tests. It must not modify retrieved paper/code
sources or execute author code.

## Research Intent Ledger

| Field | Contract |
| --- | --- |
| Main question | Does the v2 mechanism-level contract improve the generic controller's blind source-review coverage on the previously failing Corenflos case? |
| Mechanism under test | Frozen manifest, 12 families, 39 paper-neutral mechanisms, distinct discovery/red-team passes, deterministic merge, and independent frozen-reference scoring. |
| Comparator | The pre-existing Corenflos v11 reference ledger, opened only by the scorer after merged-result closure. |
| Pass criterion | Controller and source-boundary checks pass; every high/critical final finding is source-supported; the frozen family score is recorded without changing the implementation after exposure. A score below the frozen threshold is a scientific regression failure, not a reason to patch paper-specific logic. |
| Promotion veto | Corpus or answer-key contamination, worker-session reuse, undeclared source reads, unsupported high/critical claims, malformed result requiring scientific rewriting, author-code execution, or source mutation. |
| Continuation veto | No fresh worker route, missing required artifact, or a decision requiring credentials, install, GPU, network retrieval, private data, publication, commit/push, or destructive action. |
| Repair trigger | A missed generic mechanism or schema/merge defect that can be reproduced without naming the paper in production behavior. |
| Nonclaims | No exact replication, runtime correctness, mathematical proof, complete defect discovery, recall generalization, paper-error certainty, empirical ranking, or product readiness. |

## Evidence Contract

The worker corpus is source-only: the paper, supplement, extracted text, and
public author-code package. Worker prompts expose only the frozen corpus
manifest. BayesFilter, prior reviews, the Corenflos reference ledger, and
repository plans are scorer-only evidence and remain unavailable to workers.

Required evidence:

1. Fresh absent run directory and hash-bound corpus inventory.
2. v2 discovery request and result with all 39 mechanisms accounted for.
3. Red-team request bound to the exact discovery result and a distinct session.
4. Deterministic merged result, integrity manifest, source diagnostics, and reader report.
5. Frozen-reference scorecard produced only after result closure.
6. Generic gap ledger, repair plan/result, and focused regression checks.

Coverage completion is an engineering accounting diagnostic, not evidence of
complete scientific recall. Source gaps remain `unsupported` or `not_checked`
and cannot be promoted to runtime claims.

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| Existing source-only corpus reused byte-for-byte | Prior frozen Corenflos corpus | Stale or contaminated inputs | Fresh copy hash and contamination preflight | reviewed baseline |
| Two distinct fresh worker sessions | v11 omission and v2 contract | Shared context repeats omissions | Distinct session receipts and no inherited transcript | required default |
| Mechanism score after blind closure | Frozen v11 evaluation contract | Answer-key leakage changes worker behavior | Scorer launch only after merged hashes freeze | required boundary |
| Generic repair only | Mission requirement | Paper-specific patch overfits | Token/AST scan and paper-neutral synthetic test | hard constraint |

## Skeptical Preflight Audit

`PASS WITH LIMITS`. The baseline is the post-repair v2 implementation, not the
old v11 output. The primary criterion is source-boundary integrity plus the
predeclared family score; mechanism-row count and finding count are
explanatory only. The plan separates worker validity from candidate scientific
failure, records source-only limits, and has no runtime or install requirement.
The old Corenflos reference is withheld until immutable result closure. A
failed score triggers a generic omission analysis and does not justify a
Corenflos-specific branch. The plan cannot establish universal capability from
one paper.

## Dependency-Ordered Phases

### P0: Freeze And Preflight

Create a fresh absent raw-corpus copy and fresh absent run directory; verify
the source manifest contains no prior reviews, answer key, BayesFilter output,
or repository plans. Run mission validation, focused blind-review tests, and
preflight contamination checks. Stop before worker launch on any contamination
or hash drift.

### P1: Fresh Discovery

Use one fresh context with only the discovery request and manifest. Require all
12 families and 39 mechanisms, source receipts, target/computed/consequence
fields, and explicit source-gap boundaries. Reject any outside-path anchor or
runtime claim.

### P2: Fresh Red-Team

After discovery validates, bind the exact discovery object and hash into the
red-team request. Use a distinct fresh context. Require one disposition per
discovery finding, independent mechanism omission search, and source-grounded
additions. Stop on session reuse or unresolved unsupported high/critical claims.

### P3: Merge And Close

Ingest both results without manual scientific rewriting. Validate the merged
ledger twice, verify all artifact hashes and source anchors, and render the
reader report. Freeze the run before scoring.

### P4: Blind Score And Gap Ledger

A separate read-only scorer receives the frozen plan, raw corpus, merged result,
reader report, and pre-existing reference only now. It assigns each reference
family exactly one status and records supported/narrowed/rejected/new findings.
No implementation changes are allowed during scoring. Write a result note
classifying each missed or partial family as a generic failure mechanism,
source gap, or unmeasured runtime question.

### P5: Generic Repair

For repairable generic failures, patch only paper-neutral contracts, prompts,
coverage/merge logic, diagnostics, or tests. Add a synthetic fixture that
demonstrates the failure class without Corenflos content. Do not repair the
result by editing worker JSON and do not add a paper-specific detector.

### P6: Verification And Close

Run focused and affected Audit-Replicate tests, Python compilation, diff check,
mission validation, and a paper-token scan over implementation/tests. Write a
repair result with the original blind score, repaired generic behavior, and
the exact next frontier. A second Corenflos evaluation requires a new plan and
fresh authority; this plan does not silently rerun workers after repair.

## Forbidden Claims And Actions

- No claim that v2 finds all Corenflos defects or works universally.
- No runtime, numerical, gradient, empirical, or author-environment claim from static review.
- No access to BayesFilter or the frozen reference by workers.
- No source mutation, install, broad network retrieval, GPU, publication, commit/push, or destructive action.
- No paper-specific production/test logic or expected-answer fixture.

## Exact Close Conditions

The evaluation closes only when the frozen manifest, two worker results, bound
request, merged result, integrity manifest, reader report, scorer scorecard,
and result note all exist and validate. The repair program closes only when
each repair is generic, focused checks pass, and residual gaps are explicitly
classified. Any failed scientific score remains a recorded result, not a
continuation veto.
