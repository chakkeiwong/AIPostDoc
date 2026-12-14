# RF02: entrant-capital source adjudication

The frozen integrated_v9 statement on PDF 195, printed page 180, is **wrong relative to the inspected source**. Source C.25 does not multiply entrant assets by the deposit return. C.77 uses the same lagged, bank-held asset base after growth detrending and linearization; it does not introduce a return multiplier or a deposit-rate deviation. The level/linear timing disagreement alleged in that sentence is also unsupported by these two equations.

## Exact rendered primary evidence

The PI-supplied official online appendix recorded by D264 is:

- Path: `docs/A Structural Investigation of Quantitative Easing RES Appendix Boehl(24).pdf`
- SHA256: `c02de9858a64ddc39d7499ed8a83bae28442941041894082f16bca44cabe4052`
- Length: 60 PDF pages.
- Actual pages opened at 150 dpi: cover/PDF 1, C.25 on PDF/printed 9, C.77 on PDF/printed 16.
- Durable rendered images: `source_evidence/rf02_official_entrant_law/published_appendix_p1.png`, `published_appendix_p9.png`, and `published_appendix_p16.png`.

C.25 on page 9 prints
\[
N_{n,t}=\omega[Q_{t-1}K_{b,t-1}+Q^b_{t-1}B_{b,t-1}].
\]
The preceding prose says new bankers' starting capital is a share \(\omega\) of the banking sector's last-period asset holdings. There is no \(R^d_{t-1}\) in either this equation or that description. The immediately preceding survivor law, C.24, separately contains the dated risky asset returns and the deposit repayment term \(-R^d_{t-1}D_{t-1}\). That is a different law.

C.77 on page 16 prints, removing only an unmatched extra closing parenthesis,
\[
N_n n_{n,t}=\frac{\omega}{\gamma}
 \big[K_b(q_{t-1}+k_{b,t-1})
     +Q^bB_b(q^b_{t-1}+b_{b,t-1})\big].
\]
The bank-held quantities are \(K_b,B_b\), the bond value weight is \(Q^b B_b\), both prices and holdings are dated \(t-1\), and the factor \(1/\gamma\) follows the manuscript's growth detrending. It has neither a gross deposit-return factor nor an \(r^d_{t-1}\) term. C.77's extra closing parenthesis is typographical; it does not support a different entrant law.

The mathematical relation is direct: detrend C.25 by the date-\(t\) growth level, giving the factor \(1/\gamma\) for dated \(t-1\) real holdings, then take first-order deviations of the two value products. Each derivative contributes the sum of its price and quantity log deviations. A constant-return multiplier would change the steady weights; a time-varying multiplier would additionally generate a deposit-rate deviation. Neither is printed.

## Source-version comparison

The durable 102-page March 21, 2022 working-paper copy is:

- Path: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/00_seed_papers/bgs_qe_primary.pdf`
- SHA256: `5fbe787478c29b88d816b35143cefa1f0b8b9127a887188ff5ca817cdd7689e5`
- Rendered and opened at 150 dpi: C.25 on PDF/printed 49 and C.77 on PDF/printed 57.
- Durable images: `source_evidence/rf02_official_entrant_law/working_paper_p49.png` and `working_paper_p57.png`.

Those pages print the same two entrant equations, including the extra closing parenthesis in C.77. No version difference in C.25/C.77 was found between these exact local witnesses. The PI-supplied official online-appendix file itself has “March 21, 2022” on its cover; its association with the published 2024 article comes from the supplied file and D264 provenance. Do not infer a distinct newer formula solely from its RES filename or the article's publication year.

## Candidate and repair boundary

Frozen integrated_v9 SHA256 is `4edca1abef181e1da40126b9ac4f1bfd61d328806a39c13e954ff7c9d06d6db4`. Its PDF 195 was opened at 110 dpi and retained as `source_evidence/rf02_official_entrant_law/v9_p195.png`. It says C.25 uses lagged holdings “multiplied by the deposit return,” whereas C.77 and YAML use different timing or asset bases. Repair this source claim directly, preserving the distinct historical YAML/total-asset/hybrid comparisons where their own evidence supports them.

A suitable substantive replacement is: “Source C.25 gives entrants a share of bank-held assets valued at \(t-1\). Its C.77 linearization keeps that lagged bank-held base after detrending. The historical YAML instead uses the separately described asset-base and weight convention.” The root editor should fit this wording to the surrounding comparison and retained source references.

This adjudication inspected the named local primary PDFs and candidate page. It did not audit every entrant formula in every historical source or implementation, retrieve a different publisher file, change any source/model, or rerun an experiment. No manuscript edit was made by this reviewer.

