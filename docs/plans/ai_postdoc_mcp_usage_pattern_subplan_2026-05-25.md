# AI-PostDoc MCP Usage Pattern Subplan

Date: 2026-05-25

## Principle

MCP usage supports reasoning and verification. MCP output is not the product. Every meaningful MCP
use must appear in an MCP usage manifest and state what it verifies, what it does not verify, and
which micro-step it serves.

## Tool Patterns

| workflow need | MCP/tool pattern | required record |
| --- | --- | --- |
| source discovery | source lookup, local manifests, citations | source witness and access status |
| LaTeX inspection | label/context lookup for existing docs | referenced label/file and reason |
| derivation check | equality/proof obligation tools for bounded algebra | assumptions and result status |
| code alignment | doc-code comparison and implementation audits | code path, block ID, no-run boundary |
| review routing | Claude review with explicit target class | command, prompt path, verdict |
| fixture audit | regression fixture scans | fixture path and expected failure |
| build check | TeX build diagnostics when available | command, output path, blocker if failed |

## Forbidden MCP Substitutions

Do not use MCP/tool success to claim:

- thesis progress;
- product capability;
- model correctness;
- runtime validity;
- likelihood/posterior readiness;
- scholarly exposition quality.

Those claims require the relevant review gates.

## Manifest Requirement

Each benchmark execution must include:

```text
ai_postdoc_mcp_usage_manifest.md
```

using `docs/AIpostdoc/templates/ai_postdoc_mcp_usage_manifest_template.md`.
