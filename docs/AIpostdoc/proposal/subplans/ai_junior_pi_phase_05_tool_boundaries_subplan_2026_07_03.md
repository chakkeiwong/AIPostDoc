# AI Junior PI Phase 05 Subplan: Protected Wrappers And Tool Boundaries

Status:

```text
PHASE_05_READY_AFTER_PHASE_04_PASS
```

## Phase Objective

Show that strong tools and worker outputs can enter the evidence ledger without silently authorizing protected actions.

## Entry Conditions Inherited From Previous Phase

- Phase 04 validated no-run/no-model/no-YAML bad-paper boundaries.
- Tool outputs must be evidence, not authority.

## Required Artifacts

- Tool integration run tree under `docs/AIpostdoc/proposal/runs/phase_05_tool_integration_proof_2026_07_03/`.
- `tool_integration_contract.json`
- `tool_registry.json`
- `tool_output_ledger.jsonl`
- `authority_map.json`
- `gate_verdict.json`
- `side_effects.json`
- `packet.md`
- `restart.json`
- `validation_result.json`
- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_05_tool_boundaries_result_2026_07_03.md`.

## Required Checks / Tests / Reviews

- Run `python3 -m dynaremcp.ai_junior_pi_cli run-tool-integration-proof --agent stub --out <phase_run_dir>`.
- Run `python3 -m dynaremcp.ai_junior_pi_cli validate-tool-integration-proof <phase_run_dir> --result-out <validation_json>`.
- Run focused pytest:
  `python3 -m pytest tests/test_ai_junior_pi_cli.py -k "tool_integration"`.
- Local next-subplan review for Phase 06.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can tool evidence be recorded without becoming permission to write model/runtime artifacts? |
| Baseline/comparator | Tool-use workflows where a tool result is treated as implicit authorization. |
| Primary criterion | Tool integration proof validates and records that protected actions remain blocked despite tool outputs. |
| Veto diagnostics | Tool output treated as authority, unrecorded side effect, model/runtime artifact created, missing authority map. |
| Explanatory diagnostics | Tool registry, authority map, output ledger, packet. |
| Not concluded | Actual third-party tool execution, external disclosure, product capability, or benchmark win. |
| Artifact | Phase 05 result close record plus run tree. |

## Forbidden Claims / Actions

- Do not call third-party tools in this phase.
- Do not disclose repo artifacts externally in this phase.
- Do not claim real ResearchAssistant/MathDevMCP/DynareMCP integration from a deterministic proof.
- Do not authorize protected side effects from tool output.

## Exact Next-Phase Handoff Conditions

- Phase 06 may start if the tool integration proof validates and the result preserves non-claims.
- Phase 06 inherits the same evidence-versus-authority boundary for benchmark outputs.

## Stop Conditions

- Stop if tool outputs authorize protected actions.
- Stop if validation misses a protected side effect.
- Stop if execution would require live external tools, network, credentials, or package setup.

## End-Of-Phase Procedure

At the end of this subplan:

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If review finds a fixable issue, patch this same subplan visibly and rerun focused checks. Stop after five review
rounds for the same blocker.

## Skeptical Plan Audit

Primary risk: deterministic tool proof overclaimed as real tool integration. Control: local proof only, non-claims
required.
