# Page-Image Anchor Verification

Date: 2026-06-06

Scope:

```text
TB-ANCH-001 through TB-ANCH-018 in the Snapshot 08 textbook corpus analysis package.
```

## Skeptical Audit And Evidence Contract

Question:

```text
Do the provisional textbook line anchors resolve to concrete PDF page witnesses strongly enough
to repair package status and support bounded same-artifact citations?
```

Primary criterion:

```text
rendered_page_witness_plus_matching_text_window_for_each_anchor
```

Veto diagnostics:

- the source PDF cannot be opened or rendered;
- the rendered page does not contain the topic described by the line-window anchor;
- a method/background page is promoted to a primitive derivation or empirical claim;
- the page witness is used to claim full textbook-source closure or BGS derivation closure.

Result:

```text
PASS_FOR_SELECTED_PAGE_WINDOWS
NO_FULL_TEXTBOOK_SOURCE_CLOSURE_CLAIM
NO_BGS_DERIVATION_CLOSURE_CLAIM
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```

Rendered page witnesses:

```text
page_image_verification_2026_06_06/
```

The directory contains 62 PNG files rendered with `pdftoppm` from the local PDFs. Visual
spot-checks were performed for `TB-ANCH-001` page 3, `TB-ANCH-008` page 80, and
`TB-ANCH-016` page 110; those sampled pages are readable and match the intended evidence class.

## Anchor Verification Ledger

| anchor_id | source_id | rendered PDF pages | rendered witness prefix | support class | verification verdict |
| --- | --- | --- | --- | --- | --- |
| `TB-ANCH-001` | `TB-CORP-051` | Ireland Euler note page 3 | `TB-ANCH-001_ireland_euler_page-03.png` | Euler/MRS bridge | `page_window_verified_anchor` |
| `TB-ANCH-002` | `TB-CORP-051` | Ireland Euler note page 8 | `TB-ANCH-002_ireland_euler_page-08.png` | Euler/transversality bridge | `page_window_verified_anchor` |
| `TB-ANCH-003` | `TB-CORP-052` | Ireland KKT note pages 2-4 | `TB-ANCH-003_ireland_kkt_pages-02.png` through `-04.png` | KKT/multiplier bridge | `page_window_verified_anchor` |
| `TB-ANCH-004` | `TB-CORP-052` | Ireland KKT/envelope note page 9 | `TB-ANCH-004_ireland_envelope_page-09.png` | envelope/value derivative bridge | `page_window_verified_anchor` |
| `TB-ANCH-005` | `TB-CORP-003` | Heer pages 40-42 | `TB-ANCH-005_heer_dp_pages-040.png` through `-042.png` | dynamic programming/envelope background | `page_window_verified_anchor` |
| `TB-ANCH-006` | `TB-CORP-003` | Heer pages 335-341 | `TB-ANCH-006_heer_habit_q_pages-335.png` through `-341.png` | habit, q, adjustment-cost background | `page_window_verified_anchor` |
| `TB-ANCH-007` | `TB-CORP-002` | Galí pages 68-72 | `TB-ANCH-007_gali_ces_calvo_pages-068.png` through `-072.png` | CES/Calvo/NK setup | `page_window_verified_anchor` |
| `TB-ANCH-008` | `TB-CORP-002` | Galí pages 79-82 | `TB-ANCH-008_gali_nk_closure_pages-079.png` through `-082.png` | NKPC/DIS/Taylor-rule closure | `page_window_verified_anchor` |
| `TB-ANCH-009` | `TB-CORP-002` | Galí pages 171-172 | `TB-ANCH-009_gali_zlb_pages-171.png` through `-172.png` | ZLB background | `page_window_verified_background_anchor` |
| `TB-ANCH-010` | `TB-CORP-042` | Wickens pages 67-69 | `TB-ANCH-010_wickens_q_pages-067.png` through `-069.png` | Tobin's q/investment background | `page_window_verified_anchor` |
| `TB-ANCH-011` | `TB-CORP-042` | Wickens pages 375-379 | `TB-ANCH-011_wickens_asset_pricing_pages-375.png` through `-379.png` | asset-pricing/SDF background | `page_window_verified_background_anchor` |
| `TB-ANCH-012` | `TB-CORP-045` | Ljungqvist-Sargent pages 632-633 | `TB-ANCH-012_ljungqvist_term_structure_pages-0632.png` through `-0633.png` | term-structure/yield background | `page_window_verified_anchor` |
| `TB-ANCH-013` | `TB-CORP-012` | Handbook Expectations chapter 16 pages 2-3 | `TB-ANCH-013_handbook_asset_pricing_pages-02.png` through `-03.png` | SDF pricing background | `page_window_verified_anchor` |
| `TB-ANCH-014` | `TB-CORP-047` | Villaverde pages 104-106 | `TB-ANCH-014_villaverde_nk_pages-104.png` through `-106.png` | stylized NK/method background | `page_window_verified_background_anchor` |
| `TB-ANCH-015` | `TB-CORP-047` | Villaverde pages 46-47 | `TB-ANCH-015_villaverde_kalman_pages-046.png` through `-047.png` | Kalman/linear-representation method background | `page_window_verified_method_background` |
| `TB-ANCH-016` | `TB-CORP-049` | Herbst pages 109-111 | `TB-ANCH-016_herbst_mh_pages-109.png` through `-111.png` | MH diagnostics method background | `page_window_verified_method_background` |
| `TB-ANCH-017` | `TB-CORP-001` | Romer pages 366-369 and 374-380 | `TB-ANCH-017_romer_indexation_pages-366.png` through `-369.png`; `TB-ANCH-017_romer_canonical_nk_pages-374.png` through `-380.png` | NK/indexation backup background | `page_window_verified_background_anchor` |
| `TB-ANCH-018` | `TB-CORP-001` | Romer pages 572-575 | `TB-ANCH-018_romer_zlb_qe_pages-572.png` through `-575.png` | ZLB/QE policy-menu background | `page_window_verified_background_anchor` |

## Package Consequence

The old package status `no local textbook copy found` is stale for the textbook families covered
by the local `.localsources/textbooks/` corpus. The correct current status is narrower:

```text
SELECTED_TEXTBOOK_PAGE_WINDOWS_VERIFIED
FULL_TEXTBOOK_SOURCE_CLOSURE_STILL_NOT_CLAIMED
```

This verification is sufficient to repair package status files and to support small, local
reader-facing citation repairs. It is not sufficient to certify a complete first-year textbook
derivation layer, a complete source closure audit, a BGS primitive derivation, or any executable or
empirical result.
