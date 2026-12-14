# Long-Horizon Scholarly Harness Repair Result

Date: 2026-07-20

Status: `R0_R4_COMPLETE_R5_AUTHORIZATION_PENDING`

## Decision

The reusable harness engineering and scholarly-contract repair is complete
through deterministic preflight. The next model-backed comparison is not
authorized by this result. It requires a new explicit authorization for the
frozen worst-case ceiling of 74 configured Codex attempts.

## Problems Repaired

- Retry attempts previously reused one logical action directory and could
  overwrite raw outputs, event streams, manifests, and pre-state. Revised v2
  attempts use immutable `attempt-0001`, `attempt-0002`, and so on, with
  attempt IDs and durable database records.
- Recovery previously assumed the legacy flat directory. It now selects the
  latest recorded attempt directory and restores that attempt's pre-state.
- The contract previously bound only its own hash. Revised v2 binds a checked
  implementation-surface manifest and rejects implementation drift.
- Budget feasibility was reactive. Revised v2 reserves mandatory actions,
  conditional C2 actions, six fresh retries, and two failure allowance calls
  before launch: `62 + 4 + 6 + 2 = 74`.
- Packet paths are attempt-specific in v2; packet bytes cannot be silently
  replaced at an existing immutable path.
- The f101 mechanism fixture previously nested direct and network stories,
  used a static price relation for timing, changed the exposure object, omitted
  shock-history conditions, and used an undefined benchmark rule. `h7r2`
  distinguishes direct-only, restricted-support propagation, coexistence, and
  observational equivalence; defines a pre-event exposure estimand, dynamic
  price/timing law, separate shock-history conditions, named tolerances and
  checks, and source/local-proposal boundaries.

## Frozen Evidence

| Artifact | Result |
| --- | --- |
| `tests/fixtures/scholarly_harness/h7r2/h7_contract.json` | v2 contract accepted; hash `0f71ceec6106e3757d06c8cfb3a7b4ab4b8f3e267b0aa67e10ad337accef6591` |
| Revised implementation manifest | hash `4c6a6d1cff29f588a35afc797154d564aa1f11349f57a855d403eefb60456abc` |
| f101 TeX/PDF | `d1f218ae1e8aa8daf4fcd0038dbdb0c20e324e80de23e4cc2a3b92cfb93302db` / `4759dfc57a43dbfdd7cb2bc9cf00e000e5d80805aa3ae3dbac3a65b9463c12c0` |
| f102 TeX/PDF | `5d0c2768f33c242840e4b48d1ceec000f1102fa0db2f8af385bd1982695437b4` / `88d25fbccd65d2944265b22285682995ce73b90ae051b3bed8632a12944fd04c` |
| Deterministic preflight | `/tmp/scholarly_harness_h7r2_preflight`, `66` scheduled actions, `0` model calls, worst-case `74`, feasible `true` |
| Focused/full tests | `55 passed` in `tests/scholarly_harness` |
| Surface audits | f101 and f102 deterministic audits completed; findings remain diagnostics, not readability certification |
| LaTeX build | f101 fixture build passed; f102 source compiled in a clean temporary directory to 11 pages. Its frozen PDF hash remains the contract artifact; regenerated PDF metadata differs by build time. |
| Mission validators | Both accepted |

## Scientific And Reader Boundary

The revised f101 fixture is a harness test artifact, not a claim about the
industry-DSGE dossier. Its source-grounded statements are explicitly separated
from local synthetic equations, proposed estimands, and proposed benchmark
checks. No live dossier file was edited, and no DSGE/Dynare build, calibration,
simulation, estimation, or model authoring was performed.

The deterministic suite proves engineering behavior only. It does not prove
that a future model worker will write readable prose, classify mechanisms
correctly, preserve all source meaning, or outperform a baseline. Page counts,
surface warnings, compilation, packet completion, and test counts are not
promotion evidence.

## Authorization Boundary

The next action is a human decision: authorize or decline a new v2 comparison
with the exact frozen ceiling of 74 attempts. The historical 66-call H7
authorization does not transfer. If authorized, execution must use a new run
directory and the unchanged v2 contract/implementation manifest. If declined,
the engineering repair remains the accepted endpoint and no model claim is
made.
