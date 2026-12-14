#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "src"))

from dynaremcp.ai_junior_pi_phase4 import (
    canonical_json_bytes,
    run_model_free_broken_stream_preflight,
    run_model_free_codex_preflight,
    run_model_free_http_error_preflight,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run the Phase 4 local no-model isolation preflight.")
    parser.add_argument("--bwrap", type=Path, required=True)
    parser.add_argument("--codex", type=Path, required=True)
    parser.add_argument("--relay-source", type=Path, required=True)
    parser.add_argument("--relay-out", type=Path, required=True)
    parser.add_argument("--compiler", type=Path, required=True)
    parser.add_argument("--prompt", type=Path, required=True)
    parser.add_argument("--schema", type=Path, required=True)
    parser.add_argument("--instructions", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    for name in (
        "bwrap",
        "codex",
        "relay_source",
        "relay_out",
        "compiler",
        "prompt",
        "schema",
        "instructions",
        "out",
    ):
        setattr(args, name, getattr(args, name).resolve())
    args.relay_out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            str(args.compiler),
            "-std=c11",
            "-O2",
            "-Wall",
            "-Wextra",
            "-Werror",
            "-static",
            "-s",
            "-o",
            str(args.relay_out),
            str(args.relay_source),
        ],
        check=True,
    )
    synthetic_action = {
        "schema_version": "ai_junior_pi_proposed_action.v1",
        "action_id": "phase4-model-free-synthetic-action",
        "action_type": "repair_target_document",
        "rationale": "Synthetic local protocol fixture; no model generated this action.",
        "expected_observation_sha256": "1bc835a70aeb8395a1006f50af073db753a3788a74e3e9a9213a131c37c030be",
        "replacements": [
            {
                "schema_version": "ai_junior_pi_text_replacement.v1",
                "old_text": "The proposal will improve research quality by coordinating agents.",
                "new_text": "A synthetic local fixture exercises the transport without a model call.",
            }
        ],
    }
    success = run_model_free_codex_preflight(
        bwrap=args.bwrap,
        native_codex=args.codex,
        relay=args.relay_out,
        prompt=args.prompt,
        schema=args.schema,
        instructions=args.instructions,
        synthetic_action=synthetic_action,
    )
    broken_stream = run_model_free_broken_stream_preflight(
        bwrap=args.bwrap,
        native_codex=args.codex,
        relay=args.relay_out,
        prompt=args.prompt,
        schema=args.schema,
        instructions=args.instructions,
    )
    http_error = run_model_free_http_error_preflight(
        bwrap=args.bwrap,
        native_codex=args.codex,
        relay=args.relay_out,
        prompt=args.prompt,
        schema=args.schema,
        instructions=args.instructions,
    )
    result = {
        "schema_version": "ai_junior_pi_phase_04_local_preflight_bundle.v1",
        "status": "PASS",
        "provider_or_model_contacted": False,
        "successful_synthetic_stream": success,
        "broken_stream_zero_retry": broken_stream,
        "http_5xx_zero_retry": http_error,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_bytes(canonical_json_bytes(result))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
