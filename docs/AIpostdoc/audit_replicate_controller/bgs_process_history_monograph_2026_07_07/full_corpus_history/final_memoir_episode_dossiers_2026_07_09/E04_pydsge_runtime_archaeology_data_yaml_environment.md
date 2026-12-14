# E04: pydsge Runtime Archaeology, Data, YAML, And Environment

## Background

pydsge was the closest public executable witness for the BGS project, but it
was not a clean library import leading directly to truth. It was an old
software stack, with compatibility shims, package-local YAML variants, data
format differences, cache issues, parameter transforms, and runtime scripts
that had to be made reproducible before their output could be interpreted.

## Chronology

The early temptation was to debug pydsge immediately. The senior PI correctly
objected that debugging code before knowing the candidate model could become
a wild chase. Later work reframed pydsge as a source/code witness. The agent
first had to recover the environment, capture the YAML/model witness, parse
the data correctly, and pin the surface being evaluated. Only then could
pydsge results enter the evidence ladder.

The runtime archaeology exposed concrete facts: the historical route used a
Python 3.8 conda environment; some package versions reported `UNKNOWN`; cache
directories had to be writable; the original author data used semicolon
delimiters and mixed date strings, while package-local runtime copies used
comma delimiters and normalized quarter labels. These are not clerical
details. For state-space likelihood work, a date parser or observable mapping
is part of the scientific object.

## Artifacts Inspected

- `M20_pydsge_yaml_runtime_compatibility_and_setup.md`
- `projectlib_estimation_current_pydsge_raw.py`
- `projectlib_qe_bgs_readme.md`
- `projectlib_qe_bgs_load_data.m`
- `BGS_est_data.csv`
- `bgs_rnk_exo.yaml`
- `d38_import_version_report.tsv`
- `d68_pydsge_setup_loglike_preflight.py`
- `d68_compatibility_shim_report.tsv`
- `d76_pydsge_setup_summary.tsv`
- `bgs_to_dsge_hmc_code_handoff_2026_07_09.md`

## User Critique

The senior PI asked where the data source was, revealing that even late
handoff documents had hidden a crucial part of the replication object. A
handoff that names only D-series package-local data files is insufficient if
the next agent cannot see the author CSV, construction script, observable
mapping, and package-local transformations.

## Failure Mechanism

The agent often treated a runnable script as the object. But a script depends
on environment, data, YAML, mode files, parameter ordering, parser policy, and
sample window. If these are not named, later parity or posterior claims float
free of the object they supposedly evaluate.

## Repair

The pydsge route must be documented as a chain: author data witness, data
construction script, author estimation script, YAML observable block,
package-local surface, package-local data copy, mode file, runtime script,
and evidence table. The TensorFlow handoff now states that the original CSV is
semicolon-delimited while the bridge copies are comma-normalized.

## Lesson

Runtime recovery is not replication. It becomes evidence only under a named
surface and data contract.

## Design Implication

The controller needs a `runtime_object_contract` before accepting numerical
evidence. It must record environment, data source, parser, observables,
parameter ordering, model file/YAML, mode/source, and claim class.

## Falsifier

If pydsge and a new implementation matched over multiple surfaces while
changing parser/data conventions freely, this lesson would be weaker. The
BGS experience suggests the opposite: small object mismatches were enough to
change the meaning of evidence.

## Deep Substrate Merge For V32/V33

The deep substrate turns this from a generic "record your environment" rule
into a BGS-specific runtime-object contract.

- `deep_episode_dossiers/M20_pydsge_yaml_runtime_compatibility_and_setup.md`
  records old Python 3.8 stack dependence, packages reporting `UNKNOWN`,
  compatibility shims, and the delimiter/date-parser distinction between
  author-style data and package-local normalized copies.
- `deep_episode_dossiers/M04_dynare_bridge_and_same_surface_likelihood.md`
  records that the Dynare bridge became useful only when the surface, data,
  parameter vector, and likelihood accounting were named.
- `deep_episode_dossiers/M14_synthetic_data_recovery_and_validation.md`
  records the implementation-versus-inference split for synthetic parity and
  known-truth checks.

For V32, E04 supports the chapters on executable witnesses, runtime
archaeology, and evidence-class ladders. It also supports the TensorFlow
handoff lesson: start with D296 synthetic parity, then D285 actual-data bridge
parity, while keeping the original author CSV as the provenance anchor.
