# Final Review-Committee BGS Replication, Code, Derivation, And Verdict Dossier

Date: 2026-06-28

## Executive Verdict

The review-committee verdict should be deliberately split by claim class.

First, the public author-output path reproduces the headline LSAP
counterfactual magnitudes reported in the paper. D140 loaded the public author
metadata and stored result dictionary, followed the author `counterfactuals.py`
sequence without running a new posterior, and obtained:

| target | paper claim | D140 author-output result |
| --- | ---: | ---: |
| annual inflation | about `-0.9` | `-0.89652922667113` |
| investment | nearly `+8` | `7.944702638945252` |
| consumption | about `-1.2` | `-1.1551950065782763` |

Second, the leading independent package-local B16 reconstruction has a
pydsge-Dynare same-surface likelihood bridge with limits. D139A matched the B16
raw/mode surface in pydsge and Dynare, with a likelihood residual of
`0.05348621221992289` and a remaining objective gap explained mainly by the
known prior-normalization/accounting residual.

Third, the B16 candidate is the lead package-local code/report endpoint with
strong-tau diagnostic support, but this is still not unique BGS truth. D137/D138
certify only the strong-tau-with-limits endpoint, not active `lamb_cbl`, full
Section 5/full-54 truth, independent Dynare counterfactuals, or posterior
economic interpretation.

Therefore, the final scientific verdict is:

```text
The paper's public author-output headline counterfactual is replicated with
limits. Our independent B16 pydsge-Dynare reconstruction is internally bridged
on a restricted/same-surface endpoint. The full unique BGS model remains
unresolved because active CBL/full-54/independent-counterfactual claim classes
are not certified. The evidence does not justify accusing the published paper
of a wrong headline LSAP counterfactual.
```

## What Was Actually Replicated

### Author-Output Headline Counterfactual

D140 followed the author-code core:

```text
load bgs_final0_meta.npz
-> mod0.load_estim()
-> load bgs_final0_res.npz
-> simulate baseline
-> switch off e_cbl
-> switch off e_qe_b
-> switch off e_qe_k
-> compute all-LSAP effects as sim0 - sim4
```

The stored public result dictionary contains `2000` draws:

```text
pars=(2000,66), init=(2000,85), resid=(2000,87,11), flags=(2000,)
```

The tested path used the historical py38 pydsge environment:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python
```

The D140 full runtime completed in `409.692544` seconds. Baseline, no-CBL-no-QE
bond, and no-CBL-no-QE-bond-no-QE-capital paths had zero simulation flags.
Two intermediate masks had `8/2000` flags; this is a numerical caveat, not a
headline contradiction.

### Pydsge-Dynare Same-Surface Bridge

D139A answered a different question: can the leading package-local B16 surface
be represented consistently in pydsge and Dynare?

The D139A bridge passed for the raw/mode B16 surface:

| component | value |
| --- | ---: |
| pydsge raw `lprob` | `-992.0206707582074` |
| pydsge likelihood | `-952.7910998947327` |
| pydsge prior | `-39.22957086347467` |
| Dynare objective | `-993.8438` |
| Dynare implied likelihood | `-952.8445861069526` |
| likelihood residual | `0.05348621221992289` |
| prior-normalization residual | `1.7696430295727268` |

This is good evidence for cross-implementation consistency on that surface. It
is not evidence that B16 is the unique BGS model or that Dynare independently
replicates the author-output counterfactual.

## Derivation, Typo, And Ambiguity Record

The reconstruction did not begin from arbitrary code debugging. It first built
the source-led baseline:

```text
GK2013 bank/QE foundation
-> Smets-Wouters/Pfeifer macro backbone
-> ZLB/OBC method layer
-> BGS delta and ambiguity map
```

The durable derivation and ambiguity record is not repeated in full here. It is
part of the dossier:

| evidence | role |
| --- | --- |
| `bgs_source_math_baseline_delta_atlas.md/.pdf` | source-led baseline and BGS delta atlas |
| `bgs_typo_ambiguity_branch_ledger_2026_06_09.md` | active typo/ambiguity ledger |
| `master_node_derivations.pdf` | source-grounded derivations for live branch nodes |
| `d83_cbl_derivation_note.md` | CBL zero/effect derivation note |

The most important unresolved ambiguity classes are:

| issue | status | consequence |
| --- | --- | --- |
| line 64/C.75 deposit-rate sign | unresolved conflict between printed equation and YAML/Euler reading | retain branch quarantine; no paper-error claim |
| line 68/C.77 new-bank asset base | source-favored bank-held branch, YAML comparator retained | source-favored planning only |
| SW/Pfeifer/BGS capital law coefficient | source-favored with executable comparator warning | keep branch warning visible |
| CBL active/liquidity convention | unresolved executable/model-design issue | active `lamb_cbl` not repaired |
| OBC/ZLB method layer | static/source hook separated from runtime validation | no method overclaim |

## Code Modification Record

No original source YAML, data, or model file was edited as part of the final
D139A/D140 evidence.

All executable or diagnostic changes are package-local:

| package | modification class | purpose |
| --- | --- | --- |
| D139A | package-local B16 YAML/data/mode copies and Dynare replay `.mod` files | same-surface pydsge-Dynare accounting |
| D139A | generated mapping/accounting tables | document observable, parameter, prior, and objective bridge |
| D140 | downloaded public author `meta` and `res` outputs into package | source-faithful author counterfactual runtime |
| D140 | in-process compatibility shims | historical pydsge/grgrlib import compatibility |
| D141 | report/index/validation files | committee-readable final synthesis |

The final code index is:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d141_final_review_committee_dossier_2026_06_28/final_code_reproducibility_index_d141.md
```

## Final Claim Taxonomy

| claim | verdict |
| --- | --- |
| BGS public author-output headline LSAP counterfactual | replicated with limits |
| D139A pydsge-Dynare B16 raw/mode likelihood bridge | passed with limits |
| D137/D138 strong-tau B16 endpoint | passed with limits |
| detailed derivation/typo/ambiguity record | documented, unresolved nodes retained |
| active `lamb_cbl` repair | not certified |
| full Section 5/full-54 BGS truth | not certified |
| independent Dynare replication of author-output counterfactual | not certified |
| posterior moments/economic interpretation for final BGS | not certified |
| unique corrected BGS model | not certified |
| justified accusation that published headline counterfactual is wrong | no |

## Scientific Verdict

The fairest scientific reading is that the published headline counterfactual is
reproducible from the public author outputs, while our independent
reconstruction remains a carefully documented partial reconstruction with
explicit unresolved branches.

The paper remains difficult to reconstruct because the text/code record has
real ambiguities and because active-CBL/full-54 claim classes were not
independently certified. But D140 materially changes the endpoint: the headline
LSAP numbers themselves are no longer a credible target for accusation under the
evidence we have. The correct final report is therefore not a paper-error
report. It is a high-detail replication-and-limits dossier.

## Remaining Work If A Stronger Claim Is Required

A stronger project would need a separately authorized phase that proves or
blocks:

1. independent Dynare counterfactual replication of the author-output headline
   path;
2. active `lamb_cbl` model-design resolution;
3. full-54/full Section 5 model restoration;
4. posterior economic moments and interpretation under the chosen final model;
5. a source-faithful answer to each live ambiguity branch, especially line 64.

Those are future stronger-claim gates. They are not prerequisites for the D141
committee verdict above.

## Required Nonclaims

```text
No source YAML/data/model edit.
No unique corrected BGS model.
No active lamb_cbl repair.
No full Section 5 BGS truth.
No full 54-parameter BGS truth.
No independent Dynare counterfactual replication.
No posterior moment or economic interpretation claim.
No claim that every BGS modeling choice is correct.
No justified published-paper error accusation.
```
