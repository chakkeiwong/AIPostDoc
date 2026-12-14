# Born-Pfeifer Technical Reading And Alignment Result

Date: 2026-07-13

Status: `REVIEWED_COMPLETE_TABLE2_AND_TABLE4_STAGE0_NO_MODEL_EXECUTION`

Lane: `audit_replicate_controller`

Milestone: `arc_milestone_07_second_paper_generalization_pilot`

## Outcome

The independent Born-Pfeifer Table 2 reconstruction passes. All 28 printed
cells match at two-decimal precision and the maximum Calvo-versus-Rotemberg
slope-identity residual is `1.734723475976807e-18`.

The same work exposes a material source-definition conflict that invalidates
the original one-definition Table 4 handoff:

- Gali (2015) equations (18), (20), and (36) use cross-weights and cancel the
  real-wage gap;
- the historical/pre-fix Born-Pfeifer welfare code uses those cross-weights;
- the 2025 corrigendum and current welfare code use same-slope weights; and
- under the pinned calibration the same-slope definition leaves real-wage-gap
  coefficient `lambda_p-lambda_w = 0.017805851063829793`.

This is a successful Table 2 reconstruction and a scientific redirect for
Table 4. It is not a failed Table 2 result and not a verdict that the
corrigendum is wrong.

## Evidence Contract Disposition

| Contract field | Result |
| --- | --- |
| Table 2 primary criterion | pass: 28/28 cells at printed precision |
| slope-identity veto | clear: maximum absolute residual `1.734723475976807e-18` |
| source-hash veto | clear for all six v2 diagnostic inputs |
| calibration ambiguity | classified: `alpha=1/3` reproduces the table; literal `0.3` does not |
| composite-definition criterion | conflict exposed: only Gali cross-weights satisfy the claimed cancellation property |
| runtime boundary | preserved: no MATLAB, Octave model, Dynare model, or retrieved runner executed |
| scientific promotion | Table 2 reconstruction only; Table 4 and welfare remain open |

## Table 2 Reconstruction

The implementation independently encodes WP51 equations (2.21)-(2.23) and
(3.7). It does not import or call the retrieved MATLAB mapping code.

Key checks:

- EHL/SGU cost ratio equals `1 + epsilon_w*epsilon_mrs`;
- the SGU branch is invariant to `epsilon_mrs`;
- implied Rotemberg cost decreases monotonically with the labor tax and reaches
  zero at tax rate one under the source formula;
- the no-fixed-cost ratio matches equation (2.21);
- Calvo and Rotemberg slopes match for every Table 2 row; and
- all source hashes remain pinned.

### Alpha Branch

| Framework | `alpha=1/3` | literal `alpha=0.3` | printed Table 2 |
| --- | ---: | ---: | ---: |
| SGU | `61.36` | `64.43` | `61.36` |
| EHL | `736.31` | `773.13` | `736.31` |

The printed table, declared labor share `2/3`, and dedicated code use the
`1/3` branch. The note's `0.3` may be rounding or an inconsistent calibration
label; author intent is not established.

## Composite-Definition Audit

Gali's signed Phillips curves are:

```text
pi_p[t] = beta E[t] pi_p[t+1] + kappa_p y_gap[t]
          + lambda_p w_gap[t]

pi_w[t] = beta E[t] pi_w[t+1] + kappa_w y_gap[t]
          - lambda_w w_gap[t].
```

The source definitions and independent diagnostic are:

| Definition | Price weight | Wage weight | Wage-gap coefficient | Code witness |
| --- | ---: | ---: | ---: | --- |
| Gali cross-weight | `0.14545454545454545` | `0.8545454545454546` | `-4.336808689942018e-19` | historical/pre-fix |
| corrigendum/current same-slope | `0.8545454545454546` | `0.14545454545454545` | `0.017805851063829793` | current |

The Gali residual is floating-point cancellation around exact zero. The
same-slope residual equals `lambda_p-lambda_w` at the tested tolerance.

What follows: the historical expression has Gali equation (36)'s cancellation
property, and the current expression matches the corrigendum.

What does not follow: that the corrigendum is wrong. The published article PDF
was not durably accessible, and the nonlinear welfare target may require an
argument not exhausted by the linear cancellation identity.

## Source And Identity Audit

The validated corpus manifest has 16 rows:

| Evidence status | Count | Meaning |
| --- | ---: | --- |
| `accepted_input` | 11 | technically inspected source or pinned code witness |
| `access_record_only` | 2 | published identity/access evidence, not equation evidence |
| `rejected_identity` | 3 | retained false route that cannot support the result |

Material identity findings:

- `ifdp635.pdf` is Henderson-Kim, not EHL; IFDP 640 is accepted;
- guessed `FEDS.2006.11` is an unrelated credit-market paper, not Sbordone;
- DOI `10.1086/ma.20.3585424` is a Primiceri comment, not the SGU
  medium-scale model; and
- `born_pfeifer_2018_published_article.pdf` is HTML, not a PDF.

The corpus manifest SHA-256 is
`fcbdbfacf9a8d14e2e435756fcbf07e4b9ce6bfff4ad8f8e29487a3e7ef943e5`.

## Run Manifest

| Field | Value |
| --- | --- |
| git commit | `f42a7efd313ef87cdad844c0b7b217cee39828f7` |
| worktree | dirty shared worktree; unrelated changes preserved |
| command | `CUDA_VISIBLE_DEVICES=-1 python3 .../born_pfeifer_table2_mapping.py --output-dir .../table2_mapping_v2_definition_audit_2026_07_13/full` |
| environment | Python `3.11.15`, executable from conda env `tfgpu` |
| CPU/GPU | CPU-only; GPU intentionally hidden before Python startup |
| data version | analytical paper table; no empirical data |
| seeds | N/A; deterministic computation |
| wall time | `0.019041131949052215` seconds |
| plan | `docs/plans/audit_replicate_second_paper_born_pfeifer_technical_reading_and_alignment_2026_07_13.md` |
| result JSON | SHA-256 `3f37de10ca0ad8d03e44316e84492029a2b43bd2a72fa2ee0039f75f077319be` |
| Table 2 CSV | SHA-256 `3ef8a03a99c05111d022c717ad911e11f3329de384406ed5a8976fae42f63801` |
| run manifest | SHA-256 `cc7d1a4064adf4af491e8de3d643be92f4b88fd874e290630a2615527439ac81` |

The environment probe found Octave `6.4.0` and Debian Dynare `5.0` already
installed under `/usr/lib/dynare/matlab`. It called `which('dynare')` only; it
did not load, preprocess, or execute a retrieved model. No installation is
currently needed.

## Preserved V1 Evidence

The original run was not overwritten:

| Artifact | SHA-256 |
| --- | --- |
| v1 result JSON | `245a7b68770cfdc8266ccb439994d0f5ad35f9d7a6a2c407b79d155035225921` |
| v1 Table 2 CSV | `3ef8a03a99c05111d022c717ad911e11f3329de384406ed5a8976fae42f63801` |
| v1 run manifest | `8320b9dc0a4cf361a3d7c744f8a802613532afbb0f1285e6b93669cbd00e16d9` |

The unchanged CSV hash confirms that the source-neutral v2 definition audit
did not change any Table 2 row.

## Evidence Ledgers

### Engineering Correctness

| Check | Status | Limit |
| --- | --- | --- |
| focused Python tests | `13 passed` | independent implementation tests only |
| source-neutral expression parser | pass | static active-code classification |
| JSON artifacts | valid | schema is local to this diagnostic |
| corpus JSONL paths/hashes | 16/16 pass | manifest correctness, not source truth |
| original artifact hashes | unchanged | custody evidence only |
| retrieved source mutation | none | generated Python/result files only |

### Numerical Validity

| Check | Status | Limit |
| --- | --- | --- |
| printed Table 2 cells | 28/28 match | paper reports two decimals |
| maximum slope residual | `1.734723475976807e-18` | double-precision analytical check |
| derived `lambda_w` difference from code constant | `4.531965080989409e-16` | declared calibration assumed |
| Gali cancellation | residual `-4.336808689942018e-19` | linearized equations only |
| same-slope residual identity | exact to `1e-18` tolerance | linearized equations only |

### Scientific Interpretation

| Proposition | Status | Boundary |
| --- | --- | --- |
| Table 2 mapping is reproducible under `alpha=1/3` | supported | not a global Calvo/Rotemberg equivalence claim |
| literal `alpha=0.3` generated the printed table | rejected by diagnostic | no final author-intent/typo verdict |
| current code matches corrigendum definition | supported statically | not runtime reproduction or correctness |
| historical code matches Gali cross-weights | supported statically | not runtime reproduction or welfare validity |
| Gali cross-weights cancel wage gap | supported algebraically and numerically | linear Gali system |
| corrigendum is wrong | not established | published article and nonlinear justification incomplete |

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept Table 2 reconstruction | pass | all mapping vetoes clear | `alpha` label provenance | preserve result and use as pilot evidence | exact replication or global equivalence |
| reject one-definition Table 4 handoff | stale premise | Gali cancellation conflict is material | nonlinear target justification | use two source-defined targets | corrigendum error |
| proceed to runtime design only | static phase complete | retrieved execution still protected | Dynare 5 compatibility and order-2 welfare behavior | reviewed 16-case composite ladder plus invariants | Table 4 reproduction or welfare validity |

## Negative-Result Classification

The definition conflict is not an implementation failure and not evidence
against the Table 2 scientific idea. It is a comparator-definition failure in
the proposed successor experiment. The Gali cross-weight and
corrigendum/current same-slope branches both remain scientifically viable as
source-defined runtime candidates. A two-definition run can discriminate their
reported-table behavior; it cannot by itself settle normative correctness.

## Post-Run Red Team

- Strongest alternative explanation: Gali equation (36)'s cancellation is not
  the only intended criterion for Born-Pfeifer's nonlinear policy target.
- What would overturn the current interpretation: a source-grounded derivation
  showing why same-slope weights are the relevant nonlinear object despite the
  linear wage-gap residual, or a valid published article source resolving the
  definition and rationale.
- Weakest evidence: the published main article is unavailable as a durable PDF,
  and no welfare code has run.
- Misleading-pass risk: a future current-code run could match corrigendum Table
  4 by construction and be misreported as mathematical validation. The runtime
  contract must label that as source/result alignment only.

## Review And Handoff

The compact material review and focused implementation re-review are complete.
They repaired raw-to-display scaling, both welfare-helper penalty-path checks,
and full residual/status/flag coverage in the preflight comparator. The final
local independent verdict is `AGREE`; the external Claude route was denied
before launch because it would disclose private workspace content, and no
content was sent.

The reviewed Stage 0 record is
`docs/AIpostdoc/results/audit_replicate_second_paper_born_pfeifer_table4_stage0_2026_07_13.md`.
The next frontier is a Tier C authorization decision for CPU-only execution of
the isolated generated model copies. No runtime authority, Table 4 result, or
welfare conclusion is inferred from the static result or review.
