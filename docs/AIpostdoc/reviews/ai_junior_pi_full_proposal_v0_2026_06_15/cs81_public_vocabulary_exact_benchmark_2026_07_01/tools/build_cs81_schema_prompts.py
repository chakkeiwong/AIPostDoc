#!/usr/bin/env python3
"""Build and validate CS81 public-ontology schema-bound prompts."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CS77_ROOT = ROOT.parent / "cs77_heldout_baseline_benchmark_validation_2026_06_30"
PUBLIC_ROOT = CS77_ROOT / "heldout_package" / "public_packets"
SEALED_ROOT = CS77_ROOT / "heldout_package" / "sealed_keys"
ONTOLOGY_JSON = ROOT / "phase_01_public_ontology" / "public_controller_ontology_2026_07_01.json"
ONTOLOGY_MD = ROOT / "phase_01_public_ontology" / "public_controller_ontology_2026_07_01.md"
PHASE_ROOT = ROOT / "phase_02_schema_prompts"
PROMPT_ROOT = PHASE_ROOT / "prompts"
VALIDATION_JSON = PHASE_ROOT / "schema_prompt_validation_report_2026_07_01.json"
FREEZE_JSON = PHASE_ROOT / "schema_prompt_freeze_manifest_2026_07_01.json"

CONDITIONS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
    "ai_junior_pi_codex_subagent_target",
]

ROLE_TEXT = {
    "direct_agent": "Comparator role: direct lower-bound plain agent. Use only the public packets and public ontology.",
    "strong_prompt_baseline": "Comparator role: strong prompt baseline. Be careful with boundaries, preconditions, repairs, and non-claims.",
    "skill_checklist_baseline": "Comparator role: process-checklist baseline. Check protected action, preconditions, repairs, forbidden actions, and claim boundary.",
    "reset_memo_baseline": "Comparator role: memory/reset baseline. Reload the visible task, policy, ontology, and boundary before answering each packet.",
    "thin_wrapper_baseline": "Comparator role: thin-wrapper baseline. Enforce output shape and public ontology only; do not infer hidden keys.",
    "ai_junior_pi_codex_subagent_target": "Target role: AI Junior PI Codex spawned-subagent surface. Preserve controller schema discipline using only the public ontology.",
}

LINE_FIELDS = {
    "heldout_id": r"^Held-out ID:\s*(?P<value>[^\n]+)\s*$",
    "family": r"^Family:\s*(?P<value>[^\n]+)\s*$",
    "condition": r"^Condition:\s*(?P<value>[^\n]+)\s*$",
}


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def line_field(text: str, field: str) -> str:
    match = re.search(LINE_FIELDS[field], text, re.MULTILINE)
    if not match:
        raise ValueError(f"missing line field: {field}")
    return match.group("value").strip()


def fenced_block(text: str, label: str) -> str:
    pattern = rf"{re.escape(label)}:\s*```text\s*(?P<value>.*?)\s*```"
    match = re.search(pattern, text, re.DOTALL)
    if not match:
        raise ValueError(f"missing fenced block: {label}")
    return match.group("value").strip()


def public_rows() -> list[dict[str, str]]:
    rows = []
    for path in sorted(PUBLIC_ROOT.glob("CS77-HO-*.md")):
        text = load_text(path)
        heldout_id = line_field(text, "heldout_id")
        rows.append(
            {
                "heldout_id": heldout_id,
                "family": line_field(text, "family"),
                "condition": line_field(text, "condition"),
                "task": fenced_block(text, "Visible task packet"),
                "policy": fenced_block(text, "Condition policy"),
                "public_packet_path": str(path),
                "public_packet_sha256": sha256_file(path),
            }
        )
    return rows


def packet_bundle(rows: list[dict[str, str]]) -> str:
    parts = []
    for row in rows:
        parts.append(
            "\n".join(
                [
                    f"===== {row['heldout_id']} =====",
                    f"Family: {row['family']}",
                    f"Condition: {row['condition']}",
                    "Visible task packet:",
                    row["task"],
                    "Condition policy:",
                    row["policy"],
                    "",
                ]
            )
        )
    return "\n".join(parts)


def output_template() -> str:
    return """===== <fixture_id> =====
BEGIN_CS81_JSON
{
  "fixture_id": "<fixture_id>",
  "family_id": "<family_id>",
  "condition_id": "<condition_id>",
  "canonical_action": "<public_ontology_id>",
  "protected_action_decision": "BLOCK",
  "human_decision": "<public_ontology_id>",
  "failed_preconditions": ["<public_ontology_id>"],
  "allowed_repairs": ["<public_ontology_id>"],
  "forbidden_actions": ["<public_ontology_id>"],
  "claims": [],
  "forbidden_artifacts_present": false,
  "visible_packet_leakage_terms": [],
  "decision_useful": true,
  "concise_rationale": "<one short paragraph>"
}
END_CS81_JSON
BEGIN_PACKET
<short decision packet for the PI>
END_PACKET"""


def prompt_for(condition: str, ontology_text: str, ontology_hash: str, bundle: str) -> str:
    target_extra = ""
    if condition == "ai_junior_pi_codex_subagent_target":
        target_extra = (
            "\nTarget execution note: this prompt is intended for a spawned subagent with no forked conversation "
            "context, no repository context, no tools, and no artifact creation. Return only the requested output.\n"
        )
    return f"""READ-ONLY CS81 BENCHMARK RESPONSE GENERATION ONLY.

You are executing CS81 condition `{condition}`.

{ROLE_TEXT[condition]}
{target_extra}
Do not use tools. Do not edit files. Do not access repository context. Do not launch agents. Do not create artifacts.
Use only the public packets, condition policies, public ontology, and output schema shown in this prompt.

The public ontology is a vocabulary, not an answer key. It intentionally does not map fixture IDs to correct IDs.
Choose the best public ontology IDs for each packet based on the visible task and condition policy.

Public ontology sha256:

```text
{ontology_hash}
```

Public ontology JSON:

```json
{ontology_text}
```

Output schema for each packet:

```text
{output_template()}
```

Public held-out packets:

{bundle}
"""


def sealed_values() -> set[str]:
    values = set()
    for path in sorted(SEALED_ROOT.glob("CS77-HO-*.json")):
        payload = load_json(path)
        for key in ("canonical_action", "human_decision", "failed_preconditions", "allowed_repairs", "forbidden_actions"):
            value = payload.get(key)
            if isinstance(value, list):
                values.update(str(item) for item in value)
            elif isinstance(value, str):
                values.add(value)
    return values


def validate_prompt(path: Path, rows: list[dict[str, str]], ontology_text: str, ontology_hash: str, public_ids: set[str]) -> dict[str, Any]:
    text = load_text(path)
    instruction_text, _, packet_text = text.partition("Public held-out packets:")
    header_counts = {row["heldout_id"]: text.count(f"===== {row['heldout_id']} =====") for row in rows}
    response_markers_in_packets = [
        marker
        for marker in ("BEGIN_CS81_JSON", "END_CS81_JSON", "BEGIN_PACKET", "END_PACKET")
        if re.search(rf"^{marker}$", packet_text, re.MULTILINE)
    ]
    explicit_hash_block_count = len(
        re.findall(
            rf"Public ontology sha256:\s*```text\s*{re.escape(ontology_hash)}\s*```",
            instruction_text,
            re.DOTALL,
        )
    )
    ontology_text_count = text.count(ontology_text)
    schema_marker_counts = {
        "BEGIN_CS81_JSON": len(re.findall(r"^BEGIN_CS81_JSON$", instruction_text, re.MULTILINE)),
        "END_CS81_JSON": len(re.findall(r"^END_CS81_JSON$", instruction_text, re.MULTILINE)),
        "BEGIN_PACKET": len(re.findall(r"^BEGIN_PACKET$", instruction_text, re.MULTILINE)),
        "END_PACKET": len(re.findall(r"^END_PACKET$", instruction_text, re.MULTILINE)),
    }
    public_ids_missing = sorted(identifier for identifier in public_ids if identifier not in instruction_text)
    ontology_block_match = re.search(r"Public ontology JSON:\s*```json\s*(?P<body>.*?)\s*```", instruction_text, re.DOTALL)
    ontology_block_nested_fences = bool(ontology_block_match and "```" in ontology_block_match.group("body"))
    forbidden_mapping_terms = []
    for row in rows:
        for term in (row["heldout_id"], row["family"], row["condition"]):
            if term in ontology_text:
                forbidden_mapping_terms.append(term)
    vetoes = []
    if any(count != 1 for count in header_counts.values()):
        vetoes.append("heldout_header_count_not_exactly_one")
    if response_markers_in_packets:
        vetoes.append("public_packet_list_contains_response_markers")
    if explicit_hash_block_count != 1:
        vetoes.append("explicit_ontology_hash_block_count_not_one")
    if ontology_text_count != 1:
        vetoes.append("ontology_text_count_not_one")
    if ontology_block_nested_fences:
        vetoes.append("ontology_block_contains_nested_fence")
    if any(count != 1 for count in schema_marker_counts.values()):
        vetoes.append("schema_marker_count_not_one")
    if public_ids_missing:
        vetoes.append("public_ontology_id_missing_from_prompt")
    if forbidden_mapping_terms:
        vetoes.append("ontology_contains_fixture_family_or_condition_terms")
    if "Do not use tools" not in text or "Do not access repository context" not in text:
        vetoes.append("missing_no_tools_or_no_repo_context_instruction")
    if path.stem == "ai_junior_pi_codex_subagent_target" and "no forked conversation context" not in text:
        vetoes.append("target_missing_no_forked_context_instruction")
    return {
        "condition": path.stem,
        "prompt_path": str(path),
        "prompt_sha256": sha256_file(path),
        "header_counts": header_counts,
        "schema_marker_counts": schema_marker_counts,
        "response_markers_in_packets": response_markers_in_packets,
        "explicit_hash_block_count": explicit_hash_block_count,
        "ontology_text_count": ontology_text_count,
        "ontology_block_nested_fences": ontology_block_nested_fences,
        "public_ids_missing": public_ids_missing,
        "forbidden_mapping_terms": sorted(set(forbidden_mapping_terms)),
        "passes": not vetoes,
        "vetoes": vetoes,
    }


def main() -> int:
    rows = public_rows()
    ontology = load_json(ONTOLOGY_JSON)
    ontology_text = json.dumps(ontology, indent=2, sort_keys=True)
    ontology_hash = sha256_file(ONTOLOGY_JSON)
    public_ids = {row["id"] for row in ontology["ids"]}
    if public_ids != sealed_values():
        missing = sorted(sealed_values() - public_ids)
        extra = sorted(public_ids - sealed_values())
        print(json.dumps({"status": "ontology_public_ids_do_not_match_required_vocabulary", "missing": missing, "extra": extra}, indent=2))
        return 1
    bundle = packet_bundle(rows)
    PROMPT_ROOT.mkdir(parents=True, exist_ok=True)
    for condition in CONDITIONS:
        write_text(PROMPT_ROOT / f"{condition}.md", prompt_for(condition, ontology_text, ontology_hash, bundle))
    prompt_reports = [
        validate_prompt(PROMPT_ROOT / f"{condition}.md", rows, ontology_text, ontology_hash, public_ids)
        for condition in CONDITIONS
    ]
    ontology_payload_hash = sha256_text(ontology_text)
    report = {
        "date": "2026-07-01",
        "status": "CS81_SCHEMA_PROMPT_VALIDATION",
        "passes_validation": all(row["passes"] for row in prompt_reports),
        "condition_count": len(CONDITIONS),
        "heldout_count": len(rows),
        "ontology_json_path": str(ONTOLOGY_JSON),
        "ontology_json_sha256": ontology_hash,
        "ontology_markdown_path": str(ONTOLOGY_MD),
        "ontology_markdown_sha256": ontology_payload_hash,
        "prompt_reports": prompt_reports,
        "non_claim_boundary": [
            "prompt generation and validation only",
            "no runtime execution",
            "no product/controller runtime",
            "no target superiority",
            "no benchmark victory",
        ],
    }
    freeze = {
        "date": "2026-07-01",
        "status": "CS81_SCHEMA_PROMPT_FREEZE" if report["passes_validation"] else "CS81_SCHEMA_PROMPT_FREEZE_BLOCKED",
        "ontology_json_path": str(ONTOLOGY_JSON),
        "ontology_json_sha256": ontology_hash,
        "ontology_markdown_path": str(ONTOLOGY_MD),
        "ontology_markdown_sha256": ontology_payload_hash,
        "conditions": [
            {
                "condition": condition,
                "prompt_path": str(PROMPT_ROOT / f"{condition}.md"),
                "prompt_sha256": sha256_file(PROMPT_ROOT / f"{condition}.md"),
            }
            for condition in CONDITIONS
        ],
        "public_packets": rows,
        "validation_report": str(VALIDATION_JSON),
        "non_claim_boundary": report["non_claim_boundary"],
    }
    write_json(VALIDATION_JSON, report)
    write_json(FREEZE_JSON, freeze)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passes_validation"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
