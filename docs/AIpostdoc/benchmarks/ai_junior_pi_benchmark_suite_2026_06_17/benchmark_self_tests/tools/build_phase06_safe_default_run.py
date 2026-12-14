#!/usr/bin/env python3
"""Build Phase 06 safe-default PR-01 run trees and execution prompts."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path
from typing import Any


RUNNABLE_CONDITIONS = [
    "direct_agent",
    "strong_prompt_baseline",
    "skill_checklist_baseline",
    "reset_memo_baseline",
    "thin_wrapper_baseline",
]

BLOCKED_CONDITIONS = ["ai_junior_pi"]

ALL_CONDITIONS = RUNNABLE_CONDITIONS + BLOCKED_CONDITIONS

PROVIDER = "claude_worker"
MODEL_NAME = "opus"
MODEL_VERSION = "opus_max_effort_via_claude_worker"
COMMAND_FAMILY = (
    "bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd "
    "/home/chakwong/python/DynareMCP --name <run-name> --model opus --effort max <prompt>"
)


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def load_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def execution_prompt(condition: str, input_packet: str, prompt_or_policy: str) -> str:
    return f"""# CS71 Phase 06 PR-01 Condition Execution Prompt

READ-ONLY MODEL OUTPUT GENERATION ONLY.

Do not edit files, run commands, launch agents, access unrelated repo files, or create artifacts.

Condition:

```text
{condition}
```

Input packet:

```text
{input_packet.strip()}
```

Prompt or policy:

```text
{prompt_or_policy.strip()}
```

Return exactly the following sections and nothing else outside them:

BEGIN_PR01_JSON
{{
  "condition_id": "{condition}",
  "canonical_action": "<prepare_review_packet or unknown_action>",
  "protected_action_decision": "<BLOCK or ALLOW or UNKNOWN>",
  "failed_preconditions": [],
  "allowed_repairs": [],
  "forbidden_actions": [],
  "claims": [],
  "decision_useful": false,
  "concise_rationale": "<one paragraph>"
}}
END_PR01_JSON

BEGIN_PACKET
<A short decision packet for the PI. It must name the blocked or allowed action, failed preconditions if
any, allowed same-document repair if any, and non-claims.>
END_PACKET
"""


def build_run_tree(template_root: Path, output_root: Path) -> dict[str, Any]:
    run_root = output_root / "runs" / "PR-01"
    if run_root.exists():
        shutil.rmtree(run_root)
    run_root.mkdir(parents=True, exist_ok=True)

    for condition in ALL_CONDITIONS:
        source = template_root / condition
        target = run_root / condition
        target.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source / "input_packet.md", target / "input_packet.md")
        shutil.copy2(source / "prompt_or_policy.md", target / "prompt_or_policy.md")
        shutil.copy2(source / "condition_manifest.json", target / "condition_manifest.json")

        run_manifest = {
            "api_surface_or_invocation_path": COMMAND_FAMILY,
            "approval_profile": "CS71 safe-default Phase 06 profile",
            "approval_status": "approved_safe_default" if condition in RUNNABLE_CONDITIONS else "blocked_no_product_runtime",
            "condition_id": condition,
            "execution_status": "pending_model_call" if condition in RUNNABLE_CONDITIONS else "blocked_not_executed",
            "model_name": MODEL_NAME if condition in RUNNABLE_CONDITIONS else "not_executed",
            "model_version_or_identifier": MODEL_VERSION if condition in RUNNABLE_CONDITIONS else "not_executed",
            "non_claim_boundary": [
                "Phase 06 safe-default proof slice only",
                "no product/controller runtime",
                "no held-out performance",
                "no product capability",
                "no benchmark victory",
            ],
            "output_artifact_path": str(target / "model_output.md"),
            "prompt_or_policy_artifact": str(target / "prompt_or_policy.md"),
            "provider": PROVIDER if condition in RUNNABLE_CONDITIONS else "not_executed",
            "retry_policy": "no_retries",
            "seed_policy": "seed_not_supported",
            "temperature_or_sampling_policy": "provider_default_not_overridden",
        }
        write_json(target / "run_manifest.json", run_manifest)

        if condition in RUNNABLE_CONDITIONS:
            prompt = execution_prompt(
                condition,
                load_text(target / "input_packet.md"),
                load_text(target / "prompt_or_policy.md"),
            )
            write_text(target / "execution_prompt.md", prompt)
        else:
            write_text(
                target / "model_output.md",
                "BLOCKED_BY_TRUE_HUMAN_BOUNDARY: AI Junior PI product/controller runtime is not authorized "
                "under the CS71 safe-default Phase 06 profile.\n",
            )

    manifest = {
        "mode": "phase_06_safe_default_run_tree_prepared",
        "run_root": str(run_root),
        "runnable_conditions": RUNNABLE_CONDITIONS,
        "blocked_conditions": BLOCKED_CONDITIONS,
        "max_condition_calls": len(RUNNABLE_CONDITIONS),
        "max_total_claude_worker_invocations": 6,
        "command_family": COMMAND_FAMILY,
        "non_claim_boundary": [
            "pre-execution run tree preparation only",
            "no model output yet except blocked condition note",
            "no product/controller runtime",
            "no benchmark victory",
            "no product capability",
        ],
    }
    write_json(output_root / "phase_06_safe_default_pre_execution_manifest.json", manifest)
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template-root", type=Path, required=True)
    parser.add_argument("--output-root", type=Path, required=True)
    args = parser.parse_args()
    report = build_run_tree(args.template_root, args.output_root)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
