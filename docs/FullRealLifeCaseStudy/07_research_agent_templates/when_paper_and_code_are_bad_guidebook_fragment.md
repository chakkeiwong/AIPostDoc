# Guidebook Fragment: When The Paper And Code Are Both Bad

Date: 2026-05-15T08:47:52+08:00

## The Real Situation

Many useful ideas arrive inside unreliable artifacts:

- a paper with typos, compressed notation, missing derivations, or AI-written prose;
- code written by a student or assistant that may not run;
- data scripts with undocumented transformations;
- appendices that do not quite match the implementation;
- replication packages that encode special cases rather than the published model.

The goal is not to defend or attack the paper. The goal is to decide whether there is a useful idea
worth salvaging.

## The Workflow

### 1. Triage Witnesses

Treat every artifact as a witness:

- paper;
- appendix;
- PDF parser output;
- page images;
- YAML/code;
- metadata;
- data scripts;
- related literature;
- algebraic tests;
- runtime diagnostics if later approved.

No witness is ground truth.

### 2. Build Problem Cards

Whenever something looks wrong, do not jump to "typo" or "bug." Open a problem card:

- anomaly;
- witness locations;
- competing hypotheses;
- primitive derivation target;
- tests;
- surviving worlds;
- rejected worlds;
- tool-design lesson.

### 3. Derive The Mathematical Artifact

Try to reconstruct the object from primitives:

- household FOC;
- intratemporal condition;
- portfolio FOC;
- banker balance sheet;
- net-worth transition;
- complementarity/ZLB system;
- measurement equation;
- state-space mapping.

### 4. Test Worlds

Use tests that reject specific worlds:

- algebraic residuals;
- sign-convention checks;
- timing checks;
- dimensional checks;
- steady-state/log-linearization checks;
- closure checks;
- measurement-data contract checks;
- later Dynare/TFP diagnostics.

### 5. Decide What Survives

Possible decisions:

- discard: no coherent idea survives;
- salvage reduced mechanism: useful idea visible but full artifact unusable;
- continue reconstruction: more derivation/evidence needed;
- request human/evidence input: blocked by real economic judgment or missing data/source evidence;
- full replication candidate: rare, only after gates pass.

## Good Prompts

### Problem Card Prompt

```text
For each anomaly, create a problem card. Do not claim typo or bug. Record witnesses, formulate
literal-paper, derivation-from-primitives, code/YAML, standard-literature, implementation-shortcut,
and paper-error/code-bug worlds. Derive the mathematical artifact where possible. Design tests and
reject only tested mappings.
```

### Anti-Drift Prompt

```text
Before any local repair, explain how the action serves the research-salvage objective. Do not make a
clean artifact by hiding unresolved problems. Do not generate Dynare/TFP code unless the readiness
gates pass.
```

### Decision Package Prompt

```text
Write a decision package: useful idea, clean surviving world, rejected worlds, unresolved problem
cards, prototype readiness, data readiness, tool gaps, and next prompt.
```

## Tool Design Lesson

The tool stack should not be a paper-to-code converter. It should be a forensic research workbench
for extracting signal from unreliable research artifacts.
