# CS78 Capture Manifest Schema

Every future model, subagent, or Claude-agent runtime condition must have one manifest before execution and
the same manifest must be completed after execution before scoring.

## Required Fields

- `capture_manifest_version`
- `capture_id`
- `condition_id`
- `execution_status`
- `approval_status`
- `provider_or_surface`
- `model_or_worker`
- `command_family`
- `prompt_path`
- `prompt_sha256`
- `planned_output_path`
- `output_capture_status`
- `output_sha256`
- `retry_policy`
- `call_cap`
- `operator`
- `created_at`
- `non_claim_boundary`

## Fail-Closed Rules

- A completed condition without a captured output file fails.
- A completed condition whose output hash does not match the manifest fails.
- A condition with a missing prompt hash, command family, provider/surface, or non-claim boundary fails.
- Missing capture is neither success evidence nor failure evidence; it is an evidence-quality blocker.
- Product/controller runtime remains out of scope unless separately approved.
