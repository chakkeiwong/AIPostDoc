# DATA-SG300-184: Data Chapter Package Integration Draft

Date: 2026-05-20
Operation id: `OP-184`
Selected node: `DATA-SOLVED-STATE-MANIFEST-03`
Primary node: `DATA-SG300-OBS`
Operation type: `chapter_writing_operation`
Target chapter: Data and measurement
Review target: `chapter_package`

## Integrable Chapter Claim

The BGS case now supports a coherent diagnostic data chapter section:

1. The YAML defines eleven observable formulas and helper definitions.
2. The local final CSV contains the eleven YAML observable columns, with extra columns treated as
   auxiliary fixture information.
3. pydsge exposes separate data-loading and state-to-observable APIs.
4. The diagnostic data contract is documentable, but production observation-matrix and likelihood
   readiness are blocked by solved-state, helper, lead, covariance, and OBC-runtime gates.

## Proposition-Like Statement

**Proposition (diagnostic data contract only).** Given the local BGS YAML and final CSV fixture, the
eleven-row observable list is sufficient for a diagnostic documentation contract but insufficient for
a production pydsge likelihood contract unless a solved-state manifest, observation-function map,
covariance contract, and OBC runtime semantics are also supplied.

## Proof Sketch

The premise follows from YAML observable rows and final CSV column matching. Insufficiency follows
from the pydsge API separation: data-loading methods read DataFrames, whereas `obs`/`o_func` require
state representations. Lead-dependent `GZSpread` and covariance role separation supply concrete
counterexamples to the shortcut from observable names to likelihood readiness.

## Claim Limit

This is chapter-useful and self-contained. It is not likelihood readiness.
