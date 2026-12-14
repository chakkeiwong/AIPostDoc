# Parser Attempt 01 Log

Date: 2026-06-13

## Input Copy

Source draft:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

Isolated run copy:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

SHA256 for both source and run copy:

```text
72d78e747cbd17cf800e659ea39e487f9a8ba6a3e1a08287d84ee1c0cda7a016
```

The run copy was byte-identical to the source draft.

## Command

Working directory:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_parser_preprocessor_entry_2026_06_13/run
```

Command:

```text
timeout 60 dynare-preprocessor bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod onlyjson json=parse notime
```

## Output

Exit code:

```text
0
```

Stdout/stderr:

```text
Starting preprocessing of the model file ...
JSON written after Parsing step.
```

Generated parser artifact:

```text
run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run/model/json/modfile.json
```

No `.m` runtime files were generated in the isolated run directory.

## Command Boundary

This command was parser/preprocessor-only. It did not invoke:

```text
steady
check
stoch_simul
perfect_foresight
simulation
estimation
likelihood
posterior
MCMC/HMC
empirical data/code
```

## Attempt Verdict

```text
PARSER_ATTEMPT_01_EXIT_ZERO_JSON_PARSE_WRITTEN
```
