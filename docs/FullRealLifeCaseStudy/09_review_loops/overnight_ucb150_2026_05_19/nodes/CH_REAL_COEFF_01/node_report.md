# Node Report: CH-REAL-COEFF-01

Node: `CH-REAL-COEFF-01`
Primary family: Real-side C.58-C.68
Target chapter: Investment, capital, price, wage, and real-side normalization block
Target class: `chapter_package`
Disposition: `expanded_with_coefficient_children`

## Research Question

Can the real-side chapter move from broad proof debt to a structured coefficient-proof frontier for
investment, capital accumulation, price Calvo, wage Calvo, and utilization/production equations?

## Source Witnesses

1. YAML lines 16-25: utilization, marginal product, effective capital, investment Euler, and real
   return on capital.
2. YAML lines 37-45: aggregate resource, production, price Phillips curve, wage Phillips curve, and
   capital accumulation.
3. YAML lines 79-107: flexible-economy analogues and output-gap definition.
4. UCB100 node reports admitted investment/Calvo templates but kept coefficient matching open.
5. Phase 4 real-side frontier documents branch `iter06-a/b/c` as diagnostic closure slices, not
   final proof.

## Artifact Deltas

### REAL-DELTA-01: Real-Side Chapter Split

The chapter is split into five proof families: investment Euler, capital/return/utilization,
resource/production, price Calvo, and wage Calvo. This prevents "real-side proof debt" from staying
a single vague blocker.

### REAL-DELTA-02: Investment Euler Object

YAML investment Euler has lagged investment, expected future investment, and Tobin's-q terms scaled
by `1/(1+betabar*gamma)` and `1/(gamma^2*phiss)`. This is a source-backed coefficient target, not
yet a primitive proof.

### REAL-DELTA-03: Capital Accumulation Object

YAML capital accumulation links `k`, `k(-1)`, `i`, and investment shock terms through `k_1` and
`phiss`. This is a second coefficient-proof target downstream of investment adjustment cost.

### REAL-DELTA-04: Effective Capital Normalization

`keff = k(-1)+cap` separates physical capital from utilization. This is a notation anchor for
capital return and production equations.

### REAL-DELTA-05: Utilization-MPK Pair

`mpk = psi/(1-psi)*cap` and `mpk = w+l-keff` form a utilization/marginal-product pair. A chapter
proof must explain why both are present and what normalization they impose.

### REAL-DELTA-06: Capital Return Equation

The return equation combines marginal-cost/output terms, depreciation, Tobin's q, and lagged q. It
cannot be accepted merely from source alignment; it needs coefficient derivation or citation.

### REAL-DELTA-07: Resource Constraint

The resource equation uses steady-state shares `C_Y`, `I_Y`, government spending, and utilization
cost term `rkky*cap`. This creates a normalization child node.

### REAL-DELTA-08: Production Function

The production equation uses `Phi_p`, capital share `alpha`, effective capital, labor, and
technology. The chapter must distinguish production normalization from resource accounting.

### REAL-DELTA-09: Price Phillips Curve

The price Phillips equation uses lagged inflation, expected inflation, marginal cost, and shock
terms. The coefficient target is tied to `kappa`, `zeta_p`, `epsilon`, `betabar`, and `gamma`.

### REAL-DELTA-10: Wage Phillips Curve

The wage equation includes lagged wage, expected wage, inflation indexation terms, the wage markup
gap `(wh-w)`, and a wage shock. The coefficient target is tied to `kappa_w`, `zeta_w`, `lamb_w`,
`epsilon`, `betabar`, and `gamma`.

### REAL-DELTA-11: Flexible-Economy Analogue

The flexible block mirrors actual-side capital, investment, production, and household objects. It
is needed for `y_gap = y-yf` but is not a shortcut to full real-side proof.

### REAL-DELTA-12: Output Gap Dependency

The Taylor rule depends on `y_gap`; therefore real-side flexible-output closure is upstream of
policy-rule interpretation.

### REAL-DELTA-13: Branch Iter06-a Role

`iter06-a` is a shock-process replacement microscope. It tests witnessed shock processes, not
real-side closure.

### REAL-DELTA-14: Branch Iter06-b Role

`iter06-b` is an actual-side real closure slice. It should be used to test investment/return/price
source alignment while leaving boundary drivers explicit.

### REAL-DELTA-15: Branch Iter06-c Role

`iter06-c` adds flexible-output closure and output gap. It is a diagnostic frontier for policy
linkage, not full flexible-equilibrium proof.

### REAL-DELTA-16: Rejected Shortcut

The shortcut "diagnostic branch parses, therefore real-side chapter is proven" is rejected.

### REAL-DELTA-17: Investment Child

Create child `CH-REAL-INVESTMENT-FOC-01` to derive investment Euler and capital accumulation
coefficients from adjustment-cost primitives.

### REAL-DELTA-18: Price Calvo Child

Create child `CH-REAL-CALVO-PRICE-01` to derive price Phillips coefficients and indexation mapping.

### REAL-DELTA-19: Wage Calvo Child

Create child `CH-REAL-CALVO-WAGE-01` to derive wage Phillips coefficients and labor-supply markup
mapping.

### REAL-DELTA-20: Normalization Child

Create child `CH-REAL-NORMALIZATION-01` for effective capital, utilization, resource shares,
production normalization, and output gap mapping.

### REAL-DELTA-21: `.mod` Implication

Real-side branches remain diagnostic candidates. No real-side candidate can be promoted before
coefficient proofs and steady-state badges pass.

### REAL-DELTA-22: Chapter Readiness

The real-side chapter advances from broad proof debt to a structured coefficient-proof frontier, but
remains partial.

### REAL-DELTA-23: Tool Requirement

MathDevMCP needs primitive-derivation templates for investment adjustment costs, Calvo price, Calvo
wage, utilization, and resource normalization.

### REAL-DELTA-24: Literature/Citation Requirement

Where full derivation is too long for a node, the chapter must cite standard DSGE derivations and
show the mapping to BGS notation. It cannot cite generic textbook knowledge without mapping.

### REAL-DELTA-25: Claim Registry Diff

Real-side status changes to `structured_coefficient_frontier_with_child_proof_nodes`, not
`chapter_package_accepted`.

## Child Nodes

| Child | Purpose |
| --- | --- |
| `CH-REAL-INVESTMENT-FOC-01` | investment adjustment-cost coefficient derivation |
| `CH-REAL-CALVO-PRICE-01` | price Phillips curve coefficient derivation |
| `CH-REAL-CALVO-WAGE-01` | wage Phillips curve coefficient derivation |
| `CH-REAL-NORMALIZATION-01` | effective-capital, utilization, resource, production, and gap mapping |

## Claim Status Changes

- Real-side chapter is strengthened by explicit proof-family decomposition.
- Diagnostic branch parsing is rejected as proof substitute.
- Full chapter remains partial until coefficient children are derived or precisely blocked.

