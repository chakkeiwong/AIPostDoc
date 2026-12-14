# Trial-2 Real-Side C.58-C.68 Hypothesis World Tree

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Research-Salvage Question

Can the real side of the BGS model be represented as a ranked family of standard DSGE candidate
worlds, with local propositions admitted where they are proved and Calvo/closure claims kept as
explicit review debt?

## Candidate Worlds

| World | Choices | Witnesses | Status |
| --- | --- | --- | --- |
| `REAL-W1-STANDARD-SW-CEE` | investment adjustment costs, variable utilization, Cobb-Douglas production, Calvo price/wage templates | rendered C.58-C.68, YAML real-side lines, SW/CEE template notes | `dominant_template_world_with_review_debt` |
| `REAL-W2-YAML-LITERAL` | use YAML equations and ordering as implementation witness | YAML lines 20-45 and 80-107, branch iter07-b | `diagnostic_source_parity_world` |
| `REAL-W3-PAPER-RENDERED` | use rendered paper equations as primary source, including paper notation/order | rendered page 55 crop | `source_witness_world` |
| `REAL-W4-REDUCED-REAL-SIDE` | admit only C.60-C.66 local static/growth identities, leave C.58/C.67/C.68 as debt | rendered/YAML + MathDevMCP small checks | `narrow_admissible_world` |
| `REAL-W5-FLEXIBLE-BLOCK-DIAGNOSTIC` | include flexible counterparts and output-gap definition as diagnostic closure | branch iter07-b, YAML flexible-side lines | `diagnostic_only` |

## Rejected Or Demoted Worlds

| World | Decision | Reason |
| --- | --- | --- |
| `REAL-PHYSICAL-EQUALS-EFFECTIVE` | rejected | C.63/YAML separate physical capital from effective capital through utilization |
| `REAL-SOURCE-PARITY-IMPLIES-CLOSURE` | rejected | branch iter07-b is 75/75 diagnostic source parity but explicitly not solve/closure readiness |
| `REAL-CALVO-PROVED-BY-LABEL` | rejected | C.67/C.68 require Calvo derivation or citation mapping; labels are insufficient |
| `REAL-YAML-IS-PAPER-TRUTH` | rejected | YAML is an implementation witness, not ground truth |

## Surviving Worlds

1. `REAL-W1-STANDARD-SW-CEE`: strongest broad research template, but C.67/C.68 coefficient proof
   remains open.
2. `REAL-W2-YAML-LITERAL`: useful diagnostic implementation witness.
3. `REAL-W4-REDUCED-REAL-SIDE`: locally admissible subpackage for C.59-C.66 identities and
   candidate C.58 investment object.
4. `REAL-W5-FLEXIBLE-BLOCK-DIAGNOSTIC`: useful for output-gap/state-space branch design, not
   a corrected flexible model.

## Next Research Branches

- derive coefficient-level C.58 from an investment adjustment-cost primitive;
- create a Calvo price packet for C.67 with exact coefficient map;
- create a Calvo wage packet for C.68 with exact coefficient map;
- test flexible-side branch assumptions separately from actual-side real-side propositions.
