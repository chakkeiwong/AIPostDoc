# Snapshot 08 Regression Fixture Rejection Review

Date: 2026-06-02
Target: `ai_postdoc_regression_fixture_review`

## Fixture Rejection Rows

| fixture | current-schema rejection reason | verdict |
| --- | --- | --- |
| `docs/AIpostdoc/foundations/bgs_foundation_2026_05_23/foundation_chapters.tex` | generic/reconstructed foundation without accepted current GK2013 substrate linkage and current reader-facing gate | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07/thesis_snapshot_07.tex` | older snapshot lacks current GK2013-first foundation package and current source/derivation linkage | REJECT |
| `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_07_v2/thesis_snapshot_07.tex` | visible raw `Equation metadata` and audit IDs in reader-facing prose | REJECT |
| legacy pre-MS10 `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex` | OccBin/lower-bound-first foundation order no longer matches accepted current GK2013 primary foundation | REJECT_AS_SUPERSEDED |

## Current Artifact Contrast

| check | current Snapshot 08 result |
| --- | --- |
| primary foundation | GK2013 constrained-bank QE |
| displayed equations | 16/16 labeled |
| raw audit metadata in TeX/rendered text | absent |
| BGS extension gaps | visible |
| no-run boundaries | visible |

## Verdict

```text
ACCEPT_LOCAL_REGRESSION_FIXTURE_REJECTION
```
