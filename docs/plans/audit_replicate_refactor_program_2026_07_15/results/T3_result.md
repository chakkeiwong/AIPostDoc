# T3 Aguiar Witness Result

Date: 2026-07-15  
Status: `PASS_REPLAY_REPRODUCIBLE_RAW_EXTRACTION_LIMIT_RETAINED`  
Git baseline: `9e26921acb621f5edda190412b7b90fb360a8169`

## Evidence Contract Result

A compact 20 KB package-local witness now preserves the accepted Aguiar-
Gopinath decision-rule matrices, augmented state, named metadata, source
artifact hashes, upstream recurrence and cross-seed validation records, grid
ledger, ten point moments, comparisons, and scientific nonclaims.

The witness lives under `src/dynaremcp/audit/cases/data/`. The protected AI
Postdoc tree was read but not modified.

The replay recomputes the source-defined spectral equations at grid sizes 512,
1024, 2048, and 4096 and verifies every stored moment to absolute tolerance
`1e-12`. It independently checks matrix derivation, named parameters,
ordering, stability, and a discrete-Lyapunov residual.

## Repair Loop

The first replay treated JSON object insertion order as the moment-row order.
Canonical JSON sorts object keys, so that representation was not durable. The
witness schema now carries an explicit `moment_names` list, while moment maps
are validated by exact key set. No matrix, parameter, target, tolerance, or
scientific conclusion changed.

## Checks

Focused working-tree command:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src PYTHONDONTWRITEBYTECODE=1 \
  python3 -m pytest -q \
  tests/test_audit_aguiar_gopinath_witness.py \
  tests/test_audit_core_architecture.py
```

Result: `8 passed in 0.34s`.

The same tests passed from a fresh tar archive candidate: `8 passed in 0.40s`.

| Artifact | SHA-256 |
| --- | --- |
| compact witness | `d78e335d5d5540fe351593633964024a0c188676346c5f05cb2e50cb76d8f06d` |
| replay implementation | `3e03194950be68364215fdab8ca91b1b1a49f09e96c29cd0217019704ca412dc` |
| witness generator | `c9fdecdfb45c1a45ebffb61d00ca2be50d0d42bce976914fbf130e34d7c58ad2` |

## Boundaries

This result establishes reproducibility of the promoted extracted matrices and
deterministic point-moment replay. It does not make the ignored raw MAT files
available, rerun the 99,999-transition recurrence check, rerun ten-seed
identity, execute a model, recover delta-method standard errors, or establish
complete Table 5 replication.

T4 may begin.
