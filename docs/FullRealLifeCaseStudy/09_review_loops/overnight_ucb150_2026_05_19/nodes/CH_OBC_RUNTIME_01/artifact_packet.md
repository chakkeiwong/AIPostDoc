# Artifact Packet: CH-OBC-RUNTIME-01

Node: `CH-OBC-RUNTIME-01`
Purpose: 25 artifact-producing deltas for the OBC/lower-bound semantics node.

| Tick artifact | Type | Evidence | Research delta |
| --- | --- | --- | --- |
| `OBC-T01` | source witness | YAML `constrained: [r]` | Identifies `r` as the constrained variable, not merely an ordinary policy-rate variable. |
| `OBC-T02` | source witness | YAML `constraint: r = rn` | Classifies `r=rn` as source-level placeholder world when read with constrained metadata. |
| `OBC-T03` | source witness | YAML `x_bar` parafunc | Identifies `x_bar` as the lower-bound object. |
| `OBC-T04` | typed contract | node report | Defines fields constrained variable, shadow policy object, bound object, equations, inequalities, and runtime gate. |
| `OBC-T05` | candidate ranking | `bgs-branch-iter09-obc-placeholder` | Ranks placeholder fixture as most source-faithful but runtime-unvalidated. |
| `OBC-T06` | candidate ranking | `bgs-branch-iter09-obc-product` | Ranks product-zero fixture as equality-only complementarity witness. |
| `OBC-T07` | candidate ranking | `bgs-branch-iter09-obc-max` | Ranks literal max fixture as semantic benchmark, not linear Dynare implementation. |
| `OBC-T08` | proof-status update | MathDevMCP product-zero under `r=xbar` | Records assumption-substitution failure as tool gap; does not refute algebra. |
| `OBC-T09` | proof-status update | MathDevMCP product-zero under `r=rn` | Records same assumption-substitution failure for nonbinding regime. |
| `OBC-T10` | claim demotion | product-zero fixture | Demotes product-zero residual from runtime semantics to equality-only witness because inequalities are absent. |
| `OBC-T11` | claim demotion | placeholder fixture | Demotes `r=rn` from unconstrained policy law to pydsge-placeholder candidate. |
| `OBC-T12` | runtime blocker | forbidden pydsge execution | Keeps runtime badge blocked because pydsge/external runtime is out of scope. |
| `OBC-T13` | implementation blocker | no local OBC inspector | Keeps Dynare OBC badge blocked until typed inspector exists. |
| `OBC-T14` | QE implication | YAML QE feedback equations | Links OBC gap `r-rn` to QE feedback rules; OBC is not isolated. |
| `OBC-T15` | regime split | complementarity contract | Creates binding regime world `r=x_bar, rn<=x_bar` as candidate child. |
| `OBC-T16` | regime split | complementarity contract | Creates nonbinding regime world `r=rn, rn>=x_bar` as candidate child. |
| `OBC-T17` | rejected shortcut | global `r=rn` closure | Rejects using `r=rn` as global closure for lower-bound analysis. |
| `OBC-T18` | rejected shortcut | global `r=x_bar` closure | Rejects using `r=x_bar` as global closure outside binding regime. |
| `OBC-T19` | no-mod decision | existing OBC fixtures | No new `.mod` file needed; the problem is runtime semantics, not missing fixture coverage. |
| `OBC-T20` | tool requirement | OBC contract | Adds `typed_obc_contract` requirement for DynareMCP and MathDevMCP. |
| `OBC-T21` | tool requirement | MathDevMCP limitation | Adds `assumption_rewrite_contract` requirement for equality assumptions. |
| `OBC-T22` | badge update | mod badge ladder | Keeps OBC runtime badge `blocked` with evidence path to this packet. |
| `OBC-T23` | chapter-readiness delta | node report | OBC chapter remains math-semantics accepted, runtime blocked. |
| `OBC-T24` | child frontier | node report | Creates children for inspector, regime derivation, QE gap link, and assumption rewrite. |
| `OBC-T25` | claim registry diff | node report | Changes OBC status to `typed_contract_admitted_runtime_blocked`. |

