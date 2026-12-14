# Artifact Governance Matrix

Program: `ai_postdoc_industrial_design_2026_05_20`
Date: 2026-05-20

## Purpose

Prevent false promotion across artifact classes. This matrix defines what each
artifact can certify, what it cannot certify, and which review target is needed
for promotion.

## Artifact Classes And Promotions

| Artifact class | Can certify | Cannot certify | Required review target | Promotion gate |
| --- | --- | --- | --- | --- |
| Source witness packet | A source was observed with provenance, hash, crop/text, and reliability label. | Author intent, derivation correctness, model correctness. | `source_witness_review` | May support a claim registry entry only with claim boundary. |
| Hypothesis-world node | A candidate explanation is explicit and testable. | That the candidate is true. | `node_execution_review` | Survives only after evidence/derivation tests. |
| Primitive derivation packet | A target equation follows under stated assumptions or fails with named missing assumptions. | Economic relevance, full model correctness, data readiness. | `derivation_packet_review` | May support a local proposition if notation and assumptions are accepted. |
| Proposition/proof packet | A local subclaim is admitted under declared assumptions. | Parent chapter acceptance or full model reconstruction. | `proposition_packet_review` | May enter chapter draft with claim registry status. |
| Diagnostic `.mod` branch | A hypothesis world is syntactically/testably represented under assumptions. | Corrected model, implementation readiness, production simulation. | `diagnostic_mod_review` | Can promote only to `implementation_candidate` after separate model/data gates. |
| Data contract draft | Observable/data semantics are partially specified. | Likelihood readiness, posterior validity, sampler validity. | `data_contract_review` | Requires solved-state manifest and observation matrix for likelihood gate. |
| Research node dossier | A node was executed, reviewed, and disposed. | Chapter quality or thesis trajectory. | `node_execution_review` | Feeds artifact-to-chapter integrator. |
| Chapter package | A chapter-like unit has exposition, assumptions, evidence, derivation/proof, claim registry, and review history. | Final thesis acceptance or production implementation. | `chapter_package_candidate` | May enter final manuscript candidate. |
| Thesis snapshot | The current manuscript trajectory improved, weakened, or needs redirection. | Final thesis grade. | `thesis_trajectory_review` | Updates frontier scoring and direction. |
| Final thesis/design artifact | The integrated artifact satisfies the declared final target class. | Runtime correctness, BGS correctness, production readiness unless separately gated. | `final_program_convergence_review` or target-specific final review | Ends program only with final convergence report. |
| Claude review record | Reviewer accepted/rejected a target class. | Any stronger or different target class. | Same as declared target | Non-transferable by default. |
| Execution log | Actions and diagnostics were recorded. | Research success or design quality. | `phase_execution_review_*` | Supports audit only. |

## Target-Class Non-Transferability Law

```text
source_witness_ACCEPT != derivation_ACCEPT
node_execution_ACCEPT != chapter_package_ACCEPT
diagnostic_mod_ACCEPT != implementation_ready_ACCEPT
blocked_dossier_ACCEPT != thesis_grade_ACCEPT
thesis_trajectory_ACCEPT != final_thesis_ACCEPT
phase_execution_ACCEPT != final_program_ACCEPT
```

## Claim Support Statuses

| Status | Meaning | Required evidence |
| --- | --- | --- |
| `proved` | Derived or checked under stated assumptions. | Derivation/proof packet and accepted assumptions. |
| `cited` | Supported by source/literature, not derived here. | Citation/source packet and claim boundary. |
| `diagnostic` | Observed in test or branch, useful but not final. | Diagnostic report and limitations. |
| `conjecture` | Plausible but not established. | Explicit rationale and next test. |
| `review_debt` | Needs independent review before use. | Review target and artifact path. |
| `blocked` | Safe actions exhausted or missing evidence/permission. | Blocked certificate with attempts and unblocker. |

## Vetoes

- A claim with no support status cannot enter main text.
- A diagnostic branch cannot be called corrected.
- A data mapping cannot be called likelihood-ready without solved-state and
  observation-matrix gates.
- A successful PDF build cannot certify design quality.
- A Claude acceptance cannot certify any target class other than the one in the
  prompt.
- A blocked dossier cannot be counted as thesis success.

## Review Record Requirements

Every review artifact must include:

- target class;
- artifact paths reviewed;
- verdict;
- findings;
- required fixes or no-blocker statement;
- Codex response or round-close note;
- whether acceptance is transferable. Default: no.
