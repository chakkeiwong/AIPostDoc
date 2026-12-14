# REAL-DEEP-04 Packet: Calvo Source-Availability And Citation Boundary

Date: 2026-05-19
Primary node: `REAL-DEEP-01`
Child node: `CH-REAL-CALVO-CITATION-PACKET-01`
Target chapter: Real side
Target class: `chapter_package`

## Operation Summary

This operation audits whether the current local evidence is enough to promote C.67/C.68 from
certified coefficient grouping to primitive Calvo derivation or citation-backed theorem. It is not.

The run has local YAML evidence, diagnostic branch evidence, and certified grouping algebra. It
does not have a primary Calvo/Smets-Wouters/CEE derivation source in the approved local evidence
set that maps BGS coefficients line by line.

## Source Search

The local repository search found:

- BGS/YAML source witnesses for NK Phillips curve and wage Phillips curve;
- prior notes saying the nonfinancial block follows Smets-Wouters-style templates;
- partial thesis text and prior plans mentioning Calvo price/wage proof debt;
- no local primary derivation source with equation-by-equation coefficient mapping for BGS C.67/C.68.

## Current Admitted Evidence

| Object | Status |
| --- | --- |
| C.67 grouping algebra | `proved_local_grouping` via OP-012 |
| C.68 grouping algebra | `proved_local_grouping` via OP-012 |
| BGS/YAML source witness | admitted as implementation/source witness |
| standard Calvo interpretation | survives as dominant template candidate |
| coefficient-level primitive derivation | blocked |
| citation-backed coefficient map | blocked pending primary source/map |

## Certificate

Calvo citation/primitive promotion status:

```text
blocked_pending_primary_template_mapping
```

Reason:

```text
local evidence proves the algebraic grouping of BGS/YAML C.67/C.68,
but does not derive kappa, kappa_w, indexation terms, or wage-MRS driver
from price- and wage-setting primitives.
```

## Required Evidence To Promote

| Requirement | Why needed |
| --- | --- |
| primary source equation for indexed price Phillips curve | map `betabar*gamma`, `i_p`, and `kappa` |
| primary source equation for indexed wage Phillips curve | map wage lead/lag/inflation coefficients and `kappa_w` |
| BGS-specific notation map | connect `wh-w`, `mc`, `Pi`, `w`, `i_p`, `i_w`, `kappa`, `kappa_w` |
| coefficient side-condition ledger | record nonzero denominators and parameter domains |
| proof/citation packet | separate quoted/cited template from derived BGS mapping |

## Rejected Shortcut

The claim:

```text
C.67/C.68 are recognizable Calvo equations, therefore the BGS real-side chapter is admitted
```

is rejected. Recognizability and local grouping are useful but insufficient for thesis-grade
primitive derivation.

## Chapter Readiness Delta

Real-side readiness improves from:

```text
structured_real_side_frontier_with_marginal_cost_algebra_admitted_and_cost_minimization_debt_explicit
```

to:

```text
structured_real_side_frontier_with_calvo_grouping_admitted_and_primary_template_mapping_required
```

This helps a reader because it gives an exact research task rather than a vague "derive Calvo"
blocker.
