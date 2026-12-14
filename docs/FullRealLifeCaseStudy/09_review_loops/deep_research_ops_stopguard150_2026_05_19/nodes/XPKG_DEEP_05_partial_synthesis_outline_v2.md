# XPKG-DEEP-05 Packet: Partial Synthesis Outline V2

Date: 2026-05-19
Operation id: `OP-135`
Primary node: `XPKG-DEEP-01`
Selected node: `CH-XPKG-PARTIAL-SYNTHESIS-OUTLINE-V2-01`
Target chapters: all partial packages
Target class: `chapter_package`

## Operation Summary

This operation drafts the outline that Phase 10 should use if the run reaches a valid stop at 150
operations or timeout. It is not the Phase 10 artifact. It is a synthesis scaffold with claim
limits, package order, and required tables.

## Proposed Partial Thesis Candidate Structure

1. **Preface: claim limits and artifact label.**
   State explicitly that the artifact is not thesis-grade, a corrected BGS model, an
   implementation-ready `.mod`, or likelihood readiness.
2. **Research method: chapter-completion MCTS with stop guard.**
   Explain why operations are counted as artifacts rather than rows or summaries.
3. **Model atlas and notation.**
   Introduce the source/YAML/rendered-witness split and the main package labels.
4. **Household block.**
   Present C.52, C.57, portfolio scaling, RANK/H2M bridge, and remaining primitive debts.
5. **Banking and household/banking bridge.**
   Present C.75/C.77/C.71/CBL worlds and the SDF sign dependency.
6. **Real side.**
   Present coefficient proofs, primitive-boundary ladders, and blocked nonlinear FOC debts.
7. **OBC/QE and Dynare diagnostic portfolio.**
   Present baseline zero-phi proof, nonzero feedback worlds, OBC runtime block, badge matrices,
   and no-mod certificates.
8. **Data and measurement.**
   Present row-class frontier, local QE support, auxiliary worlds, and likelihood no-promotion.
9. **Tool-design lessons.**
   Present MCP requirements and acceptance tests motivated by failures.
10. **Next frontier.**
    Present blocker-to-child map and scored next operations.

## Required Tables

| Table | Source packet |
| --- | --- |
| package label/readiness table | `XPKG_DEEP_03_phase10_readiness_matrix_v2.md` |
| claim ladder | `XPKG_DEEP_01_phase10_claim_ladder_v2.md` |
| blocker-to-child map | `XPKG_DEEP_02_blocker_to_child_frontier_map.md` |
| `.mod` badge table | `DYN_DEEP_21_dynare_badge_boundary_v2_after_qe_trace.md` |
| data/likelihood gate table | `DATA_DEEP_23_likelihood_no_promotion_v2.md` |
| tool requirement delta table | `XPKG_DEEP_04_tool_requirement_delta_after_stopguard.md` |

## Rejected Shortcuts

| Shortcut | Verdict |
| --- | --- |
| assemble logs chronologically | `rejected` |
| write around missing research | `rejected` |
| call partial package boundaries thesis-grade | `rejected` |
| omit next-frontier docket | `rejected` |

## Chapter Readiness Delta

Cross-package readiness improves to:

```text
partial_synthesis_outline_v2_materialized_phase10_ready_if_valid_stop
```

Phase 10 now has a chapter-first outline rather than a log-stitching path.
