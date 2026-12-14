# Trial-2 Household C.52-C.57 Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Scope: narrow household habit-growth and portfolio-FOC subblock.

This packet uses existing durable case-study artifacts only. It does not download new evidence,
run pydsge, clone repositories, install packages, or claim a definitive paper typo.

## Witnesses

| ID | Witness | Role | Reliability for this package |
| --- | --- | --- | --- |
| `W-PDF-C52-C56` | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/household_page54_c52_c56.png` | rendered paper witness for C.52-C.56 | high for visual formula reading; not author TeX |
| `W-PDF-C57` | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/real_side_page55_c57_c68.png` | rendered paper witness for C.57 | high for visual formula reading; not author TeX |
| `W-YAML-HH` | `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`, lines 27, 29, 30, 34, 35 | implementation-spec witness for household equations | noisy but useful; not ground truth |
| `W-MOD-ITER07B` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod`, lines 32-44 and 182-187 | diagnostic branch witness using YAML-aligned household formulas | diagnostic only; not corrected model |
| `W-ROUND7` | `docs/AIpostdoc/run_records/phase10a_postdoc_round_07/household_growth_derivation_packet.md` | prior derivation attempt and surviving worlds | useful local derivation packet; parent dossier remained blocked |
| `W-ROUND8` | `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c57_source_definition_witness_audit.md` | source survey for C.57 branch | useful witness survey; no final typo claim |

## Visual Readings

The rendered C.52-C.56 paper witness shows:

- C.52 consumption Euler coefficients use `h/gamma`, including `h/gamma/(1+h/gamma)` and
  `(1-h/gamma)/((1+h/gamma) sigma_c)`.
- C.55 and C.56 are portfolio spread conditions:
  - `kappa K_h k_{h,t} = (R^k/R)(r^k_{t+1} - r^d_t)`;
  - `kappa B_h b_{h,t} = (R^b/R)(r^b_{t+1} - r^d_t)`.

The rendered C.57 paper witness shows:

- `w^h_t = 1/(1 - h gamma) (c_t - h gamma c_{t-1}) + sigma_l l_t`.

## YAML Readings

The YAML household lines use the `h/gamma` convention:

- line 27: C.52-style Ricardian consumption Euler equation;
- line 29: Ricardian wage/MRS equation using `h/gamma`;
- line 30: hand-to-mouth wage/MRS equation using `h/gamma`;
- line 34: capital portfolio FOC;
- line 35: bond portfolio FOC.

## Diagnostic Branch Reading

The `bgs-branch-iter07-b` diagnostic `.mod` file preserves the YAML-aligned `h/gamma` convention:

- lines 32-35: Ricardian C.52-style Euler;
- lines 40-44: C.57 wage/MRS equations for Ricardian and H2M households;
- lines 182-187: C.55-C.56 portfolio-share equations.

This branch is a diagnostic instrument, not a corrected model.

## Witness Conflict

The core conflict is narrow and explicit:

- C.52 paper, YAML, and diagnostic branch use `h/gamma`.
- C.57 paper uses `h gamma`.
- YAML and diagnostic branch C.57 use `h/gamma`.

This packet treats the conflict as a hypothesis tree, not a final typo claim.

