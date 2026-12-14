# Source Manifest

Date: 2026-05-16

This manifest records the primary evidence fixtures copied into the durable case-study directory.
The purpose is auditability for future agents and researchers.

## Primary Paper

- File: `qe_bgs.pdf`
- Source URL: `https://gregorboehl.com/papers/qe_bgs.pdf`
- SHA256: `5fbe787478c29b88d816b35143cefa1f0b8b9127a887188ff5ca817cdd7689e5`
- Role: primary paper witness for equation extraction, page references, and model exposition.
- Caveat: included for academic/research auditability. Do not treat inclusion as permission for
  unrestricted redistribution beyond the research case-study context.

## Author/Replication Data And Model Witnesses

- File: `projectlib_yamls/bgs_rnk_exo.yaml`
- SHA256: `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7`
- Role: YAML/model-spec witness. It is not ground truth.

- File: `BGS_est_data.csv`
- SHA256: `bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346`
- Role: final author estimation CSV witness. It is not raw-source transform proof.

- File: `projectlib_qe_bgs_load_data.m`
- SHA256: `5802ce2287008cbb18968321a25d59af4c2a2ebbdf40a5dea9fe8a055e2dd2ff`
- Role: static script witness for data transformation semantics.

## Documentation And Metadata Snapshots

- `external_docs/pydsge_index.html`
- `external_docs/pydsge_modules.html`
- `github_metadata/*.json`

These files are public metadata/documentation snapshots used for source-level semantics and
provenance. They should be treated as witnesses, not authorities.

## Reproducibility Principle

Future agents should verify hashes before using these sources. Any claim about a paper equation,
YAML mapping, data transform, OBC semantics, or candidate `.mod` branch must cite the relevant
fixture and claim status: proved, cited, diagnostic, conjecture, review debt, or blocked.
