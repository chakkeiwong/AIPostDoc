# Extraction Quality Ledger

Date: 2026-06-06

Extraction method: local `pdftotext` to `/tmp/dynaremcp_tb_*.txt`, plus two RA parser sanity checks.

Quality labels:

```text
usable_provisional_line_anchor
usable_for_search_not_page_verified
low_confidence_parser_metadata
not_inspected_beyond_manifest
```

| extract_id | source_id | local source | extracted text path | quality verdict | limitation |
| --- | --- | --- | --- | --- | --- |
| `TB-EXT-001` | `TB-CORP-051` | Ireland, Euler equations and transversality notes | `/tmp/dynaremcp_tb_ireland_euler.txt` | `usable_provisional_line_anchor` | RA metadata low confidence; page-image verification still required |
| `TB-EXT-002` | `TB-CORP-052` | Ireland, Kuhn-Tucker and envelope notes | `/tmp/dynaremcp_tb_ireland_kkt.txt` | `usable_provisional_line_anchor` | equation formatting imperfect; line windows still clear |
| `TB-EXT-003` | `TB-CORP-002` | Gali, New Keynesian framework textbook | `/tmp/dynaremcp_tb_gali.txt` | `usable_provisional_line_anchor` | RA metadata low confidence; equations sometimes rendered as blanks or fragments |
| `TB-EXT-004` | `TB-CORP-001` | Romer, Advanced Macroeconomics | `/tmp/dynaremcp_tb_romer.txt` | `usable_for_search_not_page_verified` | used as backup NK/ZLB background only in this pass |
| `TB-EXT-005` | `TB-CORP-045` | Ljungqvist and Sargent, Recursive Macroeconomic Theory, 4th ed. | `/tmp/dynaremcp_tb_ljungqvist18.txt` | `usable_provisional_line_anchor` | very large file; only targeted term-structure and SDF windows inspected |
| `TB-EXT-006` | `TB-CORP-042` | Wickens, Macroeconomic Theory | `/tmp/dynaremcp_tb_wickens.txt` | `usable_provisional_line_anchor` | strong q and asset-pricing windows; no page-image verification |
| `TB-EXT-007` | `TB-CORP-003` | Heer and Maussner, Dynamic General Equilibrium Modeling | `/tmp/dynaremcp_tb_heer.txt` | `usable_provisional_line_anchor` | equation formatting imperfect but line windows are usable |
| `TB-EXT-008` | `TB-CORP-047` | Fernandez-Villaverde et al., Solution and estimation methods for DSGE models | `/tmp/dynaremcp_tb_villaverde.txt` | `usable_provisional_line_anchor` | method background only; not BGS run evidence |
| `TB-EXT-009` | `TB-CORP-049` | Herbst and Schorfheide, Bayesian estimation of DSGE models | `/tmp/dynaremcp_tb_herbst.txt` | `usable_for_search_not_page_verified` | used only for method-background caution |
| `TB-EXT-010` | `TB-CORP-012` | Handbook of Economic Expectations, Chapter 16 | `/tmp/dynaremcp_tb_hee_ch16_asset_pricing.txt` | `usable_provisional_line_anchor` | asset-pricing framework is background; not GK2013-specific derivation |
| `TB-EXT-011` | `TB-CORP-013` | Handbook of Economic Expectations, Chapter 17 | `/tmp/dynaremcp_tb_hee_ch17_term_structure.txt` | `usable_for_search_not_page_verified` | term-structure chapter not deeply read in this pass |

Extraction-quality verdict:

```text
PRIORITY_TEXT_EXTRACTION_USABLE_FOR_TARGETED_READING_NOTES
RA_PARSE_LOW_CONFIDENCE_MANUAL_REVIEW_REQUIRED
PDF_PAGE_IMAGE_VERIFICATION_REQUIRED_BEFORE_FULL_TEXTBOOK_SOURCE_CLOSURE
```
