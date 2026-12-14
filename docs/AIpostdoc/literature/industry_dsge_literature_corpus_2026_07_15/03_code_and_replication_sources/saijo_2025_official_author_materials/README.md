# Saijo 2025 Official Author Materials

Source: Hikaru Saijo, *Volatility Shocks in Networks*.

## Access and version lineage

- Current author page: https://hsaijo.github.io/ (retrieved 2026-07-17).
- Current PDF: `saijo_2025_volatility_shocks_in_networks.pdf`, linked from the
  author page as `https://hsaijo.github.io/files/volatility_network.pdf`.
- Current PDF is 51 pages, dated 2025-01-21, SHA-256
  `5c37dca0bae80a3921a6c4945c126a48aa779cb012ea21224ce8b0997362e7e4`.
- Pre-update author PDF: `saijo_2025_pre_update_author_version_2025_01_11.pdf`,
  obtained from the repository commit immediately after the 2025-01-11 rename
  from `draft_21.pdf`; 52 pages, dated 2025-01-07, SHA-256
  `de11325987f35a2143de064030a8b98237f6e3a75f8c7a92ff3da233565b03bd`.
- Public repository tree and bounded file history are preserved in
  `official_repository_tree_fb0b78f.json` and
  `official_paper_commit_history.json`.

The repository history shows a rename from `draft_21.pdf` to
`volatility_network.pdf` on 2025-01-11 followed by a binary update on
2025-01-21. The update changes exposition and some reported framing but does
not expose a separate appendix, data archive, model file, or replication
package. The repository contains other Saijo papers and slides, not code for
this source. No file was executed.

## Technical scope and limits

The current paper estimates 66-sector stochastic-volatility TFP processes using
BEA/BLS-derived quarterly series, then studies a calibrated multisector New
Keynesian model with Calvo pricing, labor mobility parameter `nu`, capital and
investment adjustment costs, fixed BEA input-output and capital-use matrices,
and a Taylor rule. Risk-adjusted log-linearization carries the variance and
covariance wedges into a conditionally linear solution. The paper's named
network precautionary-pricing multiplier is a fixed-network general-equilibrium
mechanism comparator for Candidate 3.

The empirical panel local projection uses particle-smoothed sectoral
volatility innovations and a three-quarter horizon. The aggregate quantitative
IRF uses a common factor in sectoral volatility innovations, not a single
isolated-sector treatment. The source imposes zero contemporaneous correlation
between first- and second-moment shocks. These choices make the paper relevant
to mechanism and measurement, but they do not establish an externally
identified industry uncertainty shock, observed non-convex inaction, or
endogenous supplier rewiring.

