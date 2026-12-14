# BGS Survivor Source And Dynamic Signature Discrimination Runbook

Date: 2026-06-14

Plan:

```text
docs/plans/bgs_survivor_source_dynamic_signature_discrimination_gate_plan_2026_06_14.md
```

Package:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_survivor_source_dynamic_signature_discrimination_gate_2026_06_14/
```

## Objective

Discriminate among the 8 finite BGS candidates that survived the 0.859BC first executable ladder.

This is a no-new-runtime evidence synthesis. It uses:

```text
source/code branch witness packages
0.859BB branch-stress residual signatures
0.859BC first-ladder check/eigen signatures
source/guard boundary matrix
```

## Command Run

```bash
python3 docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_survivor_source_dynamic_signature_discrimination_gate_2026_06_14/run/build_survivor_discrimination.py
```

The script reads the 0.859BC ladder summary and writes:

```text
branch_evidence_weight_table.md
survivor_discrimination_matrix.md
run/survivor_discrimination.tsv
```

## Runtime Boundary

No new Dynare/Octave/pydsge runtime was started in this package. The dynamic signatures are copied
from the already-closed 0.859BC ladder package.

This package did not run:

```text
simulation
estimation
likelihood/posterior
MCMC/HMC
empirical data/code
YAML edits
new model-file authoring
```

## Result In One Line

```text
L64A/L68A/EQ8A becomes the planning-leading survivor with limits; all eight first-ladder survivors remain live for final-report honesty.
```

