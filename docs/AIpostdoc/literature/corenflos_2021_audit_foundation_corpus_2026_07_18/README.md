# Corenflos et al. (2021) Audit Corpus

This corpus records a bounded, read-only audit of Corenflos, Thornton,
Deligiannidis, and Doucet (2021), "Differentiable Particle Filtering via
Entropy-Regularized Optimal Transport," and a comparison with the local
BayesFilter DPF/FilterFlow work.

## Scope

- Paper and supplement: PMLR copies in `00_seed_papers/`.
- Pristine public author repository: `03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/`.
- BayesFilter evidence: paths and hashes in `06_bayesfilter_inventory/`.
- Technical reading and alignment: `05_reading_notes/` and `07_alignment/`.
- Consolidated verdict: `10_report_and_code_package/`.

The copied author repository is a source witness, not an endorsement. Its
retrieval metadata are in `03_code_and_replication_sources/author_access_record.md`.
The BayesFilter snapshot at `/home/chakwong/python/BayesFilter/.localsource/filterflow`
is explicitly a patched float64 reference and is not treated as pristine author
code.

## Verdict Boundary

The available evidence supports a descriptive comparison of a Section-5.1-style
LGSSM likelihood table against a patched FilterFlow reference. It does not
establish exact replication of the paper, exact author-runtime identity, or
correctness of the BayesFilter gradients. The paper/code covariance split,
dependency drift, random-stream differences, missing raw result witnesses, and
the severe unresolved gradient discrepancy remain open.

## Reproduction Rules

Do not install dependencies, modify `/home/chakwong/python/BayesFilter`, run
GPU or broad experiments, or promote a match claim without first binding the
same covariance, data, particle protocol, epsilon schedule, random streams,
dtype, metric, and artifact set. Existing BayesFilter outputs are retained
read-only evidence.
