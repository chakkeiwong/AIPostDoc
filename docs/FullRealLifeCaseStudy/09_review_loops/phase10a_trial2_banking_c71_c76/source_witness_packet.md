# Trial-2 Banking C.71/C.76 Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Objective class: `research_salvage`
Iteration: Phase 10a Trial-2 substantive iteration 2 of 10

## Purpose

This packet records the witnesses used for a narrow banking/intermediary chapter package. The goal
is not to declare a corrected BGS banking block. The goal is to build a candidate-world portfolio
for the core banking equations and to identify which local subclaims are already source-backed,
derivable, or still review debt.

## Witness Reliability Scale

| Grade | Meaning |
| --- | --- |
| A | rendered page crop or local source file with stable path/line |
| B | text extraction or generated diagnostic branch with stated assumptions |
| C | inference from earlier branch/dossier summaries |

## Paper Witnesses

| ID | Grade | Path/source | Object | Evidence use |
| --- | --- | --- | --- | --- |
| `W-PDF-BANK-49` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page49_balance_networth_entry.png` | C.22-C.25 bank balance sheet, old-banker law, new-banker law | primitive route for C.76 and C.77 |
| `W-PDF-BANK-50` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page50_incentive_focs.png` | C.27 incentive constraint, C.28 value-function guess, C.29-C.31 FOCs | primitive route for C.69-C.71 |
| `W-PDF-BANK-56` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page56_c69_c71.png` | C.69-C.71 linearized incentive FOCs | visual witness for C.71 structure |
| `W-PDF-BANK-57` | A | `docs/AIpostdoc/run_records/phase10a_postdoc_round_06/equation_crops/bank_page57_c72_c81.png` | C.72-C.81 including C.76 and C.77 | visual witness for `theta/gamma`, C.77 bank-held variables, and C.75 sign conflict |
| `W-TEXT-BANK-PACKET` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_05/page_witness_packet.md` | extracted page-level witnesses for pages 49-52 | fallback prose witness; not equation ground truth |

## YAML Witnesses

Source: `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`.

| ID | Grade | Line(s) | Object | Evidence use |
| --- | --- | --- | --- | --- |
| `W-YAML-C69` | A | 52 | `mu = LAMB_K/(LAMB_K-NU_K)*(nu_k-lamb_k)` | C.69 incentive multiplier world |
| `W-YAML-C70` | A | 54 | `nu_b = nu_k - lamb_k` | C.70 bond shadow-value relation |
| `W-YAML-C71` | A | 56 | incentive-constraint linearization | main C.71 comparison target |
| `W-YAML-C72` | A | 58 | capital shadow value | surrounding banking closure |
| `W-YAML-C73` | A | 60 | government-bond shadow value | surrounding banking closure |
| `W-YAML-C74` | A | 62 | net-worth shadow value | surrounding banking closure |
| `W-YAML-C75` | A | 64 | banker SDF with `-rd(-1)` | sign branch against rendered paper C.75 |
| `W-YAML-C76` | A | 66 | old-banker net-worth law with `theta/gamma` | C.76 derivation target |
| `W-YAML-C77` | A | 68 | new-banker entry with aggregate `k`, `b` | competing C.77 world |
| `W-YAML-MC` | A | 76-77 | market clearing for `k`, `b` | test for aggregate-vs-bank-held residual |

## Diagnostic Branch Witnesses

| ID | Grade | Path | Branch use |
| --- | --- | --- | --- |
| `W-MOD-ITER02B` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter02-b/diagnostic_candidate_mod.mod` | literal YAML C.77 aggregate branch |
| `W-MOD-ITER03C` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter03-c/diagnostic_candidate_mod.mod` | paper-extracted positive C.75 sign branch with paper-bank-held C.77 |
| `W-MOD-ITER07B` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod` | broad diagnostic branch using dominant banking choices and surrounding closure |
| `W-MOD-PORTFOLIO` | B | `docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md` | confirms portfolio is diagnostic-only, not implementation-ready |

## Prior Research Witnesses

| ID | Grade | Path | Evidence use |
| --- | --- | --- | --- |
| `W-R7-BANK` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_07/banking_coefficient_derivation_packet.md` | prior local derivations for C.71, C.76, C.77 |
| `W-R7-CLAUDE` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_07/claude_round7_review.md` | independent critic accepted local algebra with limitations |
| `W-R8-BANK` | B | `docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c71_c76_timing_normalization_audit.md` | diagnostic branch timing/normalization audit |
| `W-PROP-BANK` | B | `docs/FullRealLifeCaseStudy/04_proposition_packets/banking_c71_c75_c76_c77_proposition_packet.md` | pre-Trial-2 proposition packet |

## Witness Conflicts

1. C.75: rendered paper C.75 shows a positive deposit-rate term in the crop, while YAML and the
   primitive SDF identity support a negative term. This package does not settle the final typo
   claim. It keeps the sign as a branch node.
2. C.76: earlier text extraction suggested a `gamma*theta` conflict, but the rendered crop shows
   `theta/gamma`. This package treats the leading-factor conflict as a text-extraction artifact for
   the tested sub-block.
3. C.77: rendered paper C.77 uses bank-held `kb`, `bb`, while YAML line 68 uses aggregate `k`, `b`.
   Market clearing does not make these objects generically equal when household and QE holdings
   move.
4. C.71: rendered paper and YAML agree on the broad coefficient structure, but the package still
   treats CBL scale, output normalization, and zero-steady-state liquidity handling as explicit
   assumptions.

## Commands Used For This Packet

```text
nl -ba docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml
sed -n '1,340p' docs/AIpostdoc/run_records/phase10a_postdoc_round_07/banking_coefficient_derivation_packet.md
sed -n '1,260p' docs/AIpostdoc/run_records/phase10a_postdoc_round_05/page_witness_packet.md
sed -n '1,240p' docs/AIpostdoc/run_records/phase10a_postdoc_round_07/claude_round7_review.md
sed -n '1,260p' docs/AIpostdoc/run_records/phase10a_postdoc_round_08/c71_c76_timing_normalization_audit.md
sed -n '1,240p' docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod
sed -n '1,220p' docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter03-c/diagnostic_candidate_mod.mod
sed -n '1,220p' docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter02-b/diagnostic_candidate_mod.mod
```

## Forbidden Witness Use

- Do not treat YAML as paper truth.
- Do not treat any diagnostic `.mod` as implementation-ready.
- Do not treat OCR/text extraction as equation ground truth when a rendered crop conflicts.
- Do not use a local algebra proof to promote the full banking block.
