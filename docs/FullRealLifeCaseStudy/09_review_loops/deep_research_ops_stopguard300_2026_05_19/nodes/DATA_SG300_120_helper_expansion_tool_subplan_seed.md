# DATA-SG300-120: Helper Expansion Tool Subplan Seed

Date: 2026-05-20
Operation id: `OP-120`
Selected node: `CH-DATA-STATE-ORDER-OBS-MATRIX-02`
Primary node: `DATA-SG300-OBS`
Target chapter: Tool design and data/measurement
Review target: `postdoc_substance`

## Subplan Seed

Build a helper-expansion resolver that reads YAML model equations and observable expressions, then
emits:

- observable row;
- helper expression;
- current state dependencies;
- lag dependencies;
- lead/expectation dependencies;
- intercept/constant;
- solved-state requirement;
- likelihood claim limit.

## Acceptance Test

For BGS, expand `dy`, `dc`, `di`, `dw`, and `excessreturnkb`, and reject production observation
matrix readiness until a solved-state manifest and lead/expectation policy are supplied.
