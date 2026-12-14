# Node Report: CH-HH-FULL-01

Node: `CH-HH-FULL-01`
Primary family: Household block
Target chapter: Household C.52-C.57 and SDF/measurement implications
Target class: `chapter_package`
Disposition: `expanded_with_candidate_worlds`

## Research Question

Can the household block be moved from local C.57 algebra toward a self-contained chapter package
with primitive assumptions, competing worlds, and explicit blocked claims?

## Source Witnesses

1. YAML lines for household Euler, H2M consumption, wage equations, aggregate labor, and aggregate
   consumption.
2. Prior rendered page crops for household C.52-C.56.
3. Prior UCB100 result: generic C.57 non-equivalence
   `gamma*(h*gamma - h/gamma) = h*(gamma**2 - 1)` after simplification.
4. MathDevMCP live check with assumption `gamma != 0` remains inconclusive due assumption-encoding
   limitation, which is a tool gap rather than a mathematical acceptance.

## Candidate Worlds

| World | Description | Status |
| --- | --- | --- |
| `HH-RANK` | representative/optimizing household with habit and labor disutility | survives |
| `HH-H2M` | hand-to-mouth household consumes labor income | survives |
| `HH-AGG` | aggregate consumption/labor are lambda-weighted RANK/H2M composites | survives |
| `HH-C57-TYPO` | C.57 is definitively a typo | blocked; not enough source proof |
| `HH-C57-NORMALIZATION` | C.57 differs by normalization or growth convention | survives |

## Artifact Deltas

### HH-DELTA-01: Chapter Primitive Menu

The household chapter must start from preferences with external habit, labor disutility, and two
household types. The current artifacts support a primitive menu but not a unique final primitive
specification.

### HH-DELTA-02: Optimizer Euler Structure

The YAML optimizer consumption equation contains lagged and expected consumption, labor terms, and
the real rate/inflation/user-cost object. This supports a standard habit Euler interpretation, but
full coefficient derivation remains a child node.

### HH-DELTA-03: H2M Consumption Identity

The YAML H2M equation `c_h2m = w + l_h2m` is a static budget/hand-to-mouth condition. It should be
documented as a branch assumption, not silently merged with optimizer Euler logic.

### HH-DELTA-04: Wage/Labor Conditions Are Type-Specific

The two wage equations map separately to optimizing and H2M labor objects. A thesis chapter must
not present a single household labor FOC without explaining the two type-specific equations.

### HH-DELTA-05: Aggregation Uses Lambda Weights

The aggregate equations `l = lamda*l_h2m + (1-lamda)*l_r` and
`c = lamda*c_h2m + (1-lamda)*c_r` imply a weighted aggregation world. This is a chapter-level
notation requirement.

### HH-DELTA-06: C.57 Typo Claim Remains Blocked

The C.57 non-equivalence algebra is useful, but not enough for a final typo claim. The chapter must
label it as a normalization/typo frontier until source-layer and primitive-layer derivations close.

### HH-DELTA-07: SDF Dependency

The banking C.75 sign result depends on the household SDF identity. Therefore the household chapter
is upstream of the banking chapter; its SDF proof packet should be promoted from local support to a
formal child node.

### HH-DELTA-08: Measurement Dependency

Growth observables `dc`, `dy`, `di`, and `dw` depend on household/real-side growth definitions. The
household chapter must cross-reference data-contract conventions before likelihood claims.

### HH-DELTA-09: Tool Gap

MathDevMCP could not encode `gamma != 0` cleanly for the C.57 equality check. The tool requirement
is assumption-normalization support for simple nonzero restrictions.

### HH-DELTA-10: Chapter Status

The household package is now better organized as a five-world chapter frontier, but remains partial
because the optimizer Euler, wage equations, and C.57 source-layer claim are not fully derived.

## Child Nodes

| Child | Purpose |
| --- | --- |
| `CH-HH-EULER-01` | derive optimizer habit Euler coefficients from primitives |
| `CH-HH-SDF-01` | formalize household SDF identity used by banking C.75 |
| `CH-HH-LABOR-01` | derive or precisely block the type-specific wage/labor equations |
| `CH-HH-C57-SOURCE-01` | page/source-layer audit of C.57 normalization/typo frontier |

## Claim Status Changes

- Household block moves from a single C.57 note to a structured chapter frontier.
- Final typo/error claim remains blocked.
- SDF proof is promoted to a named child node because it unlocks banking.

