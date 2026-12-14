# Source-Led Filter Derivation

For lower and upper retained periods `p=6` and `q=32`, define angular cutoffs
`omega_1=2*pi/q` and `omega_2=2*pi/p`. The ideal band-pass response is the
difference of low-pass responses. Applying the source's inverse-Fourier result
to that difference gives unconstrained weights

```text
b_0 = (omega_2 - omega_1) / pi
b_j = [sin(omega_2*j) - sin(omega_1*j)] / (pi*j), j != 0.
```

Truncate symmetrically at `j=-K,...,K`. The source's zero-frequency constraint
requires `sum_j a_j=0`. Equation (8) gives the constant adjustment for each
constrained low-pass filter; equation (9) takes the difference of those two
adjustments for the constrained band-pass filter. Since the unconstrained
band-pass weights are already the difference of the two low-pass weights, the
equation (9) adjustment is exactly the negative finite mean. Thus

```text
a_j = b_j - mean(b_{-K:K}).
```

The finite filtered series is the valid centered convolution of `a` with the
input and has length `n-2K`. Symmetry implies no phase shift. Zero total weight
annihilates a constant input. Linearity follows directly from convolution.

Source anchors: NBER W5022 printed pages 5-9 (PDF ordinal pages 6-10), equations
(1), (6), (8), and (9), plus the band-pass construction on printed pages 7-8.
The local formula code is independent of
the Statsmodels function call but implements this same derived operator.
