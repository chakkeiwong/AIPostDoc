# Corenflos 2021 Blind Audit-Replicate Product Evaluation

Date: 2026-07-18  
Lane: Audit-Replicate controller only  
Status: `completed_with_limits_partial_scientific_recall`

## Objective

Test the current Audit-Replicate product on Corenflos et al. (2021) as an
end-to-end scientific-audit workflow. The controller/reviewer condition must
inspect only the paper, supplement, and public author-code witnesses. After the
audit is closed, compare its findings with the independently developed
BayesFilter Corenflos/FilterFlow evidence and classify correct findings,
omissions, unsupported findings, and workflow defects.

The earlier source-only `draft` trial is not the experiment: it tested only the
deterministic L2 intake scaffold and stopped before typed scientific review,
reviewed-recipe compilation, and the controller-owned run/report/close path.

## Research Intent Ledger

| Field | Frozen intent |
| --- | --- |
| Main question | Can the current Audit-Replicate workflow discover the material paper/code defects and scientific limitations already established independently in BayesFilter? |
| Mechanism under test | `draft -> source-specific typed scientific review -> compile-reviewed -> run-reviewed -> report/close` |
| Expected failure mode | Structurally valid output that inventories files but misses semantic paper/code contradictions, gradient defects, batched numerical defects, theory-scope limits, or reproducibility omissions. |
| Promotion criterion | Material finding-level agreement with the independent BayesFilter evidence, with source anchors and no unsupported high-severity claims. |
| Promotion veto | BayesFilter leakage into the blind condition; answer-key-derived prompts; structurally valid output treated as scientific success; unsupported findings counted as matches. |
| Continuation veto | Source witness corruption, reviewer exposure to BayesFilter/manual answer artifacts, invalid typed review that cannot be repaired without changing its scientific content, or a command requiring install/GPU/broad runtime. |
| Repair trigger | Schema/binding/packaging failure with unchanged reviewer findings, or a focused diagnostic needed to test a source-derived code finding. |
| Explanatory diagnostics | L2 inventories, review validation errors, source locations, focused CPU-only probes, controller reports, and per-finding scoring notes. |
| Must not be concluded | Universal arbitrary-paper capability, exact paper replication, correctness of all author code, BayesFilter correctness by authority, statistical superiority, or product readiness. |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | What material mathematical, algorithmic, implementation, dependency, experiment-packaging, reproducibility, and claim-scope gaps exist between the Corenflos paper and public author code? |
| Blind inputs | PMLR paper and supplement; pristine public author tag and bounded public branch witnesses; text extracts; fresh controller L2 bundle. |
| Excluded during production | `/home/chakwong/python/BayesFilter`; prior manual reading notes, gap ledger, diagnostics, alignment report, consolidated verdict, and `controller_vs_manual_audit.md`. |
| Independent answer key | BayesFilter commit and retained Corenflos/FilterFlow plans, source, diagnostics, and structured results, opened only after blind audit freeze. |
| Primary pass/fail criterion | For every material answer-key finding, record detected/partial/missed/not-observable-from-blind-inputs; every detected finding requires a source anchor and semantic match. |
| Veto diagnostics | Leakage, wrong source identity, target mismatch, unsupported high-severity assertion, schema acceptance substituted for scientific accuracy, failed focused diagnostic, or BayesFilter mutation. |
| Explanatory only | File counts, keyword counts, draft acceptance, reviewer identity fields, report generation, and command completion. |
| Result artifact | A consolidated blind product evaluation containing the frozen blind output, controller outcome, finding confusion matrix, workflow defects, and smallest repair plan. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Fresh source-only corpus | Existing durable pristine witnesses | Prevents answer-key leakage while avoiding another network retrieval | Corpus accidentally includes manual/BayesFilter artifacts | Enumerate and hash every visible file before review | reviewed evaluation default |
| Fresh L2 draft | Current CLI contract | Exercises current producer rather than reusing contaminated output | Draft path includes prior comparison note | New absent `/tmp` output and artifact-only reviewer copy | reviewed evaluation default |
| Distinct source-specific reviewer | Milestone 19 workflow | The current controller deliberately requires scientific review outside deterministic L2 production | Reviewer reads answer key or merely repeats L2 inventory | Isolated working directory and explicit forbidden paths | required product component, not proof of independence |
| No-run reviewed recipe for audit stage | User requested audit first | A paper/code audit need not claim paper experiment execution | No-run package could hide inability to run useful diagnostics | Preserve focused diagnostic commands/results separately and classify runtime omissions | phase boundary |
| BayesFilter as answer key | User identifies it as the independently solved result | It contains extensive prior work and numerical diagnostics | Local result treated as an oracle or stale policy mistaken for science | Recheck source anchors and classify BayesFilter-only empirical findings separately | strong comparator, not authority |
| CPU-only focused probes | Academic profile and task scope | Small diagnostics can discriminate source-derived implementation defects | Probe encodes answer or changes author code | Reviewer must first state the defect; probe is external, deterministic, and source-preserving | diagnostic only |

## Skeptical Preflight

The plan initially failed preflight because the prior attempt used a manual
audit before scoring and stopped the product at L2 `draft`. That made the
reported paper findings valid as manual work but invalid as evidence about the
current product. This revision fixes the baseline and execution sequence.

The corrected plan passes preflight because:

- the scientific question is finding recovery, not bundle validity;
- BayesFilter and prior manual answer artifacts are excluded during production;
- the full documented reviewed workflow is exercised;
- schema/command success is explanatory only;
- no-run audit closure is separated from later stochastic replication;
- source-derived defects may receive only focused CPU diagnostics;
- failure of the current candidate does not reject the Audit-Replicate mission;
  it triggers a concrete controller/reviewer repair backlog.

## Execution Sequence

1. Freeze and hash a fresh source-only reviewer workspace. Record an explicit
   negative inventory for BayesFilter/manual answer paths.
2. Run current `audit-replicate draft` into a fresh absent directory and copy
   only its eight bound artifacts plus source witnesses into the reviewer
   workspace.
3. Obtain a source-specific read-only scientific audit. Require exact source
   locations, claimed target versus computed quantity, severity, confidence,
   consequence, and smallest discriminating check for every finding.
4. Freeze the reviewer finding report before opening BayesFilter. A schema-only
   repair may reformat but may not add or remove scientific findings.
5. Construct and validate an `audit_scientific_review.v1` no-run decision from
   the frozen findings, compile it, and execute `run-reviewed` through close.
6. Run only focused CPU-only diagnostics nominated by the blind review and
   feasible without installs or author-source mutation. Record failures as
   evidence, not automatic research-direction vetoes.
7. Open BayesFilter read-only and build a finding-level confusion matrix:
   `detected`, `partial`, `missed`, `not_observable`, or `unsupported_extra`.
8. Audit the current controller itself: identify what L2, review validation,
   compilation, runtime, reporting, and close contributed or omitted.
9. Write the consolidated result and a prioritized repair plan. Do not modify
   generic controller code during this diagnostic evaluation.

## Stop Conditions

- source-only isolation cannot be demonstrated;
- reviewer output contains evidence copied from excluded answer artifacts;
- scientific content must be changed merely to satisfy the typed schema;
- useful continuation requires install, GPU, broad/long stochastic execution,
  public release, commit/push, destructive action, or BayesFilter mutation;
- the paper/code target cannot be identified sufficiently to score findings.

## Result Requirements

The result must answer directly:

1. Did the full current Audit-Replicate workflow find the known material gaps?
2. Which findings were correct, partial, missed, or unsupported?
3. Which misses are limitations of the deterministic controller, the external
   scientific reviewer, the public source corpus, or the no-run audit boundary?
4. What exact controller changes and regression tests would close the misses?
5. What remains for the later replication phase after the audit is accepted?
