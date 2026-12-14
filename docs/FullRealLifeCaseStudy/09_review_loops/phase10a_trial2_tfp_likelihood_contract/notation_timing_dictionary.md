# Phase 10a Trial-2 TFP/Likelihood Contract Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## State-Space Objects

| Object | Required meaning | Current status |
| --- | --- | --- |
| `x_t` | ordered model state vector | blocked |
| `epsilon_t` | ordered structural shock vector | branch-dependent, not admitted |
| `A(theta)` | transition matrix or nonlinear transition operator | blocked |
| `B(theta)` | shock loading matrix | blocked |
| `y_t` | ordered observable vector | partial final-CSV/YAML map only |
| `H(theta)` | observation matrix/function | blocked |
| `R` | measurement-error covariance or zero-error policy | blocked |
| `M_t` | missingness/drop mask or missing-data policy | blocked |
| `theta` | fixed parameter/calibration vector | review-debt assumption node |
| `L(theta; y)` | reference likelihood/filter value | blocked |

## Candidate Assumption Nodes

| Node | Description | Status |
| --- | --- | --- |
| `SS-A1-BRANCH-ITER07B` | use `bgs-branch-iter07-b` as diagnostic branch source | exploratory only |
| `SS-A2-FINAL-CSV-OBS` | use final CSV observed columns and dates | final-data witness only |
| `SS-A3-YAML-OBS-SUBSET` | use YAML observable subset | partial measurement contract |
| `SS-A4-ZERO-MEASUREMENT-NOISE` | assume exact measurements | explicit assumption, not admitted |
| `SS-A5-DIAGONAL-MEASUREMENT-NOISE` | diagonal measurement covariance | explicit assumption, not admitted |
| `SS-A6-NO-MISSING-FINAL` | no literal final blanks | final artifact fact, not raw policy |
| `SS-A7-MISSINGNESS-POLICY` | raw-source fill/drop semantics | blocked |

## Gate Ladder

| Gate | Current status | Why it matters |
| --- | --- | --- |
| closed model branch | blocked | likelihood needs a transition system |
| state ordering | blocked | TFP tensors need fixed dimensions |
| shock ordering/covariance | blocked | filter noise model needs ordering |
| observable ordering | partial | final CSV and YAML subset differ |
| measurement covariance | blocked | likelihood is undefined without noise/zero-noise policy |
| missingness policy | blocked | raw fill/drop decisions alter likelihood |
| parameter vector | review debt | fixed-parameter validation needs values |
| reference filter | blocked | parity target needed before TFP claims |

## Rule

When a gate is not admitted, the agent should create assumption nodes and test contracts where safe,
but must label the result exploratory. It must not promote exploratory finite likelihood or shape
checks into scientific validity.

