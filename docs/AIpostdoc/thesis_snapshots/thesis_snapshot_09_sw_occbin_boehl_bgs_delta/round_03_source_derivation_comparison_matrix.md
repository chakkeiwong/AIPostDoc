# Round 3 Source Derivation Comparison Matrix

Purpose: answer the PI objection that the chapter must first compare itself
against detailed paper/textbook derivations, then copy the mathematical sequence
intelligently with notation harmonization. This file is a sidecar only. It does
not certify the PDF as self contained.

## Gate Status

`ROUND3_SOURCE_DERIVATION_COMPARISON_GATE`: started, not complete.

`INTELLIGENT_COPY_BEFORE_LOCAL_DERIVATION`: active repair rule.

## Source-To-Chapter Comparison

| gap id | live gap | closest source derivation inspected | source sequence to borrow | current chapter location | what currently matches | what is missing | local fill-in needed | next TeX repair |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BGS-BANK-01 | BGS bank level FOCs and capital-demand row | BGS Appendix C.3, `bgs_qe_primary_pdftotext.txt` lines 2671-2849; GK2013 predecessor lines 492-695 | C.22 balance sheet -> C.23 banker value -> C.24 old-bank net worth -> C.25 new-bank funds -> C.27 incentive -> C.28 value guess -> C.29-C.31 FOCs -> C.32 capital demand -> C.33 reduced value -> C.34 SDF -> C.35-C.38 coefficient verification | TeX sections "BGS Composition Statement" and "BGS Incentive Constraint And Liquidity" | endpoints C.22-C.38 are present | pre-repair omissions were FOC Lagrangian, C.33 reduction, and Bellman verification; these are now patched in the TeX | yes, source-compressed algebra was unpacked | DONE FOR DRAFT; still needs independent algebra audit/source table |
| BGS-LIN-01 | BGS linear shadow values and SDF | BGS Appendix C.5, lines 3153-3207; BGS C.34-C.38 lines 2810-2846 | C.69-C.71 shadow FOC linearization -> C.72-C.74 shadow-value rows -> C.75 SDF row | TeX section "BGS Linearized Financial Block" | C.69-C.75 rows are displayed | C.72-C.74 product-rule derivation and C.75 SDF ambiguity were too compressed; these are now patched | yes, product-rule and deposit-pricing convention notes were needed | DONE FOR DRAFT; C.75 remains an ambiguity, not a singleton correction |
| BGS-NW-01 | Old/new/aggregate net-worth linearization | BGS Appendix C.3 C.24-C.26 lines 2713-2740; C.76-C.77 lines 3208-3228; GK2011 lines 401-426; GK2013 lines 728-745 | surviving bankers' retained earnings -> new-bank startup funds -> aggregate net worth -> balance-sheet substitution for deposits -> C.76 and C.77 | TeX section "BGS Linearized Financial Block" | C.76-C.77 endpoints appear | pre-repair row labelled old-bank law included the new-bank term; term-by-term derivation from the balance sheet was absent; now split and explained | yes, to prevent a false "old-bank" interpretation | DONE FOR DRAFT; still needs source/code comparison before model authoring |
| SW-INV-01 | SW investment/q/capital/utilization | SW model section lines 421-510; SW appendix lines 5136-5381; Torres 2016 Tobin-q chapter around `/tmp/torres2016.txt` lines 3182-3460 | household problem -> capital law -> investment FOC -> q Euler -> utilization FOC -> log-linear rows | TeX chapter "Smets--Wouters Medium-Scale Backbone" | substantially expanded in Round 3 | source appendix equations are noisy in extraction; the chapter still relies partly on local reconstruction for the investment FOC | yes, because PDF extraction loses parts of the FOC | Keep as lower priority than BGS bank; later compare against a cleaner textbook/source PDF rendering |
| OBC-01 | OccBin/Boehl learner example | Guerrieri-Iacoviello lines 183-254 and 256-289; Boehl 2021 lines 341-467; Galí ZLB chapter `/tmp/gali2015.txt` lines 4939-5124 | two regimes -> terminal reference solution -> backward recursion -> scalar schedule with max rule -> Boehl spell pair `(l,k)` inequalities | TeX chapters "OccBin Baseline" and "Efficient OBC Representation" | source matrix algorithms are present | no scalar numerical or symbolic learner example yet | yes, but only as a worked example of source equations | After BGS bank repair, add a scalar ZLB spell example |

## Current Verdict

The user was right: the gap was still big. This pass repaired the highest-value
gap by expanding the same TeX/PDF along BGS C.27-C.38 and C.69-C.77. The
remaining largest learner gap is now the missing scalar OccBin/Boehl worked
example, followed by cleaner BGS Appendix C row tables beyond the repaired bank
block. This matrix still does not certify the PDF as fully self-contained.
