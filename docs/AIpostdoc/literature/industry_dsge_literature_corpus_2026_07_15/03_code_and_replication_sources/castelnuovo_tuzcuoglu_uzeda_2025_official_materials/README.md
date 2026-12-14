# Castelnuovo, Tuzcuoglu, And Uzeda (2025) Official Materials

Checked: 2026-07-17

## Publication And Access Boundary

- Efrem Castelnuovo, Kerem Tuzcuoglu, and Luis Uzeda, *Sectoral
  Uncertainty: A Hierarchical-Volatility Approach*.
- *Journal of Business & Economic Statistics* 43(4), 1051--1063.
- Article DOI: `10.1080/07350015.2025.2473907`.
- Official supplement DOI: `10.6084/m9.figshare.28580891.v1`.
- License: CC BY 4.0.

The final article is closed on the publisher, OpenAlex, and University of
Padua repository routes checked here. The official Taylor & Francis Figshare
record exposes a 53-page online appendix and a small code/data archive. Those
materials support a partial technical reading, not a full-paper reading.

## Captured Files

| File | Official Figshare file ID | Size | SHA-256 | Scope |
| --- | ---: | ---: | --- | --- |
| `CTU_Online_Appendix.pdf` | `52937630` | 8,144,695 bytes | `bc2758cc7eb68956566f0a1ea9d4d866197e6d83ab1d77795f4346ee2be22cc7` | posterior sampler, computational diagnostics, robustness, BVAR responses, and dataset inventory |
| `Code.zip` | `52937633` | 2,413,957 bytes | `420df49ad0cec74635cffda51c065e8fc4c8d16f0b1d0d00ba5ef66dffc86ef2` | MATLAB measurement/BVAR code, industrial-production and macro data, and saved result tables |

The Figshare API reports matching source MD5 values
`ef3507d1f23b7618279612914cfba484` and
`5fa560b77af0875e08b2dc1bed664947`.

## Static Code Audit

The archive contains `Main.m`, ten measurement specifications, posterior-
sampling functions, `BVAR.m`, BVAR/FEVD functions, 185-series industrial-
production data, macro data, and two saved result workbooks. The supplied
readme says the measurement results use 60,000 MCMC iterations with 10,000
burn-in and take roughly three to five hours. The appendix reports about 40
minutes per 10,000 baseline draws and examines sampler inefficiency factors.

Material implementation choices found without execution:

- `Main.m` searches for a usable initialization inside a loop of up to 5,000
  attempts. Failure frequency and sensitivity are not reported in the captured
  materials.
- `BVAR.m` defaults to only 50 posterior draws, two lags, a Minnesota prior,
  25 response horizons, and Cholesky identification. Fifty draws are an
  implementation convenience or smoke default, not an adequate inferential
  default without separate evidence.
- `BVAR.m` initially sets seed 2, but the called BVAR function reseeds from the
  wall clock. Exact stochastic reproducibility is therefore not established by
  the visible top-level seed.
- Baseline uncertainty is ordered last; the appendix also reports an
  uncertainty-first robustness exercise. Recursive ordering remains an
  identifying assumption, not proof of an exogenous uncertainty shock.
- The released code uses MATLAB `parfor` in the BVAR driver. Nothing in this
  record authorizes executing it or treats code availability as correctness.

No MATLAB code, MCMC, BVAR, data transformation, IRF, or FEVD was executed.

## Scientific Boundary

The official materials establish an inspectable implementation of a
hierarchical volatility decomposition into common, group-specific, and
idiosyncratic components. They do not establish that a Cholesky innovation to
an estimated volatility factor is exogenous second-moment news, purge
first-moment industry news, identify a production-network propagation channel,
or provide a DSGE mechanism.

