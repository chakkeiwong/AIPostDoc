# TOOL-DEEP-03 Packet: Requirement Taxonomy

Date: 2026-05-19
Operation id: `OP-101`
Primary node: `TOOL-DESIGN-DEEP-01`
Selected node: `CH-TOOL-REQUIREMENT-TAXONOMY-01`
Target chapter: Tool-design lessons
Target class: `postdoc_substance`

## Operation Summary

This operation classifies the accumulated Stopguard150 tool requirements into functional families.
It is not source-code implementation. It turns the ledger from a flat backlog into a research-tool
architecture map.

## Evidence Reviewed

- Tool-design requirement ledger:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard150_2026_05_19/tool_design_requirement_ledger.md`.
- Prior acceptance-test synthesis:
  `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/TOOL_DEEP_01_acceptance_test_synthesis.md`.

## Taxonomy

| Family | Requirements | Research failure addressed |
| --- | --- | --- |
| proof and algebra discipline | `TOOL-EQUATION-ASSUMPTION-REWRITE-03`, `TOOL-MATHDEV-SYMBOL-SANITIZER-01` | local algebra proofs fail or become backend-artifact disputes |
| source-calibration and steady evidence | `TOOL-PARAFUNC-MATERIALIZER-TRACE-01`, `TOOL-DYNARE-VALUE-TRACE-EMITTER-01`, `TOOL-STEADY-VECTOR-EMITTER-01` | diagnostic `.mod` branches get overpromoted without source/steady traces |
| OBC and regime semantics | `TOOL-TYPED-OBC-INSPECTOR-01`, `TOOL-OBC-DOWNSTREAM-GAP-USERS-01`, `TOOL-COMPLEMENTARITY-COUNTEREXAMPLE-CHECKER-01` | product-zero or placeholder OBC artifacts hide regime errors |
| data and measurement contracts | `TOOL-OBS-MATRIX-CONTRACT-01`, `TOOL-OBS-CONSTANT-LOADINGS-02`, `TOOL-HELPER-EXPANSION-RESOLVER-01`, `TOOL-COVARIANCE-PROMOTION-GATE-01`, `TOOL-DATA-PROVENANCE-PARITY-01` | CSV/YAML/covariance evidence gets mistaken for likelihood readiness |

## Claim Status Delta

| Claim | Status |
| --- | --- |
| tool ledger is only a list of complaints | `rejected` |
| tool requirements form four architecture families | `admitted` |
| tool-design chapter can cite a structured taxonomy | `admitted` |
| implemented MCP capabilities | `not_claimed` |

## Chapter Readiness Delta

Tool-design readiness improves to:

```text
tool_requirement_taxonomy_materialized
```

The AI-postdoc report can now discuss tool needs as an architecture rather than a miscellaneous
postmortem.
