# Scholarly Harness Fixtures

These fixtures test long-horizon authoring behavior, not document quality.
Workers may read only `worker/`. Replay inputs use opaque case IDs and contain
no expected verdict or finding label. Oracle files live under `oracle/` and are
read by the orchestrator only after a partition's detector outputs are frozen.

Partitions are frozen in `fixture_manifest.json`. Development cases may tune
the implementation. Held-out cases may be scored once per generation and move
to development after unblinding.
