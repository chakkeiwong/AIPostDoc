# Audit-Replicate Academic Research Threat Model

Date: 2026-07-13

Status: `ACTIVE_ACADEMIC_RESEARCH_PROFILE`

## Purpose

This lane is currently a trusted academic workspace, not a multi-tenant
service. Its primary objective is defensible scientific reconstruction and
reproducibility. Security work is justified when it protects that objective or
an actual external boundary; it is deferred when it only hardens a hypothetical
product deployment.

## Actors And Trust Assumptions

- The repository owner is trusted.
- Codex and other local agents are fallible and may misunderstand evidence,
  overwrite files accidentally, or overstate results; they are not assumed to
  be malicious local attackers.
- Public papers, code, data, archives, and repositories are untrusted inputs
  until inspected. Retrieved code is evidence, not an oracle.
- Two repository lanes may work concurrently. File overlap and unexpected
  worktree changes are relevant operational risks.
- No arbitrary third-party worker output is allowed to execute commands or
  mutate scientific authority automatically.

These assumptions must be revisited before deployment as a shared service,
automatic execution of third-party output, or handling private data.

## Relevant Threats

The active controls prioritize:

1. wrong paper, baseline, equation, code branch, data vintage, or comparator;
2. hidden defaults and proxy metrics promoted to scientific conclusions;
3. irreproducible commands, environments, seeds, or artifacts;
4. accidental overwrite, cross-lane file collision, or destructive action;
5. uninspected public code performing unexpected actions;
6. exact-replication claims without same-object evidence;
7. negative results misclassified as evidence against the scientific idea;
8. publication, credential, private-data, cost, or external-disclosure boundary
   crossings without human authority.

## Deferred Product Threats

Absent an observed failure or a deployment change, the lane does not spend its
scientific budget on:

- malicious local users forging coherent repository history;
- cryptographic authorization chains for routine local edits;
- hostile hard-link, symlink, and crash-interleaving campaigns beyond ordinary
  safe file handling and tests;
- transaction protocols for local agent suggestions;
- rollback resistance beyond Git, retained source artifacts, and rerunnable
  scientific runs;
- five-round review convergence for ordinary local work;
- exact plan hashes as prerequisites for routine implementation.

The accepted V39 Phase 3A quarantine remains preserved historical engineering.
V39 Phase 3B is deferred product-hardening design, not the live scientific
frontier.

## Risk Tiers And Standing Authority

### Tier A: Routine Trusted-Local Work

Standing authority applies to repository-local reading, search, plans, notes,
tests, compilation, deterministic diagnostics, and scoped code edits that do
not cross another lane. These actions need one skeptical preflight for
non-trivial work, not per-command human authorization.

### Tier B: Bounded Scholarly And Scientific Work

Standing authority also applies to:

- bounded retrieval of public papers, appendices, metadata, small code files,
  readmes, and replication records;
- durable capture under the active corpus with URLs, retrieval dates, hashes,
  roles, and nonclaims;
- CPU-only compile, smoke, deterministic simulation, and focused numerical
  diagnostics over locally authored or already accepted runtime surfaces,
  expected to finish within 15 minutes per command;
- package-local copies or generated variants that leave retrieved originals
  unchanged;
- reader-facing scientific reports and code packages that remain local.

Before a consequential Tier B run, the phase plan must state the evidence
contract, exact comparator, veto diagnostics, defaults, command, environment,
artifact path, and stop conditions. Runtime success is not scientific success.

### Tier C: Explicit Human Decision Required

Fresh explicit authority remains required for:

- credentials, private or paywalled material, author contact, or private data;
- package installation or broad repository/download capture;
- first execution of newly retrieved or generated third-party model code when
  the live scientific plan classifies that launch as an untrusted-runtime
  boundary;
- paid model/API calls or external disclosure of workspace-derived content;
- GPU use, broad MCMC/posterior sampling, parameter sweeps, or commands expected
  to exceed 15 minutes;
- edits to retrieved source data or source model files rather than copies;
- publication, committee submission, product/default promotion, or final
  scientific-truth claims;
- commit, push, destructive operations, or material changes outside this lane.

## Review Policy

- Every non-trivial phase gets one skeptical preflight.
- Material scientific conclusions or non-trivial controller changes get one
  independent read-only review when available.
- Additional review rounds occur only for a concrete unresolved correctness or
  scientific defect. A round limit is not itself a scientific objective.
- Hashes bind retrieved inputs and consequential result artifacts when useful
  for reproduction. They do not serve as ritual execution permission for
  routine local work.

## Minimum Sufficient Scientific Workflow

This profile supersedes stricter Audit-Replicate workflow ceremony in older
plans and runbooks, but only for this lane. It does not weaken scientific
evidence requirements.

For one consequential local experiment, the sufficient control surface is:

1. one live plan containing the skeptical audit, default audit, pre-mortem,
   evidence contract, exact command/environment, artifact path, and stops;
2. the smallest diagnostic capable of vetoing the implementation before the
   main run;
3. focused repair and rerun while the scientific question and promotion
   criterion stay fixed;
4. one consolidated result record containing the run manifest, decision table,
   diagnostics, interpretation, post-run red team, and next action;
5. one independent read-only review for a material mathematical derivation,
   scientific conclusion, default promotion, or publication-facing claim.

Separate subplans, close records, reset memos, handoff packets, accepted plan
hashes, and repeated review rounds are optional. Create one only when it adds
restart-critical or decision-critical information that is not already present
in the live plan or consolidated result. A successful local command, test
count, artifact count, hash, or reviewer verdict remains evidence rather than
scientific authority.

Ordinary local implementation and short CPU diagnostics may proceed after the
skeptical audit passes; they do not wait for a reviewer. If a material review
is required, it must occur before the resulting scientific conclusion is
promoted, not necessarily before diagnostic execution. Further review occurs
only after a concrete material finding and focused repair.

## Hardening Triggers

Reopen deferred product hardening only if at least one trigger occurs:

- a real pilot exposes an integrity or recovery failure;
- untrusted worker output is connected to installed mutation or execution;
- the controller becomes multi-user or remotely exposed;
- private data, credentials, or paid services enter scope;
- a release or production-readiness decision is requested.

Until then, the governing priority is:

```text
scientific reconstruction
-> reproducible reference implementation
-> useful controller automation
-> product hardening driven by observed failures
```
