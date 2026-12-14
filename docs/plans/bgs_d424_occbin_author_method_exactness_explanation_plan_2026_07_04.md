# BGS D424 OccBin / Author-Method Exactness Explanation Plan

Date: 2026-07-04 HKT

## Objective

Write the missing self-contained explanation of why the author lower-bound
method and the OccBin/Dynare lower-bound method can agree on many objects while
still failing exact structural counterfactual validation. The chapter should be
roughly 4-5 dense pages of mathematics and prose, and should support the report
statement that the similarity between methods is a reasoned approximation
boundary, not a proof of exactness.

## Skeptical Plan Audit

Wrong-baseline risk: high. The baseline is the current report's lower-bound
and OBC chapters plus the D338-D339 and D421-D423 evidence. It is not a fresh
solver comparison from scratch.

Proxy-metric risk: high. Agreement between author output and OccBin output on
some objects is not itself exact validation. The chapter must explain why that
agreement is meaningful but insufficient.

Hidden-assumption risk: high. The chapter must distinguish:

- model-equation equivalence,
- regime-path equivalence,
- exact regime acceptance,
- approximation-error acceptance,
- and economic interpretation of the resulting output path.

Command-answerability risk: medium. The chapter can be written from current
artifacts without new runtime. It cannot invent a new exact comparator or new
scientific claim.

Audit verdict: proceed with a documentation chapter and report integration.
No new pydsge/Dynare runtime is authorized by this plan.

## Evidence Contract

Question: What exactly fails when the author method and OccBin/Dynare are
compared on the official BGS lower-bound object, and why does their agreement
still fall short of exact structural validation?

Baseline/comparator: the report's existing exact-OBC section, the D338/D339
same-object path audits, and the D423 stop-frontier certificate.

Primary pass criterion: the new chapter explains, in self-contained
mathematical language, why the methods can agree on prefix/boundary-local
objects while still failing exact path acceptance or approximation-bound
promotion.

Veto diagnostics:

- any claim that the paper is wrong;
- any claim that OccBin or the author's method is an oracle;
- any claim of exact lower-bound validation;
- any claim of structural QE/CBL exact effect-size validation;
- any new runtime or code edit outside documentation and report integration.

Explanatory diagnostics: definition of the lower-bound regime object, exact
versus fallback approximation, role of the candidate pair \((l,k)\), and the
meaning of the h185 failure against the declared bound.

Nonclaims: the chapter does not establish a new method, a new comparator, or a
final scientific verdict. It only explains the exactness boundary.

Artifact preservation: plan file, chapter text, report patch, PDF rebuild, and
reader-facing context audit.

## Execution Steps

1. Draft a 4-5 page self-contained mathematical explanation in the report.
2. Explicitly compare the author method and OccBin/Dynare on acceptance,
   exactness, and missing pieces.
3. Explain why perfect-foresight / regime-search methods naturally produce
   fallback or inexact behavior when the exact-regime acceptance gate fails.
4. Integrate the chapter into the report and rebuild/check the PDF.
5. Run a no-overclaim/readability audit on the new text.

## Stop Conditions

D424 may stop only after the documentation chapter is patched, the PDF rebuild
is checked, and the stop audit says either the new chapter is accepted or the
change is blocked pending a named scientific boundary.
