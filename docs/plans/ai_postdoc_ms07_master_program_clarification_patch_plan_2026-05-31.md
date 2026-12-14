# AI-PostDoc MS07 Master Program Clarification Patch Plan

Date: 2026-05-31
Workspace: `/home/chakwong/python/DynareMCP`
Review target: `ai_postdoc_ms07_master_program_clarification_review`

## Objective

Clarify the master program so the next step after accepted foundation substrate is explicit:

```text
MS07_MODEL_RECONSTRUCTION_FROM_ACCEPTED_SUBSTRATE
```

The micro-gated workflow subplan already contains:

```text
MS07 | model reconstruction | model_reconstruction.md
```

but the master-program stage table currently jumps from micro-gated substrate to reader-facing
foundation. This patch aligns the master table with the existing micro-step sequence.

## Skeptical Audit

| risk | audit verdict |
| --- | --- |
| Wrong baseline | Baseline is the current master program, which mentions model reconstruction only in a combined post-substrate line; subplan already has explicit MS07. |
| Proxy metric | No artifact count, page count, or review acceptance is used as progress. |
| Hidden assumption | Assumes the correct next step is model reconstruction only after accepted substrate; verified in subplan and skill. |
| Scope drift | Patch only the master program unless Claude finds a concrete additional mismatch. |
| False success | Reject if wording authorizes foundation prose, thesis prose, Snapshot, executable validation, benchmark completion, or product capability. |
| Stop condition | Stop after Claude accepts the clarification or max 5 valid review rounds. |

## Planned Patch

Patch:

```text
docs/plans/ai_postdoc_master_program_2026-05-25.md
```

Changes:

- add an explicit stage row between substrate and reader-facing foundation:

```text
6.7 model reconstruction from accepted substrate
```

- change the mandatory Step 0 sequence from:

```text
only after accepted substrate: model reconstruction / reader-facing foundation exposition / thesis synthesis
```

to:

```text
only after accepted substrate: MS07 model reconstruction
-> only after accepted model reconstruction and exposition gates: reader-facing foundation exposition / thesis synthesis
```

## Non-Claims

```text
not thesis progress
not foundation prose
not model reconstruction execution
not Snapshot authorization
not executable validation
not benchmark completion
not product-capability acceptance
```
