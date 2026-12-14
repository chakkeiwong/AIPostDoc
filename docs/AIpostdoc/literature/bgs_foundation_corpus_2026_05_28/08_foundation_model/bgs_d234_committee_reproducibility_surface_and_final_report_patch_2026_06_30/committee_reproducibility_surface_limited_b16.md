# Committee Reproducibility Surface For The Limited-B16 Bridge

Verdict: `D234_REPRODUCIBILITY_SURFACE_RECORDED_REPORT_PATCH_READY`

The current reproducible code surface is the limited-B16 pydsge--Dynare bridge,
not the final BGS model. The surface consists of a copied pydsge YAML file, a
copied data file, a Dynare replay `.mod` file, a Dynare mode object, a mapping
table, and an objective-accounting table. These are package-local copies, so a
fresh student can inspect and rerun them without editing the original source
YAML or data.

The central numerical equality is the same-surface likelihood comparison. At
the declared raw-mode point, pydsge reports likelihood
`-952.7910998947327` and Dynare implies likelihood
`-952.8445861069526` after prior accounting. The residual is
`0.05348621221992289` log units. That is
strong evidence that the two software stacks are evaluating the same local
state-space likelihood on the restricted B16 surface.

This does not make limited B16 final BGS code. It does not prove posterior
convergence for the full model, does not validate official lower-bound
counterfactual masks, does not validate QE/CBL structural effect sizes, and
does not close synthetic or known-truth validation. D232 and D233 remain active
boundaries for synthetic validation and OBC comparator evidence.

Environment warning: `D139A_SAME_SURFACE_PYDSGE_DYNARE_BLOCKED_WITH_EXACT_REASON: ModuleNotFoundError: No module named 'pydsge'; environment /home/chakwong/miniconda3/envs/tfgpu`. This warning means future reruns should
use the pydsge-capable BGS environment or a clean one-command harness. It does
not erase the preserved objective-accounting evidence.
