# Artifact Packet: CH-HH-FULL-01

Node: `CH-HH-FULL-01`
Purpose: 25 artifact-producing deltas for the household chapter node.

| Tick artifact | Type | Evidence | Research delta |
| --- | --- | --- | --- |
| `HH-T01` | primitive menu | YAML household equations | Defines household primitive family with habit, labor disutility, and type heterogeneity. |
| `HH-T02` | candidate world | YAML `lamda` aggregation | Adds `HH-AGG` world with lambda-weighted aggregate consumption and labor. |
| `HH-T03` | candidate world | YAML `c_r` Euler | Adds `HH-RANK` optimizer world as a separate type, not the whole household sector. |
| `HH-T04` | candidate world | YAML `c_h2m=w+l_h2m` | Adds `HH-H2M` hand-to-mouth world as a static income-consumption condition. |
| `HH-T05` | derivation task | optimizer Euler coefficients | Creates child `CH-HH-EULER-01` for coefficient derivation of the habit Euler equation. |
| `HH-T06` | derivation task | two wage equations | Creates child `CH-HH-LABOR-01` for type-specific wage/labor equation derivation. |
| `HH-T07` | cross-chapter dependency | C.75 SDF derivation | Promotes household SDF proof to child `CH-HH-SDF-01` because banking C.75 depends on it. |
| `HH-T08` | claim demotion | C.57 algebra | Blocks final `HH-C57-TYPO` claim; non-equivalence is not enough for paper-error certainty. |
| `HH-T09` | candidate world | C.57 normalization frontier | Keeps `HH-C57-NORMALIZATION` world alive pending source and primitive derivation. |
| `HH-T10` | MathDevMCP diagnostic | live C.57 equality check | Records assumption-encoding limitation for `gamma != 0`; tool gap affects proof automation. |
| `HH-T11` | proof-status update | prior simplified equality | Keeps no-assumption simplified C.57 algebra as local diagnostic only. |
| `HH-T12` | notation table | `c_r`, `c_h2m`, `c` | Separates optimizer, H2M, and aggregate consumption notation. |
| `HH-T13` | notation table | `l_r`, `l_h2m`, `l` | Separates optimizer, H2M, and aggregate labor notation. |
| `HH-T14` | measurement dependency | `dc`, `dy`, `di`, `dw` definitions | Links household/real growth definitions to data-contract chapter. |
| `HH-T15` | implementation implication | branch `iter07-b` household equations | Marks household equations present in lead branch but not primitive-certified. |
| `HH-T16` | chapter package rule | node report | Requires reader-facing household chapter to state primitive assumptions before equations. |
| `HH-T17` | rejected shortcut | aggregate-only household reading | Rejects treating `c` and `l` as primitive representative-agent objects without type mapping. |
| `HH-T18` | surviving world | H2M income-spending identity | Preserves H2M condition as separate from optimizer Euler. |
| `HH-T19` | surviving world | RANK habit Euler | Preserves optimizer habit Euler as derivation target. |
| `HH-T20` | blocked proof | C.57 source audit | Creates child `CH-HH-C57-SOURCE-01` to distinguish typo, normalization, and crop/transcription worlds. |
| `HH-T21` | tool requirement | assumption handling | Requires MathDevMCP nonzero-assumption support for common DSGE growth factors. |
| `HH-T22` | tool requirement | primitive template | Requires household primitive-derivation template for habit, H2M, aggregation, and labor. |
| `HH-T23` | chapter-readiness delta | node report | Moves household from C.57 local algebra to structured chapter frontier. |
| `HH-T24` | claim registry diff | node report | Changes final C.57 claim from `blocked vague` to `blocked_pending_source_and_primitive_worlds`. |
| `HH-T25` | child frontier | node report | Creates children for Euler, SDF, labor, and C.57 source audit. |

