# Phase 01 Subplan: Adversarial Contract Review

Date: 2026-06-12

## Phase Objective

Review `SURFACE-BGS-COMMENTS-ONLY-AUTHORING-V1-BRANCH-GUARDED` against the inherited branch,
guard, row-family, veto, and senior-PI usefulness contracts.

## Review Questions

```text
Does the surface preserve every required branch?
Does the surface expose every required guard?
Does the surface carry row-family metadata?
Does the surface avoid forbidden model/runtime claims?
Can a senior PI see the actual decision and next frontier before wading through table metadata?
Does it teach what is selected, what remains live, what is guarded, and what is still forbidden?
```

## Required Artifacts

```text
adversarial_contract_review.md
phase_01_result.md
```

## Next-Phase Handoff

If the surface passes mechanically but is weak as a PI-inspectable control surface, phase 02 must
repair the same surface rather than creating a parallel surface.
