# Audit-Replicate Milestone 18 Result

Date: 2026-07-16  
Final verification: 2026-07-17  
Plan: `docs/plans/audit_replicate_milestone18_evidence_authority_and_capability_closure_2026_07_16.md`  
Result: `complete_L1_L2_with_L3_pilot_limits`  
Commit status: `pre_commit_worktree_not_committed`  

## Decision

Milestone 18 closes the eight reproduced evidence-authority and capability
defects at the bounded single-user academic-controller target. The supported
capabilities are:

- L0: replay of reviewed existing evidence;
- L1: execution of a human-authored typed scientific recipe;
- L2: deterministic production of source-located, restartable scientific
  draft substrates carrying `draft_unreviewed` and no claim authority.

L3 source-specific generated-recipe execution remains unproven. No qualifying
pair of independently reviewed, frozen generated recipes was available, and no
fresh model runtime was authorized. Two non-HP L2 portability checks completed
on the Hansen (1985) and Aguiar-Gopinath (2007) tracked corpora without
executing discovered code. They establish target-neutral draft portability,
not L3 generalization.

The older mission backlog remains partially open on generic scientific
production, replacement of expert orchestration, and complete production
adapter coverage. Milestone 18 fixes false authority and supplies a useful L2
frontier; it does not claim arbitrary-paper scientific autonomy.

## Phase Results

| Phase | Result | Evidence |
| --- | --- | --- |
| P0 | Complete | Milestone 18 ledger is validator-bound; stale/missing ledger and summary drift are rejected. |
| P1 | Complete, pre-commit | Narrow `.gitattributes` preserves four retrieved Matlab byte witnesses; Git plumbing resolves ordinary and linked-worktree provenance. Commit/extraction proof is pre-commit until human commit authority is granted. |
| P2 | Complete | Engineering failure, runtime indeterminacy, numerical veto, evidence insufficiency, repairable scientific failure, true scientific blocker, and best reconstruction are distinct classes. |
| P3 | Complete | Runtime-authored same-object booleans cannot promote exact; source, data, transformation, target-value/hash, tolerance, and independent-review bindings are required. |
| P4 | Complete | Thirteen gate states are evaluated as `accepted`, `partial`, `blocked`, `not_applicable`, or `failed`; HP figure/table and review gates remain partial. |
| P5 | Complete | Reports expose mission gates, validation diagnostics, same-object comparisons, discrepancies, failure/blocker distinctions, and scope limitations. |
| P6 | Complete with draft boundary | `dynaremcp audit-replicate draft` creates eight restartable, source-located artifacts and cannot create a runnable recipe, exact evidence, or independent review. |
| P7 | Terminal with L3 unproven | Hansen and Aguiar-Gopinath L2 portability passed; no qualifying reviewed generated-recipe runtime pair existed within authority. |
| P8 | Complete, pre-commit diagnostic-checkout label | Full lane and focused suites pass from a fresh checkout of a temporary diagnostic commit; no real-repository commit or push occurred. |

## Counterexample Disposition

| Defect | Counterexample result |
| --- | --- |
| Clean checkout/Git provenance | Retrieved CRLF bytes survive attribute-aware extraction; linked worktrees resolve a real commit and qualified clean/dirty status. |
| Self-certifiable exact replication | A prose-only identity object plus runtime `same_object_match: true` closes only partial. |
| Collapsed failure taxonomy | Nonzero/timeout become engineering failures; numerical veto becomes numerical failure; prose no-run evidence is insufficient; reviewed structured blocker evidence is required for true blocked. |
| Declared gate acceptance | HP target and automated-readback gates evaluate partial; incomplete target surfaces do not accept. |
| Pre-authored progression | L1 is named as typed-recipe execution; L2 is a separate producer with visible non-promotion fields. |
| Thin report | Evidence-derived target, diagnostic, gate, discrepancy, falsifier, reproducibility, review, and limitation sections are present. |
| Stale mission closure | Missing Milestone 18 ledger, state-summary drift, and completion with open defects are rejected. |
| Missing generalization evidence | L3 is explicitly unproven; two L2 portability checks cannot promote it. |

## L2 Portability Evidence

The following local CPU-hidden, non-runtime commands were run with repository
source import via `PYTHONPATH=src`:

```bash
PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=-1 \
  python3 -m dynaremcp.cli audit-replicate draft \
  --paper /tmp/audit_arc18_hansen_paper.json \
  --corpus docs/AIpostdoc/literature/hansen_1985_foundation_corpus_2026_07_13 \
  --out /tmp/audit_arc18_hansen_l2_draft

PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=-1 \
  python3 -m dynaremcp.cli audit-replicate draft \
  --paper /tmp/audit_arc18_aguiar_gopinath_paper.json \
  --corpus docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14 \
  --out /tmp/audit_arc18_aguiar_gopinath_l2_draft
```

Both returned `accepted: true`, completed all eight producers, and recorded:

```text
capability_level = L2_draft_production
review_status = draft_unreviewed
execution_performed = false
exact_replication_eligible = false
independent_scientific_review = false
```

The first attempt without `PYTHONPATH=src` failed at module import. A second
attempt reached metadata validation and rejected uppercase source IDs under the
existing lowercase identifier schema. These were invocation/fixture repairs,
not scientific results; the final commands above preserve the unchanged
portability question.

## Verification

Focused P2-P5:

```text
41 passed in 10.27s
```

Focused P6 plus compatibility after atomic-restart repair:

```text
47 passed in 8.95s
```

Full lane in the working tree before the two final restart/control-plane
counterexamples were added:

```text
578 passed in 98.57s
```

Final focused control-plane and capability verification:

```text
96 passed in 10.66s
```

Final Audit-Replicate lane verification from a fresh checkout of a temporary
diagnostic commit containing the baseline plus only the explicit Milestone 18
file set:

```text
mission validator: accepted, zero errors
580 passed in 101.66s
checkout status: clean
```

The checkout preserved the four retrieved author-program SHA-256 values:

```text
calculate_moments.m  eae98766d9ff575d520aeb4786d9e930a542f04ac503457b5ec3e83490350e7f
environment.m        92638c91253d7bca06528707c57814572edb268dcaeb08881ad5b13c3edcdd78
key_moments.m        4c2c71d0ed19e65c188211431166827983f99d66d01b86d4ccacc85992295094
solve_uhlig.m        9765937d174581c2aa6eb10f442048674def2542395966678c75d8acd1e2e166
```

An earlier bare-archive diagnostic was rejected as P8 evidence: it lacked Git
object history required by retained legacy-compatibility tests and therefore
failed 90 tests for proof-construction reasons. The fresh diagnostic checkout
is the correct comparator and passed the complete surface.

## Decision Table

| Field | Status |
| --- | --- |
| Decision | `complete_L1_L2_with_L3_pilot_limits` |
| Primary criterion | Passed for finite L1/L2 authority and reproducibility defects |
| Veto diagnostics | No reproduced authority bypass remains in focused/full local tests |
| Main uncertainty | No independent reviewed generated-recipe runtime pair establishes L3 |
| Next justified action | Commit and clean-checkout verification when explicitly authorized; separately design a reviewed L3 pilot only if that capability is scientifically useful |
| Not concluded | Universal replication, arbitrary-paper exactness, correctness of generated science, L3, product readiness, publication acceptance |

## Run Manifest

| Field | Value |
| --- | --- |
| Git baseline | `94022b9bb46cd4a3912974bd268ef2dc14b898ef` plus uncommitted Milestone 18 changes; a temporary diagnostic commit was used only for clean-checkout testing and is not treated as a durable artifact binding |
| Environment | active Python 3.11 environment; `PYTHONDONTWRITEBYTECODE=1`; deliberate CPU hiding with `CUDA_VISIBLE_DEVICES=-1` for tests/pilots |
| GPU status | intentionally hidden; no GPU use |
| Data versions | tracked HP, Hansen, Aguiar-Gopinath, Born-Pfeifer, and legacy controller fixtures |
| Random seeds | N/A: deterministic controller tests and draft extraction |
| Output artifacts | repository implementation/tests/docs; temporary L2 pilots under `/tmp/audit_arc18_*_l2_draft` |
| Plan file | `docs/plans/audit_replicate_milestone18_evidence_authority_and_capability_closure_2026_07_16.md` |
| Result file | this file |

## Post-Run Red Team

Strongest alternative explanation: the expanded tests could still encode the
new contract rather than discover every future authority bypass. The most
important remaining external check is a truly independent, frozen,
source-specific L3 pilot reviewed before execution.

What would overturn this decision: byte drift in a committed checkout, a
recipe/runtime construction that reaches exact without independent target
binding, an ordinary failure that reaches true-blocked, an incomplete surface
that receives accepted gate status, or a generated draft that enters the run
path without review.

Weakest evidence: generalization beyond L2. It is deliberately not claimed.

## Pre-Commit Boundary

No commit or push was performed in the real repository. A temporary repository
and diagnostic commit were created under `/tmp` solely to test clean checkout
semantics, exact witness bytes, Git-object-dependent legacy compatibility, and
the complete lane suite. This is pre-commit evidence for the candidate file
set, not a claim that the real repository contains the changes. Commit and push
require separate explicit human authority.
