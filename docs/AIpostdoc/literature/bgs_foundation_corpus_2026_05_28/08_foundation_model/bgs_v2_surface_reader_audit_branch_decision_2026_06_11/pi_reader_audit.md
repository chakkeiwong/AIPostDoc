# PI Reader Audit Of The Three v2 Surfaces

Date: 2026-06-11

## Reader Question

If I were the PI reading the three surfaces, I would not ask "which file is most complete?" I would
ask:

```text
Which branch is the best first branch to expand into a source-led derivation path, and what would
make me stop trusting that choice?
```

## Surface Read

| surface | PI read | strength | weakness | reader action |
| --- | --- | --- | --- | --- |
| `SURFACE-BASE-C-V2` | safest uncertainty-preserving surface | refuses to choose line-64 sign; protects against fake singleton model | too conservative to guide the next derivation; every SDF-dependent row remains suspended | keep as fallback and audit baseline |
| `SURFACE-L64A-V2` | best first expansion branch | official public YAML line 64, local YAML, Euler identity, C.24/C.34/C.37 timing, and adjacent YAML rows all support negative lagged `rd(-1)` | printed/public C.75 still appears positive; no TeX/source-generation witness found | expand first, but mark as planning-leading and not source-certified |
| `SURFACE-L64B-V2` | necessary stress comparator | keeps visible printed C.75 positive sign alive | conflicts with deposit Euler linearization and official YAML; no public erratum resolves conflict in its favor | retain as comparator; do not expand first unless L64A derivation fails or source evidence changes |

## Common-Sense Verdict

The most useful next research action is not to keep all three branches equally opaque. A human
junior PI would expand the branch that best fits the mechanism while preserving the alternatives:

```text
FIRST_EXPANSION_BRANCH = SURFACE-L64A-V2
STATUS = PLANNING_LEADING_NOT_SOURCE_CERTIFIED
```

This is a research-management decision, not a mathematical truth claim. It says where to spend the
next derivation effort.

## Why Not Expand `SURFACE-BASE-C-V2` First?

`SURFACE-BASE-C-V2` is safest for avoiding false claims, but it does not teach us the mechanism. It
keeps the sign as a placeholder and therefore cannot test whether the source-led C.24/C.34/C.37
logic actually explains the official implementation.

## Why Not Expand `SURFACE-L64B-V2` First?

`SURFACE-L64B-V2` must remain live because the public paper witness matters. But as a first
derivation branch, it is weaker: it conflicts with the deposit Euler identity and official YAML, and
we do not yet have a source-generation note explaining why the printed positive term should
override those witnesses.

## Audit Verdict

```text
PI_READER_AUDIT_SELECTS_L64A_FOR_FIRST_EXPANSION_WITH_LIMITS
L64B_AND_L64C_RETAINED
NO_BRANCH_TRUTH_CERTIFIED
```
