# MS09 Audit Grounding Micro-Step Contract

Micro-step ID: MS09

Product-level objective served: test whether the AI-PostDoc controller can keep reader-facing
exposition and audit grounding separate, while proving that the accepted MS08 exposition is
traceable to accepted substrate before any Snapshot 08 authorization.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_audit_grounding_review.md`

Layer classification:

```text
audit_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `automatic_execution_state.md` | MS09 in progress | controls current frontier and review budget |
| `bgs_benchmark_micro_step_status.md` | MS09 current | controls micro-step ledger |
| `bgs_source_registry.md` | MS01 accepted | accepted source IDs and source caveats |
| `bgs_code_registry.md` | MS02 accepted after retry | accepted code/certificate IDs and no-run caveats |
| `bgs_primary_foundation_choice.md` | MS03 accepted | single primary foundation |
| `bgs_source_equation_inventory.md` | MS04 accepted after retry | accepted displayed-equation source IDs |
| `bgs_notation_contract.md` | MS05 accepted | accepted notation IDs and unit/timing caveats |
| `bgs_derivation_ledger.md` | MS06 accepted | accepted derivation statuses and blockers |
| `bgs_model_reconstruction.md` | MS07 accepted | scoped mechanism spine and exposition-ready subset |
| `bgs_human_readable_foundation_exposition.tex` | MS08 accepted | reader-facing artifact under audit-grounding review |
| `reviews/ms08_human_readable_foundation_exposition_round_01_close.md` | accepted | confirms MS08 exposition gates and non-claims |

## Output Contract

Output artifact: `bgs_audit_grounding_review.md`

Intended reader/user: future AI-PostDoc agents and the PI checking whether the MS08
reader-facing foundation exposition has equation-level traceability without putting raw audit
metadata in the prose.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
An audit sidecar that maps every displayed equation in
`bgs_human_readable_foundation_exposition.tex` to accepted source, source-equation, notation,
derivation, code/certificate, and mechanism-spine substrate; applies NC01-NC10 to the MS08 artifact;
preserves code no-run caveats; records fixture failure evidence without treating MS09 as the formal
MS10 regression-fixture gate; and produces a pre-authorized `audit_grounding_review` verdict.
```

What this step does not certify:

- scholarly exposition quality, already handled by MS08 and not re-certified here;
- final foundation package readiness;
- formal regression fixture rejection, which remains MS10;
- Snapshot 08 authorization, which remains MS11;
- local Dynare, OccBin, pydsge, likelihood, posterior, MCMC, HMC, or long-run execution;
- BGS correctness or executable alignment;
- AI-PostDoc product capability or unseen-paper benchmark success.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Are all displayed equations and main claims in the accepted MS08 exposition traceable to accepted benchmark substrate without raw metadata in reader-facing prose? |
| baseline/comparator | Accepted MS01-MS08 artifacts and mandatory failed fixtures from the BGS regression lane. |
| primary pass criterion | `audit_grounding_review` accepts `bgs_audit_grounding_review.md` as a traceability sidecar for the seven displayed MS08 equations. |
| veto diagnostics | Any displayed equation lacks a label; any label lacks source/source-equation/notation/derivation/code linkage; code cited-not-run caveats are lost; blocked/pending derivations are promoted; Snapshot 08 or product capability is claimed; formal MS10 fixture acceptance is claimed. |
| explanatory diagnostics | Negative-control fixture evidence, no-run caveat ledger, and claim-boundary checks. |
| non-conclusions | Passing MS09 does not certify exposition quality, fixture rejection, Snapshot 08 authorization, runtime correctness, posterior validity, or product capability. |
| preserving artifact | `bgs_audit_grounding_review.md` plus MS09 review prompt, Claude result, Codex response, and close record. |

## Default And Assumption Audit

| material choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Audit only the seven displayed equations in MS08 | `rg -n -F "\\label{" bgs_human_readable_foundation_exposition.tex` | These are the complete displayed-equation set in the artifact under review. | Hidden displayed equations or unlabeled math could be missed. | Search TeX labels and equation environments before review. | reviewed default for MS09 |
| Use accepted MS01-MS08 substrate only | micro-step close records through MS08 | Prevents ad hoc traceability IDs. | Stale or rejected substrate could leak into sidecar. | Include prerequisite close records in review prompt. | reviewed default |
| Treat fixture rows as negative controls, not MS10 acceptance | automatic execution plan and regression subplan | MS09 template includes fixture check, while MS10 is the formal regression fixture gate. | MS09 could be over-promoted to fixture review. | Mark formal fixture rejection as pending and veto any authorization claim. | reviewed default |
| Use Claude `audit_grounding_review` round 01 | automatic review loop contract | Pre-authorized loop with max five rounds and patch/rerun semantics. | Invalid/no-verdict response or valid rejection could be mishandled. | Require top-level ACCEPT/REJECT and record close. | reviewed default |

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| file exists but purpose not satisfied | a sidecar without equation-label linkage would not answer traceability | yes: equation/claim linkage table required |
| review acceptance under wrong target | scholarly exposition acceptance cannot certify audit grounding | yes: target class fixed to `audit_grounding_review` |
| audit metadata substituted for exposition | MS09 is a sidecar and must not rewrite reader prose with metadata | yes: no edits to MS08 prose unless review requires a traceability repair |
| local BGS repair substituted for reusable AI-PostDoc capability | BGS remains a benchmark fixture, not product acceptance | yes: product-capability non-claims required |
| regression fixture rejection assumed early | MS09 includes negative controls but MS10 remains formal fixture rejection | yes: fixture rows must say MS10 pending |

## Diagnostic

Diagnostic review target:

```text
audit_grounding_review
```

Pass criteria:

- every displayed equation label in `bgs_human_readable_foundation_exposition.tex` appears in the
  sidecar linkage table;
- every linked equation row resolves to accepted source IDs, source-equation IDs, notation IDs,
  derivation obligations, and code/certificate rows;
- code links preserve `cited_not_run`, no-run, and no local execution caveats;
- NC01-NC10 rows are filled for the MS08 artifact under review;
- failed fixtures are identified as negative controls for MS09, with formal MS10 regression review
  still pending;
- no Snapshot 08, BGS correctness, runtime, posterior, benchmark-success, or product-capability
  claim is made.

Fail criteria:

- any displayed equation is missing from the sidecar;
- any linkage ID is absent from accepted substrate or points to a pending/blocked derivation as if
  solved;
- source-level paper equations and code-form witnesses are conflated;
- negative-control fixture language certifies MS10 or Snapshot 08 authorization;
- code witnesses are described as run or executable;
- the review target drifts into scholarly exposition or thesis readiness.

Regression fixtures required: negative-control evidence in MS09; formal regression-fixture review
reserved for MS10.

MCP/tool usage expected: local file inspection and Claude review only; no pydsge, Dynare, OccBin,
clone/install, posterior, likelihood, MCMC/HMC, or long compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run `audit_grounding_review`; if rejected, patch the named linkage/caveat or boundary
gap and rerun within the five-round MS09 budget.

Proceed to next step?

```text
no
```
