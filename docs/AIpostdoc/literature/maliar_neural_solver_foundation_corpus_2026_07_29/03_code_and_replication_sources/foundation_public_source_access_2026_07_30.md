# Foundation Public-Source Access Record

Retrieval date: 2026-07-30
Scope: bounded official/author code lookup for foundation-role selection.

## Dynare New Keynesian Sources

Official repository: `https://git.dynare.org/Dynare/dynare.git`

Pinned master revision inspected:
`03c0610fb0c51ea45005539c048ec00d69c04b32`.

| Source | Stable URL | Retrieved SHA-256 | Inspection result |
| --- | --- | --- | --- |
| Galí (2015) basic NK example | `https://git.dynare.org/Dynare/dynare/-/raw/03c0610fb0c51ea45005539c048ec00d69c04b32/examples/estimation/gali_2015.mod` | `2ca3b3c80aa981608e4ee1161ce6c911948525fdcad1d78ca4042f4c9d17cde5` | Equations and comments inspected; source identifies Galí (2015), Chapter 3, and Johannes Pfeifer/Dynare implementation |
| Fernández-Villaverde baseline NK example | `https://git.dynare.org/Dynare/dynare/-/raw/03c0610fb0c51ea45005539c048ec00d69c04b32/examples/stochastic_simulations/nk_baseline.mod` | `6502af1984de8562b295107e4a934f0a042f0fed5b70bd957c0f9198be538c7d` | Nonlinear medium-scale estimated NK model; too different and too large for the local SmallNK identity claim |
| Dynare examples documentation | `https://www.dynare.org/manual/examples.html` | `12469d466c579101e62102d4832290591a331a630a019cf813cc6d79f9a77cb9` | Confirms the provenance and intended role of `gali_2015.mod` and `nk_baseline.mod` |

The official Galí model contains a log-linear NK Phillips curve, dynamic IS
curve, Taylor rule, natural-rate and natural-output definitions, and three
shock processes. Local SmallNK shares the first three equation families but
uses a different two-state reduction and a different Taylor-rule output
object. It is therefore related code, not a same-model reference.

## DEQN Analytical Source

Official author repository:
`https://github.com/sischei/DeepEquilibriumNets`.

Pinned revision inspected:
`6b34fad66f3300a20bd97a715bd00428394d3ac1`.

| Source | Stable URL | Retrieved SHA-256 | Inspection result |
| --- | --- | --- | --- |
| Analytical model implementation | `https://raw.githubusercontent.com/sischei/DeepEquilibriumNets/6b34fad66f3300a20bd97a715bd00428394d3ac1/code/python-scripts/analytic/Analytic_tf1.py` | `82989d3f6bc2e380ff28f14ee6e06d359394a1ca214f269d6b761e36f23909b5` | Economic residual, simulation-refresh training, analytical saving rule, and policy comparison inspected |
| Analytical model README | `https://raw.githubusercontent.com/sischei/DeepEquilibriumNets/6b34fad66f3300a20bd97a715bd00428394d3ac1/code/python-scripts/analytic/README.md` | `d2300dd5245e19080fac4b5cf49689cb1b681493ee58dabec1ae64dae4789887` | Confirms Krueger--Kubler/Huffman provenance and analytical-solution purpose |
| Repository README | local `deep_equilibrium_nets_README.md` | `596d9211b967b0a27b505a31aa6b892f5a5a67cc828c7dd8b0ece13083dd0acf` | Author-described examples and runtime instructions captured |
| Benchmark model source | local `deep_equilibrium_nets_benchmark.py` | `4ea6838f7cf1774aafce24c834eac9dab87a143ae5b51c2cc254ffe7678a9cf2` | Benchmark residual, constraint, episode-refresh, and training structure captured |

## Retrieval Limits

Two guessed GitHub paths returned HTTP 404, and unauthenticated GitHub code
search returned HTTP 401. These failures were route failures only. They do not
support a claim that relevant source code is absent. Official Dynare GitLab and
the immutable DEQN author repository supplied the needed evidence.

No retrieved code was executed. Source availability and author provenance do
not establish numerical correctness.
