# Technical Reading: Baxter-King Band-Pass Filter

## Target And Source

The narrow pilot target is the constrained finite two-sided band-pass operator,
not the paper's empirical tables. The primary source is NBER Working Paper
5022. PDF ordinal page 2 identifies the title, authors, date, and objective.
Printed pages 3-9 (PDF ordinal pages 4-10) contain the filter-design argument;
printed page 9 (PDF ordinal page 10) states that no single best truncation `K`
exists because approximation quality trades off against losing `2K`
observations.

## Mathematical Sequence

1. Printed page 5 (PDF ordinal page 6), equation (1), defines the filtered series as a symmetric moving
   average `y*_t = sum_{k=-K}^K a_k y_{t-k}`.
2. Printed pages 5-6 (PDF ordinal pages 6-7), equations (3)-(5), give the frequency-domain representation
   and explain that zero total weight is equivalent to zero response at zero
   frequency.
3. Printed page 6 (PDF ordinal page 7), equation (6), gives ideal low-pass weights: `b_0=omega/pi` and
   `b_h=sin(h omega)/(h pi)` for nonzero integer `h`.
4. Printed pages 7-8 (PDF ordinal pages 8-9) construct the ideal band-pass as the difference between upper-
   and lower-cutoff low-pass filters. For cycle lengths `p` through `q`, the
   cutoffs are `2*pi/q` and `2*pi/p`.
5. Printed page 8 (PDF ordinal page 9), equation (8), gives the common
   adjustment for a constrained low-pass filter. Printed page 9 (PDF ordinal
   page 10), equation (9), explicitly constructs the constrained band-pass
   adjustment as the difference between the two constrained low-pass
   adjustments. Algebraically, this is equivalent to subtracting the finite
   unconstrained band-pass weights' mean.

The Statsmodels 0.14.6 comparator implements exactly this sequence: it builds
the central and symmetric noncentral ideal weights, then subtracts their mean
and performs a valid convolution. This is source/code alignment, not proof of
the paper's empirical results.

## Defaults And Limits

The paper's quarterly empirical definition uses cycles of 6-32 quarters. The
paper recommends about six years of observations for leads and lags; `K=12`
therefore implements the common quarterly default and matches Statsmodels.
The paper explicitly rejects a universal best `K`: increasing `K` improves the
ideal-filter approximation but discards more endpoints.

The pilot uses a deterministic impulse to identify all 25 finite weights
through the public comparator API, plus two deterministic signals to expose
trimming, additivity, homogeneity, zero-sum, and constant-annihilation failures.
It does not test the
empirical choice of data series, seasonal adjustment, paper tables, or the
substantive business-cycle interpretation.
