# Blocked Actions

Date: 2026-06-10

Artifact class:

```text
no_run_authoring_template_blocked_actions
```

## File Blocks

The package must not contain:

```text
*.mod
*.yaml
*.yml
```

The markdown template must not be renamed into a model/configuration file.

## Execution Blocks

Blocked actions:

```text
candidate_model_authoring
clean_mod_file_creation
yaml_editing
pydsge_installation
pydsge_runtime_ladder
dynare_runtime_debugging
dynare_execution
pydsge_execution
empirical_replication
posterior_or_likelihood_work
thesis_snapshot_or_final_pdf_claim
product_capability_claim
implementation_readiness_claim
funding_panel_readiness_claim
```

## Syntax Blocks

The template surface must not introduce executable declarations, runtime commands, calibration
assignments, initial conditions, or YAML configuration blocks.

Blocked examples:

```text
Dynare declarations
pydsge model objects
YAML key-value source edits
simulation commands
posterior or likelihood commands
```

## Claim Blocks

Blocked claims:

```text
the BGS model
corrected BGS model
executable BGS model
runtime-validated BGS model
empirically replicated BGS model
thesis progress
product capability
implementation readiness
funding/panel readiness
```

## Escape Hatch

If a future agent believes an executable model, YAML edit, or runtime ladder is now justified, that
requires a new plan and evidence contract outside this package. This package cannot authorize it.
