# Bridge Source Registry

Date: 2026-06-06

Scope:

```text
source families and local corpus status for MS08C2 textbook-bridge derivation package
```

This registry is deliberately conservative. It distinguishes local corpus
witnesses from recommended textbook/source families that were not fully
inspected in this round.

| bridge_source_id | source family / source | local status | role in bridge package | limitations |
| --- | --- | --- | --- | --- |
| TB-SRC-GK2013 | Gertler and Karadi (2013), QE 1 vs. 2 vs. 3 | local PDF/text extract present under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` | primary source sequence; all bridges must attach to a GK2013 equation or transition | primary source is not itself a first-year textbook |
| TB-SRC-GK2011 | Gertler and Karadi (2011), unconventional monetary policy | local PDF/text extract present under the BGS foundation corpus | predecessor source for banker net worth, agency friction, and unconventional monetary policy logic | not fully reread in this round; used as predecessor family witness only |
| TB-SRC-BGG1999 | Bernanke, Gertler, and Gilchrist (1999), financial accelerator | local PDF/text extract present under the BGS foundation corpus | predecessor source family for net-worth amplification and external-finance-premium logic | not fully reread in this round; used as predecessor family witness only |
| TB-SRC-CW2010 | Curdia and Woodford (2010), credit spreads and monetary policy | local PDF/text extract present under the BGS foundation corpus | bridge family for credit-spread/New Keynesian monetary policy interpretation | not used for equation-level chapter derivation in this round |
| TB-SRC-WOODFORD1998 | Woodford (1998), public debt and price level | local PDF/text extract present under the BGS foundation corpus | source family for monetary/fiscal closure and public-debt pricing background | not a textbook bridge derivation source for the displayed GK2013 equations |
| TB-SRC-SW2007 | Smets and Wouters (2007) | cited in Snapshot 08 bibliography; local status not rechecked here | later BGS/medium-scale macro extension family | BGS extension derivations remain out of scope |
| TB-SRC-MACRO-TEXTBOOK | Romer, Heer, Wickens, Ljungqvist-Sargent, Ireland optimization notes | local `.localsources/textbooks/` copies inspected in `textbook_corpus_analysis_2026_06_06`; selected page windows verified in `page_image_anchor_verification.md` | support for Euler/SDF, recursive/envelope logic, q/investment, term-structure, ZLB/QE background | selected page-window support only; cannot certify full first-year bridge-source closure |
| TB-SRC-NK-TEXTBOOK | Galí, Romer backup, Villaverde method/NK survey | local `.localsources/textbooks/` copies inspected; Galí and backup windows page-verified | support for CES/Calvo/NKPC/DIS/Taylor-rule/ZLB bridge | Galí controls selected textbook bridge; SW/BGS parameter mapping remains separate |
| TB-SRC-ASSET-PRICING | Handbook Expectations ch. 16, Wickens, Ljungqvist-Sargent | local copies inspected with page-window witnesses | support for SDF, risk-free pricing, term-structure/yield background | background support does not replace GK2013 direct-holdings or LSAP derivation |
| TB-SRC-DSGE-NOTES | Heer, Villaverde, Herbst, Wickens | local copies inspected with page-window witnesses | support for dynamic programming, q/investment, Kalman-compatible representation, MH diagnostics | method background only where marked; no executable or empirical validation |

## Follow-Up Source Inspection

Date: 2026-06-06

Follow-up package:

```text
textbook_bridge_derivation_package/source_inspection_2026_06_06/
```

Updated source status:

| source status item | follow-up verdict |
| --- | --- |
| GK2011 predecessor witness | inspected for incentive/leverage, net-worth amplification, and central-bank credit-intermediation anchors |
| SW2007 extension witness | inspected for habit, investment, utilization, price/wage Calvo, policy, measurement, and appendix household primitives |
| CEE2005 predecessor witness | inspected as limited predecessor support for nominal rigidities, habit, investment adjustment costs, and utilization |
| Curdia-Woodford 2010 witness | inspected as credit-spread/New Keynesian policy support |
| BGS paper and YAML | inspected as inputs for the separate BGS extension derivation package |
| BGG1999 | local PDF present, but text extract is unusable; equation-level inspection remains blocked |
| recommended first-year textbook/course-note families | stale blocker reopened: local `.localsources/textbooks/` corpus exists and selected windows are page-verified |
| selected textbook page-window verification | `TB-ANCH-001` through `TB-ANCH-018` verified in `textbook_corpus_analysis_2026_06_06/page_image_anchor_verification.md` |

Registry verdict:

```text
LOCAL_PREDECESSOR_PAPER_WITNESSES_PRESENT
SELECTED_LOCAL_TEXTBOOK_PAGE_WINDOWS_VERIFIED
DO_NOT_CLAIM_FULL_TEXTBOOK_SOURCE_CLOSURE
FOLLOWUP_LOCAL_SOURCE_INSPECTION_RECORDED
```
