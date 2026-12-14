# MS06 Derivation Ledger Micro-Step Contract

Micro-step ID: MS06

Product-level objective served: preserve derivation obligations and blockers after accepted source,
code, primary-foundation, equation-inventory, and notation-contract substrate, before model
reconstruction, reader-facing exposition, or Snapshot 08 work proceeds.

Benchmark lane: BGS failed-case benchmark

Artifact under construction: `bgs_derivation_ledger.md`

Layer classification:

```text
audit_substrate
```

## Inputs

| input artifact | status | role |
| --- | --- | --- |
| `bgs_source_equation_inventory.md` | MS04 accepted after retry | benchmark equation IDs, notation IDs, derivation IDs, and code/caveat fields |
| `bgs_notation_contract.md` | MS05 accepted | benchmark notation and ambiguity blockers |
| `bgs_code_registry.md` | MS02 accepted after retry | code-block IDs and no-run caveats |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/derivation_obligation_ledger.md` | accepted blocking substrate | inherited derivation rows and statuses |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/derivation_obligation_review.md` | `ACCEPT_AS_BLOCKING_SUBSTRATE` | prior derivation ledger review |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/baseline_derivation_notes.md` | derivation support | completed baseline derivation notes |
| `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/bgs_extension_derivation_notes.md` | derivation support | BGS extension completed and blocked derivation notes |

## Output Contract

Output artifact: `bgs_derivation_ledger.md`

Intended reader/user: future AI-PostDoc agents and reviewers executing model reconstruction,
audit-grounding, and reader-facing exposition micro-steps for the BGS benchmark lane.

What new capability, evidence, derivation, explanation, or decision this step must produce:

```text
A benchmark-local derivation ledger with stable DER IDs, accepted BGS-SEQ links, accepted NOT
links, code alignment IDs or explicit caveats, inherited derivation statuses, completed derivation
locations when available, precise blockers when incomplete, and strict prose/Snapshot blockers.
```

What this step does not certify:

- new derivations beyond inherited/support artifacts;
- model reconstruction;
- foundation prose readiness;
- BGS equation correctness;
- local execution or executable alignment;
- BGS benchmark success;
- Snapshot 08 authorization;
- AI-PostDoc product capability.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Does the benchmark lane have a derivation-obligation ledger that honestly preserves completed, pending, and blocked derivation states for every accepted MS04 equation row? |
| baseline/comparator | Accepted inherited v2 `derivation_obligation_ledger.md`, `baseline_derivation_notes.md`, `bgs_extension_derivation_notes.md`, and accepted MS04/MS05 benchmark substrates. |
| primary pass criterion | 24/24 accepted `BGS-SEQ-*` rows map to one `DER-*` row with source/equation IDs, notation IDs, code/caveat field, status, required steps, completion location or blocker, and transformation/terms-dropped field. |
| veto diagnostics | Any missing `DER-*`; any pending/blocked derivation promoted to complete; any missing blocker for incomplete row; any local execution/prose/Snapshot/product-capability claim. |
| explanatory diagnostics | Counts of complete, complete-with-caveat, pending, and blocked rows by primary/extension/project role. |
| non-conclusions | A passing ledger does not prove BGS equations, execute code, complete model reconstruction, authorize prose, authorize Snapshot 08, or certify product capability. |
| preserving artifact | `bgs_derivation_ledger.md` plus MS06 review/response/close records. |

## Default And Assumption Audit

| material choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Preserve inherited `DER-001` through `DER-024` IDs | inherited derivation ledger and accepted MS04 inventory | MS04 already references these IDs | ID drift breaks source/equation traceability | check all MS04 DER IDs resolve | reviewed substrate choice |
| Preserve inherited derivation statuses | inherited ledger and derivation notes | MS06 is a ledger step, not a new derivation run | false progress from status inflation | review checks status changes row by row | reviewed default |
| Mark DER-001 pending | inherited ledger | discount/preference shock is inventoried but not closed by baseline notes | displayed equation might be presented as derived | block prose and require future derivation before display | reviewed default |
| Preserve baseline complete rows DER-002 through DER-009 | baseline derivation notes | these have explicit source/code transformation notes | over-claiming BGS extension correctness from baseline derivations | non-claims and role columns | reviewed default |
| Preserve extension/project pending or blocked rows | inherited ledger and extension notes | serious unresolved QE/SW/BGS derivation debt remains | local BGS repair displaced product benchmark | status and blocker fields | reviewed default |

## Fake-Progress Modes

| mode | why it would be fake progress | blocked? |
| --- | --- | --- |
| all rows marked complete for cosmetic readiness | hides real extension and project blockers | yes |
| derivation ledger treated as derivation proof | ledger identifies obligations; it is not proof by itself | yes |
| code IDs treated as runtime evidence | MS02 was cited-not-run/no-run | yes |
| pending rows allowed into prose | would bypass derivation and reader-facing gates | yes |
| BGS project rows treated as primary foundation | violates MS03 foundation choice | yes |

## Diagnostic

Diagnostic review target:

```text
bgs_benchmark_micro_step_review or audit_grounding_review
```

Pass criteria:

- all accepted MS04 `DER-*` IDs appear exactly once in `bgs_derivation_ledger.md`;
- all rows map to accepted `BGS-SEQ-*` and inherited `SEQ-*` IDs;
- all rows list `NOT-*` IDs accepted by MS05;
- all rows list code alignment IDs or explicit no-code/no-run/caveat text;
- all inherited completed/pending/blocked statuses are preserved or narrowed with evidence;
- incomplete rows include precise blockers or pending explanations;
- primary, extension, and project-mapping roles remain separated;
- ledger blocks prose/Snapshot 08 where derivation debt remains;
- next safe frontier is MS07 model reconstruction, not prose or Snapshot 08.

Fail criteria:

- any MS04 derivation ID is missing or duplicated;
- a row is marked complete without a completion location or support note;
- a blocked/pending inherited row is silently upgraded;
- DER-016, DER-019, or DER-024 blockers are hidden;
- no-run/cited-not-run caveats are dropped;
- the ledger authorizes foundation prose, Snapshot 08, local execution, BGS correctness, benchmark
  success, product capability, or unseen-paper benchmark acceptance.

Regression fixtures required: not required for MS06.

MCP/tool usage expected: local file inspection only; no pydsge, Dynare, clone/install, or long
compute.

## Result

Verdict:

```text
PASS_PENDING_REVIEW
```

Repeated behavioral failure count: 0

Repair action: run MS06 review; patch if valid rejection identifies missing DER IDs, status
inflation, missing blockers, missing code/caveat fields, or collapsed roles.

Proceed to next step?

```text
no
```
