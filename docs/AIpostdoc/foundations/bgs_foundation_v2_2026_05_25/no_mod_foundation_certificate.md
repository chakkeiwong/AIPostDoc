# No Local Baseline `.mod` Foundation Certificate

Date: 2026-05-25

Certificate type: no local `.mod` / no-run certificate.

## Precise Blocker

The primary foundation has inspectable external baseline code:

- CODE-001: `dnk.mod`
- CODE-002: `dnk_zlb.mod` plus `runsim_dnk.m`

Those files were inspected through raw GitHub URLs and recorded in `executable_code_registry.md`.
They were not cloned, installed, copied wholesale into the repo, or run. The current user
constraints prohibit cloning/installing packages and prohibit pydsge/posterior/likelihood jobs.
Dynare execution was not required for Stage 2 and has not been performed for Stage 3.

To avoid silently importing external code or claiming local execution, this package uses a
no-local-mod certificate instead of creating `baseline_model.mod`.

## Search And Evidence

Inspected:

- OccBin repository metadata for `occbin_20130531/model_dnk`;
- raw `dnk.mod`;
- raw `dnk_zlb.mod`;
- raw `runsim_dnk.m`;
- raw `Equations.tex`;
- local BGS YAML and diagnostic `.mod` witnesses.

## What This Certificate Allows

This certificate allows the foundation package to say:

```text
baseline code correspondence = cited_not_run external code
```

It does not allow:

- `baseline_model.mod` present;
- local Dynare run succeeded;
- code was installed or cloned;
- pydsge model executed;
- BGS implementation-ready model.

## Next Unblocker

If the PI wants a local executable baseline, the next safe action is to create a durable external
source/code cache with license/provenance review, then run a separate Dynare/OccBin build smoke
under an explicit run plan. That is outside this no-run package.
