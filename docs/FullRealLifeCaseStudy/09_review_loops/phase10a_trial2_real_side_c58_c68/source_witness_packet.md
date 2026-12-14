# Trial-2 Real-Side C.58-C.68 Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 3 of 10

## Purpose

This packet records the witnesses for a narrow real-side chapter package. The goal is to separate
local standard-DSGE derivation support from full real-side model admission. The package treats the
paper, YAML, rendered crops, and diagnostic `.mod` branches as witnesses, not authorities.

## Witnesses

| ID | Grade | Path/source | Object | Evidence use |
| --- | --- | --- | --- | --- |
| `W-PDF-REAL-55` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/real_side_page55_c57_c68.png` | C.57-C.67 rendered page crop | visual witness for C.58-C.67 and C.57 normalization fork |
| `W-PDF-REAL-PAGE55` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/rendered_pages/page_055.png` | full rendered page 55 | confirms equation layout and page context |
| `W-RENDER-MANIFEST` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/rendered_witness_manifest.md` | rendered witness manifest | stable path and SHA prefix for real-side crop |
| `W-YAML-REAL-ACTUAL` | A | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`, lines 20-45 | actual-side real equations | YAML implementation witness for C.58-C.68-related actual-side equations |
| `W-YAML-REAL-FLEX` | A | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`, lines 80-107 | flexible-side equations | flexible counterpart and output-gap witness |
| `W-MOD-ITER07B` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod` | broad source-parity diagnostic branch | branch evidence for source/timing/equation-count progress |
| `W-BRANCH-ITER07B` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md` | diagnostic report | 75/75 equation/variable source-parity branch, diagnostic only |
| `W-ATLAS-R8` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/equation_atlas_integrated.md` | integrated equation atlas | row-level real-side equation status |
| `W-REAL-R4` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_04/real_side_derivation_packet.md` | primitive derivation packet | prior local derivation targets |
| `W-REAL-R3` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_03/real_side_primitive_derivation_attempt.md` | derivation attempt | standard route and blocker decomposition |
| `W-REAL-SEED` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_02/real_side_proposition_packet_seed.md` | proposition seed | proposition work queue and literature-template framing |

## Equation Witness Map

| Paper object | YAML/branch object | Witness status |
| --- | --- | --- |
| C.58 investment FOC | YAML investment Euler, branch `C58_investment_euler_actual_side` | source-aligned, coefficient proof partial |
| C.59 capital accumulation | YAML capital accumulation, branch `C64_capital_accumulation_actual_side` | source-aligned with numbering mismatch; gamma normalization proof local |
| C.60 marginal cost | YAML `mc = w - z + alpha*(l-keff)` | source-aligned |
| C.61 marginal product | YAML `mpk = w+l-keff` | source-aligned |
| C.62 real return on capital | YAML `RK*rk = MC*MPK*(mc+y-keff)+(1-delta)q-RK*q(-1)` | source-aligned, primitive proof partial |
| C.63 effective capital | YAML `keff = k(-1)+cap` | source-aligned under `cap` as utilization deviation |
| C.64 utilization FOC | YAML `mpk = psi/(1-psi)*cap` | source-aligned after inversion of rendered C.64 |
| C.65 production | YAML `y = Phi_p*(alpha*keff + (1-alpha)*l + z)` | source-aligned |
| C.66 resource constraint | YAML `y = C_Y*c + I_Y*i + g + rkky*cap` | source-aligned after steady-share aliases |
| C.67 price Phillips curve | YAML NK Phillips curve | standard Calvo template candidate; coefficient proof not complete |
| C.68 wage Phillips curve | YAML wage Phillips curve | standard Calvo-wage template candidate; coefficient proof not complete |

## Witness Conflicts And Numbering Notes

- The rendered paper labels C.59 as the physical-capital accumulation equation, while the YAML file
  places effective capital before investment and capital accumulation later. This is a numbering and
  ordering mismatch, not by itself a mathematical contradiction.
- The paper uses `u_t` for utilization, while YAML uses `cap`; the package treats this as a notation
  node rather than silently equating them.
- The rendered C.64 writes utilization as a function of marginal product. YAML writes marginal
  product as a function of utilization. These are algebraically equivalent when `psi` is nonzero and
  not one, but MathDevMCP did not apply textual assumptions automatically.
- C.67/C.68 are standard Calvo price/wage objects but are not fully derived here.

## Forbidden Witness Use

- Do not use the 75/75 diagnostic branch as proof of closure.
- Do not use source alignment as proof of primitive derivation.
- Do not use standard DSGE templates as proof that BGS coefficients are correct.
- Do not promote C.67/C.68 to admitted Calvo derivations without coefficient-level proof or
  explicit citation mapping.
