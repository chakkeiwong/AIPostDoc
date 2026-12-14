# M19 Trial 1 Source And Durable Evidence Fixture Disposition

Dossier status: `merged_lower_priority_disposition`

Macro episode: `M19`

## Objective

Decide whether the Trial 1 source fixture should become a standalone history
episode or remain source evidence for other episodes.

## Starting Belief

M19 is lower priority because it is mostly source corpus infrastructure:
manifest, YAML, data, author scripts, public metadata, and pydsge
documentation snapshots.

## Key Artifacts Inspected

- `docs/FullRealLifeCaseStudy/00_sources/source_manifest.md`
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_qe_bgs_load_data.m`
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml`
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/README.md`
- `docs/FullRealLifeCaseStudy/00_sources/github_metadata/github_gboehl_projectlib_qe_bgs_listing.json`

## What Happened

The source manifest recorded the paper, YAML, estimation CSV, data-loading
script, pydsge docs, and GitHub metadata as durable witnesses with hashes and
roles. It explicitly said the YAML/model-spec witness was not ground truth and
that future agents should verify hashes before using sources.

The YAML README listed the BGS variants and related pydsge models. The
`bgs_rnk_exo.yaml` file itself shows why it became a witness rather than an
oracle: it encodes model equations, constrained variable metadata, OBC syntax,
banking rows, and measurement-related definitions that later had to be
compared against paper, appendix, and derived candidates. The public GitHub
metadata recorded the available projectlib route.

## Result

M19 is merged into source-evidence support for M13, M20, M11, and M02. It is
not a standalone narrative episode.

## Failure Or Success Mechanism

The success mechanism was durable capture. Without local source fixtures, the
later forensic work would have repeatedly rediscovered which file, hash, code
route, and YAML object was being used.

The failure mechanism would be source-oracle drift. A durable fixture makes a
claim auditable; it does not make the fixture true.

## Lesson Recorded

Every audit-replicate run needs durable source capture, but source capture is
infrastructure. It supports scientific episodes; it does not replace them.

## Later Obedience Or Violation

Later work obeyed this lesson by treating official code and YAML as strong
witnesses, not mathematical oracles. It violated the lesson whenever absence
from public output routes or presence in YAML was rhetorically too close to a
truth claim.

## Claims Not Made

- This disposition does not claim the source fixture is ground truth.
- It does not claim the public GitHub route is exhaustive of private author
  materials.
- It does not claim all source fixture rows have been fully interpreted.
- It does not claim M19 should become a standalone monograph chapter.
