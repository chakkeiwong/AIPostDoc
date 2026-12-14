# Phase 10a Post-Doc Research Round 5

Date: 2026-05-16T23:07:38+05:00
Status: evidence-producing research pass; no final model/report promotion.

## Inputs

- Claude Round 4 verdict: `ACCEPT_WITH_LIMITATIONS`.
- Round 4 artifacts under `phase10a_postdoc_round_04`.
- Durable sources under `docs/FullRealLifeCaseStudy/00_sources`.

## Work Completed

1. Created page-level source witness packet for household, real-side, banking, and policy blocks.
2. Upgraded banking C.71/C.76 into explicit proof obligations with primitive witnesses.
3. Upgraded household C.52-C.57 into explicit proof obligations with local subclaims.
4. Corrected the Round 4 CSV parsing bug and wrote a semicolon-delimited observable contract.

## Local Promotions

- C.71: promoted to `primitive-compatible proof target with local sign/object mapping`.
- C.76: promoted to `term-class candidate requiring timing/scale proof`.
- C.56: preserved as `primitive-compatible portfolio-cost candidate`.
- C.57: preserved as `surviving growth-normalization fork`.
- Data: final CSV parsing corrected to 187 rows, 17 columns, zero literal missing cells.

## Remaining Thesis Blockers

- No coefficient-level derivation from C.31 to C.71.
- No full term-by-term derivation from C.24-C.26 to C.76.
- No full growth-normalized derivation for C.52/C.57.
- No rendered page-crop/equation-box packet yet; only extracted text witnesses.
- No raw-source replay of FRED/SOMA/GZ/ACM transformations.
- No Dynare implementation-ready candidate.
- No TFP likelihood readiness.

## Next Justified Actions

The next Phase 10a pass remains justified. The highest-value work is:

1. coefficient-level C.71 derivation;
2. C.76 timing/scale derivation;
3. C.52/C.57 growth-normalized household derivation;
4. actual rendered page crops/equation-box evidence for pages 50, 54, 56, and 57;
5. equation-by-equation atlas joining paper pages, YAML lines, candidate `.mod` branches, and status.

Phase 10 should not be regenerated yet except as a blocked dossier update, because these blockers
are substance blockers, not prose blockers.
