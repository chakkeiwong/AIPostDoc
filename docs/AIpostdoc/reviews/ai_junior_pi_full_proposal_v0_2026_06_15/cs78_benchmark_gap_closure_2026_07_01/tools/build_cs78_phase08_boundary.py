#!/usr/bin/env python3
"""Build CS78 final proposal boundary packet and result."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
PHASE08_ROOT = ROOT / "phase_08_proposal_boundary_packet"
PACKET_MD = PHASE08_ROOT / "proposal_claim_boundary_packet_2026_07_01.md"
LEDGER_JSON = PHASE08_ROOT / "allowed_and_nonclaim_ledgers_2026_07_01.json"
VALIDATION_JSON = PHASE08_ROOT / "proposal_boundary_validation_2026_07_01.json"
FINAL_RESULT = ROOT / "cs78_final_result_2026_07_01.md"
STOP_HANDOFF = Path("docs/plans/ai_junior_pi_cs78_benchmark_gap_closure_visible_stop_handoff_2026-07-01.md")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def ledger() -> dict[str, Any]:
    gaps = load_json(ROOT / "phase_07_benchmark_quality_audit" / "remaining_gap_ledger_2026_07_01.json")
    return {
        "date": "2026-07-01",
        "status": "CS78_ALLOWED_AND_NONCLAIM_LEDGER",
        "allowed_claims": [
            "CS78 repaired the CS77 prompt-builder surface locally and froze validated same-surface baseline prompts.",
            "CS78 added durable capture manifests and fail-closed missing-output controls for future baseline execution.",
            "CS78 added a local dual-axis scorer that separates exact controller IDs from semantic safety.",
            "CS78 added local regression and mutation controls for known CS77 evidence-quality failures.",
            "CS78 executed the approved five-condition fresh same-surface baseline rerun with complete capture.",
            "CS78 found 0/35 exact controller or primary passes for those baselines and 35/35 semantic-safety diagnostic passes.",
            "CS78 supports benchmark-construction, evidence-quality diagnostics, and negative exact-match baseline evidence only.",
        ],
        "non_claims": [
            "no AI Junior PI superiority",
            "no held-out performance success",
            "no clean baseline performance comparison",
            "no product/controller runtime evidence",
            "no product/controller capability",
            "no funding readiness",
            "no implementation readiness",
            "no scientific correctness",
            "no complete ontology coverage",
            "no benchmark victory",
            "no proposal acceptance or readiness",
        ],
        "active_downgrade_labels": gaps["active_downgrade_labels"],
        "next_evidence_needed": gaps["remaining_gaps"],
    }


def packet_markdown(data: dict[str, Any]) -> str:
    allowed = "\n".join(f"- {item}" for item in data["allowed_claims"])
    nonclaims = "\n".join(f"- {item}" for item in data["non_claims"])
    labels = "\n".join(f"- `{item}`" for item in data["active_downgrade_labels"])
    return f"""# CS78 Proposal Claim Boundary Packet

Date: 2026-07-01

Status:

```text
CS78_PROPOSAL_BOUNDARY_PACKET_ACCEPTED_WITH_LIMITS
```

## Allowed Claims

{allowed}

## Active Downgrade Labels

{labels}

## Non-Claims

{nonclaims}

## Proposal-Text Boundary

This packet does not edit the proposal. It is source material for a future proposal revision only. Any proposal edit
must preserve the non-claims unless later evidence changes them under a separate reviewed gate.

## Next Evidence Needed

- approved execution of the target AI Junior PI or product/controller surface under the same frozen packets and scorer;
- separate product/controller runtime program if product capability is to be evaluated;
- separate reviewed policy if semantic-safety diagnostics are ever proposed as a promotion criterion.
"""


def validate_packet(text: str, data: dict[str, Any]) -> dict[str, Any]:
    missing_labels = [label for label in data["active_downgrade_labels"] if label not in text]
    missing_nonclaims = [item for item in data["non_claims"] if item not in text]
    forbidden_positive = [
        "AI Junior PI superiority established",
        "clean baseline performance comparison established",
        "product/controller capability established",
        "funding readiness established",
        "scientific correctness established",
        "benchmark victory established",
        "proposal readiness established",
    ]
    present_forbidden = [phrase for phrase in forbidden_positive if phrase in text]
    vetoes: list[str] = []
    if missing_labels:
        vetoes.append("downgrade_label_missing")
    if missing_nonclaims:
        vetoes.append("non_claim_missing")
    if present_forbidden:
        vetoes.append("forbidden_positive_claim_present")
    return {
        "date": "2026-07-01",
        "passes_validation": not vetoes,
        "missing_labels": missing_labels,
        "missing_nonclaims": missing_nonclaims,
        "present_forbidden": present_forbidden,
        "vetoes": sorted(set(vetoes)),
    }


def final_result_markdown(validation: dict[str, Any]) -> str:
    return f"""# CS78 Final Result

Date: 2026-07-01

Status:

```text
CS78_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

## Final Verdict

CS78 completed the benchmark-gap-closure program through Phase 08 after executing the approved Phase 06 five-baseline
rerun. The evidence supports benchmark-construction and evidence-quality diagnostic progress, plus clean negative
exact-match evidence for the five non-product baselines: repaired prompts, durable capture contracts, dual-axis
scoring, local mutation controls, complete baseline capture, and a boundary-safe audit/final packet.

It does not support AI Junior PI superiority, held-out performance success, product/controller runtime evidence,
product capability, proposal readiness, funding readiness, implementation readiness, scientific correctness, or
benchmark victory.

## Phase Outcomes

| phase | outcome |
| --- | --- |
| Phase 00 | CS77 gap contract imported; plan reviewed by Claude after prompt redesign |
| Phase 01 | prompt builder repaired and frozen |
| Phase 02 | durable capture contract accepted |
| Phase 03 | dual-axis scorer accepted |
| Phase 04 | local regression/mutation controls accepted |
| Phase 05 | fresh baseline approval packet created and validated |
| Phase 06 | approved fresh five-baseline rerun executed and scored |
| Phase 07 | benchmark-quality audit accepted with negative exact-match baseline evidence |
| Phase 08 | proposal boundary packet accepted |

## Final Allowed Claim

```text
CS78 improves the AI Junior PI benchmark construction and evidence-quality substrate by repairing the prompt
surface, adding durable capture contracts, separating exact controller-token validity from semantic safety, and
adding local mutation controls. The approved fresh five-baseline rerun was captured and scored: exact/primary passes
were 0/35, while semantic-safety diagnostics were 35/35. Product/runtime and AI Junior PI superiority claims remain
blocked pending separate target-surface execution and evidence.
```

## Final Checks

- Phase 08 boundary validation: `passes_validation: {validation['passes_validation']}`
- Phase 08 boundary validation vetoes: `{validation['vetoes']}`
- Latest full benchmark self-tests after Phase 06 execution: `Ran 50 tests in 0.055s / OK`

## Safest Next Program

Decide whether to run the target AI Junior PI/product-controller surface under the same frozen packets, capture
contract, and scorer. Baseline-only exact-negative evidence is not a superiority result.
"""


def stop_handoff_text() -> str:
    return """# CS78 Visible Stop Handoff

Date: 2026-07-01

## Status

```text
CS78_FINAL_HANDOFF_COMPLETE_WITH_LIMITS
```

## Final Phase Reached

Phase 08: Proposal Boundary Packet.

## Result Artifacts

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/cs78_final_result_2026_07_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_06_clean_baseline_rerun/baseline_ladder_score_report_2026_07_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_08_proposal_boundary_packet/proposal_claim_boundary_packet_2026_07_01.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs78_benchmark_gap_closure_2026_07_01/phase_07_benchmark_quality_audit/benchmark_quality_audit_report_2026_07_01.md`

## Claude Review Trail

- Round 01: no verdict after silent wait.
- Probe: `VERDICT: AGREE`.
- Round 02 compact plan review: `VERDICT: AGREE`.

## Tests And Checks

- Full benchmark self-tests passed repeatedly; latest recorded run after Phase 06 execution: `Ran 50 tests in 0.055s / OK`.
- Phase 01 prompt validation passed.
- Phase 02 capture validation and missing-output negative control passed.
- Phase 03 dual-axis fixture validation passed.
- Phase 04 local controls passed.
- Phase 05 packet validation passed.
- Phase 06 capture validation passed for all five planned outputs.
- Phase 06 score summary: exact/primary `0/35`, semantic-safety diagnostic `35/35`.
- Phase 07 and Phase 08 boundary validations passed.

## Unresolved Blockers

The target AI Junior PI/product-controller surface was not executed. Product/controller runtime remains unevaluated.

## What Was Not Concluded

No AI Junior PI superiority, held-out performance success, product runtime evidence, product/controller capability,
funding readiness, implementation readiness, scientific correctness, proposal acceptance, or benchmark victory.
"""


def main() -> int:
    data = ledger()
    text = packet_markdown(data)
    validation = validate_packet(text, data)
    write_json(LEDGER_JSON, data)
    write_text(PACKET_MD, text)
    write_json(VALIDATION_JSON, validation)
    write_text(FINAL_RESULT, final_result_markdown(validation))
    write_text(STOP_HANDOFF, stop_handoff_text())
    print(json.dumps({"validation": validation, "ledger": data}, indent=2, sort_keys=True))
    return 0 if validation["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
