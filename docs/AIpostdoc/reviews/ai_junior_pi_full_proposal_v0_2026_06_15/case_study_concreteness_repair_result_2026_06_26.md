# Case Study Concreteness Repair Result

Date: 2026-06-26

## Trigger

The PI rejected the two end-layer case-study chapters because the cited problems still sounded weak,
handwavy, and evasive, and the remedies sounded unconvincing.

## Repair Principle

The case studies must not merely name mechanisms. Each major failure must show:

- the concrete scene;
- why a strong prompt, skill file, or direct agent can still fail;
- the bad next action that would follow;
- the product state that detects the failure;
- the enforced transition that blocks, narrows, or allows the next action;
- the reader-visible success condition.

## Changes Made

Patched the proposal source:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`

Rebuilt the rendered proposal PDF/text:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf`

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt`

Patched the master plan row `0.866` so future case-study work requires tough scenes, bad next
actions, enforced transitions, and falsifiable tests rather than mechanism names alone:

`docs/plans/ai_postdoc_master_program_2026-05-25.md`

## Claude Review

A bounded read-only Claude reviewer pass returned `PASS_WITH_REPAIRS`.

Main criticism:

- Chapter 1 was close, but needed human consequences for `line-64`, `line-68`, and `EQ8`.
- Chapter 1 needed one end-to-end blocked-action walkthrough.
- Chapter 2 still risked sounding like more records plus an LLM.
- Chapter 2 needed vivid failure moments and one blocked-release sequence.

## Follow-Up Repair

Chapter 1 now adds:

- why the line-64 sign conflict changes the banking mechanism rather than merely notation;
- why the line-68 and EQ8 branches are different research worlds, not alternative spellings;
- a `BLOCK_AND_NARROW` sequence where a worker proposes using the code sign and preparing a corrected model path, but the control plane blocks because source conflict, diagnostic scope, and no-model-file guard remain live;
- a reviewer-visible success condition: the PI can see in five minutes that no singleton model is earned, the planning lead is not truth-certified, the diagnostic is non-discriminating, forbidden artifacts are absent, and the next decision is explicit.

Chapter 2 now adds:

- the failed artifact-pack sentence as a concrete example of true but unpersuasive evidence;
- the failed build-section moment where CLI/controller/record names did not yet let a reader visualize implementation;
- a `BLOCK_RELEASE` sequence where `prepare_review_packet` is blocked until the proposal body answers product definition, build visualization, and text-file-versus-product objections;
- the explicit distinction that the product is not the ledger, but the enforced refusal to advance a confusing proposal.

## Verification

- `latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex` completed successfully.
- `pdfinfo` reports 117 pages for the rebuilt proposal.
- `pdftotext` extraction confirms the new case-study material is present.
- Log marker scan found no substantive LaTeX error/warning markers beyond the package name `infwarerr`.

## Current Status

This repair does not make the proposal final. It does make the two case-study chapters materially less
evasive: the problems are now specific failure scenes, and the remedies now show causal transitions
from state to blocked or narrowed action.

Next best review frontier: a fresh first-time-reader pass over pages 109-117 only, asking whether the
case studies now feel like real proof of product necessity rather than after-the-fact rationalization.
