# Approximation-Only Counterfactual Report Lane For Committee Draft

The committee report should separate three statements.

First, the reconstructed B16 code path is runnable. Using the author-style pydsge counterfactual procedure, the official cumulative masks return finite simulated arrays.

Second, those arrays are not enough to validate the structural counterfactual effect sizes. In an occasionally binding constraint model, the regime sequence is part of the solution. The current pydsge solver reports flag code 1 at the affected dates, meaning it did not find an exact candidate regime pair and used an approximation fallback.

Third, the approximation is not known to be harmless. The closest-regime diagnostic changes the paths by economically material amounts, and D157 did not find an accepted BGS Dynare/OccBin counterfactual comparator that would independently validate the official masked paths.

Therefore the final committee submission should not say that the BGS counterfactual effect sizes have been replicated as structural results. It should say that the author-code runtime path has been reproduced, while the structural counterfactual effect-size claims remain blocked pending an exact OBC comparator or a source-backed solver repair.
