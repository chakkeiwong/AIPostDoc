# Source-Copy Consistency Policy

Date: 2026-06-14

## Purpose

The baseline/delta atlas is a consistency exercise before debugging. It should be source-led and
mathematically conservative.

## Copy What Matters

The atlas should copy or closely reproduce:

- equation order;
- mathematical expressions;
- definitions of variables and parameters;
- timing conventions;
- source labels and equation numbers;
- code/YAML line anchors where available.

The atlas should use attribution and exact source locations for every copied or reconstructed
mathematical unit.

## Prose Policy

Short exact source-prose snippets are allowed when wording matters for ambiguity. Long source prose
should be paraphrased in the report body. The report must not present bulk copied prose as original
final exposition.

## Consistency Columns

Every material row should try to answer:

```text
source location
source math / claim
source notation
unified notation
baseline role
BGS delta
consistency status
ambiguity or missing step
branch implication
pre-debug action
```

## Priority

Completeness of the mathematical skeleton is more important than elegant prose. Elegant prose can
come later. The first atlas should expose inconsistencies rather than smoothing them over.

## Non-Claims

This policy does not authorize runtime, `.mod` editing, YAML editing, candidate generation,
simulation, estimation, branch truth, BGS correctness, or thesis progress.
