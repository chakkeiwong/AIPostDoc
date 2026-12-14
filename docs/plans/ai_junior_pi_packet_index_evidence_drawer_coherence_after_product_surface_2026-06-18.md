# AI Junior PI Packet Index And Evidence Drawer Coherence After Product Surface Migration

Date: 2026-06-18

## Frontier

`PROPOSAL_PACKET_INDEX_AND_EVIDENCE_DRAWER_COHERENCE_AFTER_PRODUCT_SURFACE_MIGRATION`

This plan closes master-program row `0.859CS18`.

## Question

After the PR-01, BP-01, HBP-01, and HBP-02 proof rungs were migrated to one repository-local
`run-fixture` / `validate` command surface, do the proposal front door, packet index, and evidence
drawer still tell the reader a coherent story?

## Skeptical Audit Before Execution

Material risks checked before patching:

- Stale baseline: language may still say the command surface is wholly future work, even though a
  repo-local spike now exists.
- Proxy-metric drift: a CLI spike may be oversold as product readiness, benchmark completion, or
  proof that AI Junior PI works on unseen tasks.
- File-ledger drift: adding product-surface evidence may tempt the packet index to become a list of
  filenames rather than a reading guide.
- Hidden artifact mismatch: proposal text may point to evidence drawers without explaining the one
  human-readable claim each drawer earns.
- Reader-emotion failure: the proposal may make a skeptical reviewer feel that the team is moving
  claims around rather than making the product more inspectable.

Audit result: proceed with a bounded coherence repair. The packet index and evidence drawer contain
two likely stale phrasings: a remaining-proof item that still treats the integrated product surface
as unstarted, and a drawer walkthrough whose "next proofs" are now partly completed by the current
four-rung command-surface ladder. These are fixable wording errors, not a scientific direction
change.

## Evidence Contract

- Primary question: does the front-door packet now distinguish "repo-local command-surface evidence
  exists" from "packaged product and broad controller remain future work"?
- Baseline/comparator: current CS17 proposal PDF, packet index, product-surface close records, and
  focused CLI tests.
- Pass criterion: stale product-surface language is repaired without overclaim; rendered PDF still
  builds; focused CLI/proposal tests pass; searches confirm the corrected claims appear.
- Veto diagnostics:
  - any new claim of product capability, benchmark completion, implementation readiness, funding
    readiness, proposal acceptance, AI Junior PI win over baselines, branch truth, singleton
    corrected model, completed derivation, BGS correctness, runtime/model-file authorization,
    `.mod`/YAML authorization, external-tool execution, real-agent execution, blinded held-out
    benchmark, or unsupervised autonomy;
  - any added proposal clutter that makes the evidence drawer feel like a file registry;
  - PDF build failure or focused test failure.
- Explanatory diagnostics: page count, rendered text snippets, log warning scan, stale-phrase scan.
- Non-claims even if this passes: no product capability, benchmark completion, implementation
  readiness, proposal acceptance, funding readiness, win over baselines, external-tool execution,
  or runtime/model-file authorization.
- Preservation artifact: CS18 review and close records under
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/`, plus the completed master
  plan row.

## Planned Actions

1. Inspect the packet index, evidence-drawer proposal section, and product-surface close records.
2. Patch only reader-facing coherence gaps.
3. Rebuild `ai_junior_pi_full_proposal_v0.pdf` and refresh text extraction.
4. Run focused tests for the workbench slice and AI Junior PI CLI.
5. Search for corrected/stale language and scan the LaTeX log.
6. Write review and close records, then update the master plan with the next frontier.
