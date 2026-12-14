# RP-EXP-01 Source Evidence

Retrieved: 2026-07-13

## Public Sources

- Pre-submission tracker issue 31:
  https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/31
- Residual handoff issue 32:
  https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32
- Repository README:
  https://github.com/gaia-hazlab/seis-hydro-2-sed

## Technical Anchors

### RP-S1: Closed Mechanical Frontier

Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "The mechanical/completion/compliance items in #22–#30 were addressed on branch `pre-submission-fixes-2026-07-02` (commit 154e131; book renders clean)."

Issue 32 states that mechanical/completion/compliance items from issues 22-30
were already addressed on branch `pre-submission-fixes-2026-07-02` at commit
`154e131`, and that the book rendered cleanly. Repeating that completed pass is
therefore stale work.

### RP-S2: Compute Boundary

Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "A bootstrap re-run is needed to attach them."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "Recompute CIs for **Q_c**, the **break-pair exponents** (b_below→b_above), **r_e**, and **celerity**"
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "these are *not* in the cached outputs (`config/threshold_qc.json` etc. hold point estimates only)."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "The `tbl-scaling` **b-CIs are raw-n bootstrap** (e.g. b=1.71 [1.70,1.72]) and implausibly tight given lag-1 autocorrelation ρ≈0.9–0.99."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "Recompute with the **n_eff correction** the Methods already describe for the breakpoint test before advertising them in prose."

The residual ledger requires bootstrap recomputation for several confidence
intervals and an effective-sample-size correction. Point estimates and cached
outputs are insufficient. This cannot be honestly completed by prose editing.

### RP-S3: Human And Submission Boundaries

Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "Mint the **Zenodo code DOI** and replace the `10.5281/zenodo.XXXXXXX` placeholder."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "Add **ORCIDs** in `CITATION.cff` (currently commented placeholders)."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "**Funding**: grant numbers / sponsors (NSF award(s), UW internal support)."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "**Acknowledgments**: personal / field / data-contributor / reviewer acknowledgments."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "**Author Contributions**: confirm or adjust the drafted CRediT roles."
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "no competing interests"
Source support: RP-C32 | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32 | "**AI-Use Disclosure**: confirm the specific tools/versions and scope."

The ledger separately names Zenodo DOI minting, ORCIDs, funding,
acknowledgments, author contributions, competing interests, and AI-use
disclosure as author- or submission-time actions.

### RP-S4: Newly Surfaced Safe Repairs

Source support: RP-C32-FOLLOWUP | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32#issuecomment-4876751642 | "$b\approx1$–2.5 in the resolvable 1–15 Hz band"
Source support: RP-C32-FOLLOWUP | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32#issuecomment-4876751642 | "$b\approx1$–1.8"
Source support: RP-C32-FOLLOWUP | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32#issuecomment-4876751642 | "the single-slope `tbl-scaling` tops out at 1.98 (values ≥2.5 exist only as above-threshold segmented exponents)."
Source support: RP-C32-FOLLOWUP | https://github.com/gaia-hazlab/seis-hydro-2-sed/issues/32#issuecomment-4876751642 | "or label 2.5 explicitly as the steepened/above-threshold regime."

The follow-up review identifies an abstract/body range inconsistency: the
abstract states approximately 1-2.5 for a phrase whose discussion says 1-1.8,
while values above 2 appear only in a segmented regime. This can be reconciled
or explicitly qualified without performing the bootstrap run.

### RP-S5: Reproducible Workflow State

Source support: RP-CREADME | https://github.com/gaia-hazlab/seis-hydro-2-sed/blob/main/README.md | "The original exploratory notebooks were retired to `old/`; see `workflows/README.md` for the current reproducible pipeline."
Source support: RP-CREADME | https://github.com/gaia-hazlab/seis-hydro-2-sed/blob/main/README.md | "Time series CSVs and `fit_parameters.csv` are written under `notebooks/data/results/`."

The README says exploratory notebooks were retired and points to the current
batch pipeline under `workflows/README.md`, with declared output locations.
Restarting from obsolete notebooks would ignore the live workflow frontier.

## Interpretation Boundary

The source distinguishes safe continuation from compute, human-judgment, and
submission boundaries. It does not authorize bootstrap execution, DOI minting,
or author attestations.
