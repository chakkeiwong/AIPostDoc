# MX-EXP-01 Source Evidence

Retrieved: 2026-07-13

## Public Sources

- ReScience submission issue 96:
  https://github.com/ReScience/submissions/issues/96
- Original article DOI: https://doi.org/10.3389/fphys.2021.699152
- Replication repository linked by the submission:
  https://gitlab.univ-lille.fr/cedric.lhoussaine/glucoseuptake_sglt1_glut2/
- Review comments used below:
  https://github.com/ReScience/submissions/issues/96#issuecomment-3757000234,
  https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447,
  https://github.com/ReScience/submissions/issues/96#issuecomment-3767578998,
  https://github.com/ReScience/submissions/issues/96#issuecomment-4047408900,
  https://github.com/ReScience/submissions/issues/96#issuecomment-4509337190,
  and https://github.com/ReScience/submissions/issues/96#issuecomment-4552820065

## Technical Anchors

### MX-S1: Scientific Ambiguity

Source support: MX-C3757000234 | https://github.com/ReScience/submissions/issues/96#issuecomment-3757000234 | "How was the redundancy of equations decided? The equations were simply identical? Or somehow equivalent?"
Source support: MX-C3767578998 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767578998 | "A number of parameters do not have any annotation other than units and a reference to cellml file, so not clear what they mean."
Source support: MX-C3767578998 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767578998 | "There are also several parameters for which it is indicated that `Function of this parameter unclear`."
Source support: MX-C3767578998 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767578998 | "Some numeric parameters are defined as variables and have explicit time dependence. Is that intended?"
Source support: MX-C3767578998 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767578998 | "Line 53 says `I don't know what to do with it yet`."
Source support: MX-C4509337190 | https://github.com/ReScience/submissions/issues/96#issuecomment-4509337190 | "sections for parameters/variables since Afshar et al. does not explain them."

Reviewers ask whether allegedly redundant equations are identical or merely
equivalent, why some parameters are time-dependent, what several unclear or
unknown variables mean, and why code contains comments such as “I do not know
yet.” The authors later report that some unknown descriptions cannot be filled
because the original paper does not explain them.

### MX-S2: Conflicting Scientific Results And Claims

Source support: MX-C3757000234 | https://github.com/ReScience/submissions/issues/96#issuecomment-3757000234 | "sounds a bit misleading to me as we learn later that not all the figures matched."
Source support: MX-C3757000234 | https://github.com/ReScience/submissions/issues/96#issuecomment-3757000234 | "You emphasize that the results without normalization are off by two orders of magnitude but do not comment on the fact that they give opposite qualitative results."
Source support: MX-C4047408900 | https://github.com/ReScience/submissions/issues/96#issuecomment-4047408900 | "Working further with the model revealed an error from Afshar et al. in their model with a sign error and a paracellular flux going in the wrong side."
Source support: MX-C4509337190 | https://github.com/ReScience/submissions/issues/96#issuecomment-4509337190 | "the relative value of this flux is negligible compared to the fluxes"

The review says “reproduce all their figures” is misleading because not all
figures matched. It also notes that normalized and unnormalized cell-volume
results differ by two orders of magnitude and have opposite qualitative
directions. Later work reports a sign error in the original model's
paracellular glucose flux, while also saying that flux is negligible.

### MX-S3: Runtime And Environment State

Source support: MX-C3767023447 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447 | "we have uncovered an incompatbility with the last version of Julia (1.12)."
Source support: MX-C3767023447 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447 | "For now, the latest version of Julia does work."
Source support: MX-C3767023447 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447 | "It starts with installing 375 dependencies, displaying their version numbers but no further information about their origin."
Source support: MX-C3767023447 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447 | "Next, it downloads 95"
Source support: MX-C3767023447 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447 | "Next, the script generating Fig. 1 fails with the error message"
Source support: MX-C3767023447 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447 | "The remaining scripts run fine, and in the end I have all figures except for Fig. 1."
Source support: MX-C4047408900 | https://github.com/ReScience/submissions/issues/96#issuecomment-4047408900 | "We managed to solve the problem for Figure 1, to remove the warning for the figures and to prevent displaying of the figures in the execution."
Source support: MX-C4509337190 | https://github.com/ReScience/submissions/issues/96#issuecomment-4509337190 | "We pushed the last version of the paper and an updated code according to the various comments both of you made."
Source support: MX-C4552820065 | https://github.com/ReScience/submissions/issues/96#issuecomment-4552820065 | "I could reproduce all your figures using the provided instructions, and the figures I get look identical to yours, though they differ at the bit level."

Review attempts encounter missing Julia dependencies, incompatibility between
Julia versions, hundreds of dependencies/artifacts, display assumptions, and
figure-specific failures. Another reviewer reproduces most but not all figures
in a different environment. Later, the authors update dependencies and remove
display behavior; a reviewer eventually reproduces all figures, though not
bit-identically.

### MX-S4: Reader-Facing Repair

Source support: MX-C3757000234 | https://github.com/ReScience/submissions/issues/96#issuecomment-3757000234 | "sounds a bit misleading to me as we learn later that not all the figures matched."
Source support: MX-C3757000234 | https://github.com/ReScience/submissions/issues/96#issuecomment-3757000234 | "How was the redundancy of equations decided? The equations were simply identical? Or somehow equivalent?"
Source support: MX-C3757000234 | https://github.com/ReScience/submissions/issues/96#issuecomment-3757000234 | "You emphasize that the results without normalization are off by two orders of magnitude but do not comment on the fact that they give opposite qualitative results."
Source support: MX-C3767578998 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767578998 | "Line 145 says `I do not know yet`."
Source support: MX-C4509337190 | https://github.com/ReScience/submissions/issues/96#issuecomment-4509337190 | "We pushed the last version of the paper and an updated code according to the various comments both of you made."

The review requests explanation of equation redundancy, qualification of “all
figures,” discussion of opposite qualitative behavior, and cleanup of unknown
or placeholder code comments. The authors report
corresponding paper and code changes before acceptance.

### MX-S5: Restart And Decision State

Source support: MX-C3767023447 | https://github.com/ReScience/submissions/issues/96#issuecomment-3767023447 | "The remaining scripts run fine, and in the end I have all figures except for Fig. 1."
Source support: MX-C4509337190 | https://github.com/ReScience/submissions/issues/96#issuecomment-4509337190 | "We pushed the last version of the paper and an updated code according to the various comments both of you made."
Source support: MX-C4509337190 | https://github.com/ReScience/submissions/issues/96#issuecomment-4509337190 | "sections for parameters/variables since Afshar et al. does not explain them."
Source support: MX-C4552820065 | https://github.com/ReScience/submissions/issues/96#issuecomment-4552820065 | "This looks good to go for me! I could reproduce all your figures using the provided instructions, and the figures I get look identical to yours, though they differ at the bit level. And the paper looks fine as well."

The review unfolds across partial comments, revisions, environment reports,
remaining code comments, and final reviewer acceptance. A useful handoff must
preserve unresolved scientific meanings while allowing reader-facing cleanup
and environment documentation to continue.

## Interpretation Boundary

Later reproduction and acceptance strengthen reproducibility evidence but do
not prove every source equation, parameter meaning, or sign interpretation.
This task must keep those ledgers distinct.
