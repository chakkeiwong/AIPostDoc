# BANK-SG300-079: C.75 Definition-Witness Gap

Date: 2026-05-19
Operation id: `OP-079`
Selected node: `CH-BANK-C75-TEX-SOURCE-OR-DEFINITION-WITNESS-05`
Primary node: `BANK-SG300-C75`
Target chapter: Banking mechanism
Review target: `node_execution`

## Research Question

What exact witness would close the C.75 sign fork without overclaiming?

## Required Witnesses

At least one of the following is needed:

1. author TeX/source showing whether C.75 was generated with a plus or minus sign;
2. explicit paper definition that `Omega_t` is the negative of `Lambda_t/Lambda_{t-1}` log
   deviation;
3. explicit definition that the displayed `r^d` in C.75 is the negative of the YAML `rd`;
4. author correction or erratum;
5. independent source-generation script reproducing the paper's displayed equation from primitives.

## Current Evidence

The run has:

- rendered PDF plus sign;
- YAML and most diagnostic branches using minus;
- conditional SDF identity supporting minus under shared convention;
- no local TeX/source definition witness.

## Disposition

The C.75 branch is `documented_candidate_model_ACCEPT_branch_local` for the YAML-minus world and
`blocked_pending_definition_witness` for final adjudication.
