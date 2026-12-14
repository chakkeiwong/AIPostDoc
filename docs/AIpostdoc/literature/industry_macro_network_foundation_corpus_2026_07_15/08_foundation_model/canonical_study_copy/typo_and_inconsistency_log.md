# Typo And Inconsistency Log

- FSW text extraction renders some matrix transposes and summation exponents
  poorly. The surrounding prose controls orientation: rows are “sell to” and
  columns are “buy from.”
- FSW denotes capital shares as vector `alpha_d` while Eq. (9) requires an
  `N x N` object in `Phi=(I-Gamma')^-1 alpha_d`. The local implementation uses
  `diag(alpha)` and records this interpretation explicitly.
- FSW describes the Horvath special case behind Eq. (9) as having “no labor,”
  but the recovered article does not clarify whether this removes labor's
  production share or only endogenous labor choice. The companion appendix and
  a tractable Horvath full text were not recovered in the bounded search. S1
  retains a fixed primary-factor residual and does not claim the full derivation.
- Acemoglu/Carvalho store production recipes by user row; FSW stores them by
  user column. This is a notation difference, not a scientific disagreement.
- The NBER PDFs report a malformed xref warning under `pdftotext` but yielded
  complete readable 40-page and 51-page text extracts. Page/equation checks used
  the rendered source sequence, not OCR metadata alone.

No paper error is claimed.
