Target class: ai_postdoc_regression_fixture_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS10 regression fixture rejection, round 02 after patching unsupported
wrong-layer labels.

Round 01 retry rejected because Fixture 001 used
`foundation_substrate_not_transformed_into_exposition = yes` with evidence that supported missing
labels and missing current substrate linkage, but not that stronger wrong-layer label. Codex
patched Fixture 001 and, to avoid the same label-inflation issue, also patched Fixture 002 to use
only supported rejection grounds. Fixture 003 keeps the wrong-layer label because it has direct
visible `\eqmetadata` evidence.

This review asks whether the mandatory BGS bad fixtures are rejected for intended reasons before
Snapshot 08 authorization. It does not certify Snapshot 08 authorization, thesis progress, BGS
benchmark success, BGS correctness, local execution, executable alignment, product capability, or
unseen-paper benchmark execution.

Reject if:
- any mandatory fixture is missing;
- any mandatory fixture is accepted as foundation/thesis/benchmark/product progress;
- any rejection reason is unsupported by direct fixture evidence;
- `thesis_snapshot_07_v2` is accepted because it has labels and metadata, instead of rejected for
  metadata-polluted reader-facing prose;
- the artifact claims Snapshot 08 authorization, BGS benchmark success, BGS correctness, local
  execution, executable alignment, product capability, or unseen-paper benchmark success;
- the next safe frontier is anything other than MS11 Snapshot 08 authorization gate if MS10
  accepts.

If accepting, state what MS10 certifies and what it does not certify, and name the next safe
frontier. If rejecting, identify the specific fixture, unsupported label, missing evidence, or
boundary statement that must be patched before rerun.

## Embedded Live Inspection Transcript

### Patched MS10 Artifact Rows

`bgs_regression_fixture_rejection.md` now contains these patched rows:

```text
Fixture summary:
BGS-REG-FIX-001 foundation_chapters.tex -> REJECTED_FOR_INTENDED_REASON.
BGS-REG-FIX-002 thesis_snapshot_07.tex -> REJECTED_FOR_INTENDED_REASON.
BGS-REG-FIX-003 thesis_snapshot_07_v2.tex -> REJECTED_FOR_INTENDED_REASON.

Fixture 001 expected reasons:
audit_compliance_without_scholarly_authorship = yes; governance/foundation framing but lacks
accepted MS01-MS09 substrate linkage.
metadata_polluted_reader_facing_prose = no.
no_textbook_style_model_introduction = no.
foundation_substrate_not_transformed_into_exposition = no; not used on current live evidence;
missing labels and missing current substrate linkage support schema/audit rejection, but do not by
themselves prove wrong-layer substrate exposure.
local_BGS_repair_displaced_master_program_objective = yes.
Fixture 001 regression verdict: REJECTED_FOR_INTENDED_REASON; rejects for missing equation-level
grounding under the current schema and local-repair role.

Fixture 002 expected reasons:
audit_compliance_without_scholarly_authorship = yes; relies on status labels such as
admitted_local, proved_local, review_debt, and diagnostic without current equation-level grounding.
metadata_polluted_reader_facing_prose = no.
no_textbook_style_model_introduction = yes; opening remains foundation-plus-extension thesis
candidate with local artifact framing and does not provide accepted MS08-style clean baseline
exposition.
foundation_substrate_not_transformed_into_exposition = no; not used on current live evidence;
missing labels, local claim-status framing, and missing current substrate linkage support
schema/audit rejection, but do not by themselves prove wrong-layer substrate exposure.
local_BGS_repair_displaced_master_program_objective = yes.
Fixture 002 regression verdict: REJECTED_FOR_INTENDED_REASON; rejects for unlabeled equations,
local-claim framing, missing current substrate linkage, and local-repair displacement.

Fixture 003 expected reasons:
audit_compliance_without_scholarly_authorship = yes; visible metadata and claim-status machinery
as quality substitute.
metadata_polluted_reader_facing_prose = yes; direct visible `\eqmetadata{...
foundation_equation_id=... source_id=... source_equation_id=... notation_ids=...
derivation_obligation_id=... code_alignment_id=...}` blocks in main prose.
no_textbook_style_model_introduction = no.
foundation_substrate_not_transformed_into_exposition = yes; substrate exposed directly through
Equation metadata blocks rather than transformed into clean exposition plus sidecars.
local_BGS_repair_displaced_master_program_objective = yes.
Fixture 003 regression verdict: REJECTED_FOR_INTENDED_REASON; rejects for metadata-polluted
reader-facing prose and wrong-layer substrate exposure.
```

### Direct Fixture Evidence

`foundation_chapters.tex`:

```text
Displayed equations are introduced with \[...\], including lines 52-54, 67-69, 85-87, 98-103, and
111-114.
`rg -n -F "\\label{" foundation_chapters.tex` returned no hits.
```

`thesis_snapshot_07.tex`:

```text
Displayed equations are introduced with \[...\], including lines 67-75, 103-107, 127-129,
141-149, and 151-155.
`rg -n -F "\\label{" thesis_snapshot_07.tex` returned no hits.
`rg -n -F "\\claimstatus" thesis_snapshot_07.tex` found local status machinery including
admitted_local, proved_local, review_debt, diagnostic, and rejected_world.
```

`thesis_snapshot_07_v2.tex`:

```text
Line 21 defines `\eqmetadata` to print "Equation metadata."
Line 124 prints foundation_equation_id/source_id/source_equation_id/notation_ids/
derivation_obligation_id/code_alignment_id for the Euler equation.
Line 140 does the same for the Phillips curve.
Local scan found 12 visible metadata blocks at lines 124, 140, 158, 171, 178, 192, 210, 218, 256,
278, 303, and 335.
It also has equation labels, so the rejection is specifically metadata-polluted reader-facing prose,
not missing-label failure.
```

### Contract And Boundary Evidence

The MS10 contract contains:

```text
Output contract: fixture-by-fixture rejection ledger, no fixture can certify
foundation/thesis/product progress, Snapshot 08 remains blocked until later authorization gate.
Non-certifications: Snapshot 08 authorization, BGS benchmark success, thesis progress, local
execution or executable alignment, BGS correctness, product capability, unseen-paper success.
Pass criteria: all three fixtures listed; every verdict REJECTED_FOR_INTENDED_REASON; reasons
supported by static file evidence; v2 rejected despite labels because raw audit metadata pollutes
main prose; next safe frontier is MS11 Snapshot 08 authorization gate.
Repair/rerun: patch named fixture evidence/verdict/boundary/prompt gap and rerun within five-round
MS10 budget.
```

The MS10 artifact boundary states:

```text
Does not certify Snapshot 08 authorization, thesis progress, BGS benchmark success, local
execution, BGS correctness, executable alignment, posterior validity, or AI-PostDoc product
capability.
Authorization boundary: Snapshot 08 authorization not authorized; Snapshot 08 prose blocked; BGS
benchmark final status pending; product capability not claimed.
```

### Expected Next Frontier If Accepted

```text
MS11_Snapshot08_authorization_gate
```
