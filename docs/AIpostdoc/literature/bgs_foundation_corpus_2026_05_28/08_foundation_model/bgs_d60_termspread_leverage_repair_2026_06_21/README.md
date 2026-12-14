# BGS D60 Term-Spread / Leverage Repair

Date: 2026-06-21

This package implements the D60 supervised 4-hour debugging block:

```text
term-spread/leverage source-scale inspection
Hessian full-row/column artifact localization
remaining D59 blockers: LEV, phi_y, theta, lamb_cbl, pac
```

D60 starts from D59F/D59G, not from D58. It uses package-local copies and
bounded Dynare diagnostics only. It must not edit source YAML/data/model files
or claim final BGS truth unless final code/doc gates pass.

