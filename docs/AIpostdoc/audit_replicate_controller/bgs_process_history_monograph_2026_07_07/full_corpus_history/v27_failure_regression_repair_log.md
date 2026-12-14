# V27 Failure-Regression Repair Log

Date: 2026-07-08

## Repair Target

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.tex
```

## Trigger

The failure-regression audit found partial/fail rows for:

```text
FM15 too-small-document regression
FM16 artifact-list regression
```

## Required Repair

Patch V27 body, not merely sidecars, to state the two forbidden regressions:

- do not shrink or compress the report to avoid errors while leaving
  explanation missing;
- do not replace explanation with artifact lists, tables, paths, or ledgers.

## Status

```text
REBUILT_AND_VALIDATED_WITH_LONGFORM_LIMIT
```

## Patch Applied

Patched:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v27.tex
```

Inserted a body section:

```text
The two regressions this version must not use
```

The section states that V27 cannot pass by shrinking away from substance and
cannot pass by retreating into artifact lists. It frames implementation-object
lists as contracts that require surrounding explanatory prose, examples,
validators, kill tests, and residual risks.

## Rebuild And Validation Evidence

Commands run on 2026-07-08:

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v27.tex
pdftotext bgs_replication_bumpy_ride_monograph_v27.pdf bgs_replication_bumpy_ride_monograph_v27_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v27.pdf
wc -w bgs_replication_bumpy_ride_monograph_v27_pdf_text.txt
rg -n "The two regressions this version must not use|shrinking away from substance|artifact lists|too-small-document|artifact-list" bgs_replication_bumpy_ride_monograph_v27_pdf_text.txt
python3 -m pytest tests/test_audit_replicate_cli.py
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

Results:

```text
latexmk: passed, 74 pages, 374119 bytes
pdftotext: passed
pdfinfo: 74 pages
wc -w: 17,423 words
rendered text scan: Phase 66 anti-regression section found
focused controller pytest: 35 passed
audit-replicate mission-control validator: accepted
global AI Junior PI mission-control validator: accepted
```

## Remaining Limit

This repair closes the Phase 66 failure-regression checkpoint for V27. It does
not make V27 the final 100--200 page memoir and does not implement the future
validators named in the design chapters.
