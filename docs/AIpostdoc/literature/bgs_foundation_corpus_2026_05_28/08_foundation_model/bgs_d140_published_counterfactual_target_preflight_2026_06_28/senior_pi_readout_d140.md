# Senior PI Readout: D140

## Bottom Line

We should not challenge the published BGS headline LSAP counterfactual on the
evidence currently in hand.

D140 ran the public author counterfactual path using the public author metadata
and stored result dictionary. The numbers reproduce the headline claims closely:

| target | paper phrase | D140 author-output result |
| --- | --- | ---: |
| inflation | about `-0.9` annually | `-0.89652922667113` |
| investment | nearly `+8` percent | `+7.944702638945252` |
| consumption | about `-1.2` percent | `-1.1551950065782763` |

## What This Means

This resolves the exact Goal-2 headline-counterfactual question in favor of
replication from the public author outputs. The remaining BGS issues are not
"the headline author-output counterfactual cannot be reproduced." They are
separate issues about model interpretation, whether our independent restricted
B16/Dynare reconstruction should be used for other claims, and whether a fuller
independent reconstruction can be made to match this author-output branch.

## What Was Run

The run used:

```text
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python
```

and executed:

```text
run/d140_counterfactual_author_path_preflight.py --sample-cap 0
```

The stored author result dictionary has `2000` draws. The run completed in
`409.692544` seconds.

## Caveat

There were `8/2000` simulation flags in two intermediate masked paths
(`sim1` and `sim2`). Baseline and the final all-LSAP counterfactual path had
zero flags. This is worth recording, but it is not enough to accuse the paper of
being wrong.

## Recommended Next Step

Close Goal 2 as a replicated author-output headline target. The next useful
project step is to update the final BGS report so it separates three claim
classes:

1. public author-output headline counterfactual: replicated by D140;
2. our pydsge-Dynare same-surface B16 bridge: passed by D139A with limits;
3. independent full BGS truth/full-54/active-CBL/Dynare counterfactual: still
   not certified.
