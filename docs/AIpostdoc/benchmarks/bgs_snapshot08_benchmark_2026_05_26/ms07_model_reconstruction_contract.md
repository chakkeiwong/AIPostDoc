# MS07 Model Reconstruction Micro-Step Contract

Micro-step ID: MS07

Product-level objective served: reconstruct the accepted benchmark model spine in a buildable,
source-grounded way after derivation obligations are explicit, before human-readable foundation
exposition or Snapshot 08 work proceeds.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_model_reconstruction.md`

Layer classification:

```text
audit_substrate_plus_model_spine
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `bgs_primary_foundation_choice.md` | MS03 accepted | single primary foundation `BGS-PF-001` |
| `bgs_source_equation_inventory.md` | MS04 accepted | equation/source rows |
| `bgs_notation_contract.md` | MS05 accepted | notation and ambiguity blockers |
| `bgs_derivation_ledger.md` | MS06 accepted | derivation statuses, blockers, and scope control |
| `bgs_code_registry.md` | MS02 accepted after retry | cited-not-run code witnesses |

## Output Contract

Output artifact: `bgs_model_reconstruction.md`

Intended reader/user: future AI-PostDoc agents and reviewers preparing MS08 human-readable
foundation exposition while preserving audit grounding and blockers.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A scoped model reconstruction that separates the primary GI/OccBin NK-ZLB/OBC baseline mechanism
from Sims-Wu, Smets-Wouters, and BGS project overlays; maps each mechanism to BGS-SEQ, NOT, DER,
and code/caveat evidence; and explicitly names reconstruction gaps that block prose or executable
claims.
```

What this step does not certify:

- executable `.mod`, pydsge, Dynare, OccBin, likelihood, posterior, MCMC, or HMC behavior;
- full BGS model correctness;
- completion of pending or blocked derivations;
- human-readable foundation exposition quality;
- Snapshot 08 authorization;
- AI-PostDoc product capability.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Can the accepted substrate be organized into a scoped model spine that a later exposition step can teach without hiding unresolved BGS/SW/QE/banking gaps? |
| baseline/comparator | Accepted MS03 primary foundation choice plus MS04-MS06 substrate. |
| primary pass criterion | Primary GI/OccBin baseline mechanisms are reconstructed before extension overlays, with every mechanism linked to BGS-SEQ, NOT, DER, and code/caveat evidence. |
| veto diagnostics | BGS/SW/QE/banking rows promoted to primary baseline; pending/blocked derivations treated as complete; local execution/executable correctness claimed; Snapshot 08/prose authorized. |
| explanatory diagnostics | Mechanism coverage table by primary, extension, and project-mapping role. |
| non-conclusions | Passing MS07 does not produce reader-facing prose, executable code, runtime evidence, BGS correctness, Snapshot 08 authorization, or product capability. |
| preserving artifact | `bgs_model_reconstruction.md` plus MS07 review/response/close records. |

## Diagnostic

Diagnostic review target:

```text
bgs_benchmark_micro_step_review
```

Pass criteria:

- primary baseline mechanism spine is reconstructed first;
- extension and project overlays are separated from the primary baseline;
- every mechanism maps to accepted BGS-SEQ, NOT, DER, and code/caveat fields;
- pending and blocked derivations from MS06 remain visible;
- no local execution, executable baseline, posterior, likelihood, or BGS correctness claim is made;
- next safe frontier is MS08 human-readable foundation exposition, not Snapshot 08.

Fail criteria:

- BGS project model becomes the primary foundation;
- reconstruction collapses source/code/caveat distinctions;
- blocked DER-016, DER-019, or DER-024 are hidden;
- extension pending rows are written as solved;
- artifact authorizes prose, Snapshot 08, benchmark success, or product capability.

Regression fixtures required: not required for MS07.

MCP/tool usage expected: local file inspection only; no pydsge, Dynare, clone/install, or long
compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run MS07 review; patch if valid rejection identifies role collapse, missing
mechanism links, hidden blockers, or over-claims.

Proceed to next step?

```text
no
```
