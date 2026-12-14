# BR-EXP-01 Source Evidence

Retrieved: 2026-07-13

## Public Sources

- ReScience submission issue 67:
  https://github.com/ReScience/submissions/issues/67
- Detailed review comment, based on repository commit `2592e2e`:
  https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879
- Replication repository README:
  https://github.com/jkharv/poincare_oscillator
- Original paper DOI: https://doi.org/10.1103/PhysRevE.50.5077

## Technical Anchors

### BR-S1: Evidence Roles

Source support: BR-C00 | https://github.com/ReScience/submissions/issues/67 | "Glass L, Sun J. Periodic forcing of a limit-cycle oscillator: Fixed points, Arnold tongues, and the global organization of bifurcations."
Source support: BR-C00 | https://github.com/ReScience/submissions/issues/67 | "https://github.com/jkharv/poincare_oscillator"
Source support: BR-C00 | https://github.com/ReScience/submissions/issues/67 | "Programming language:"
Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "The review is based on the commit [jkharv/poincare_oscillator @2592e2e](https://github.com/jkharv/poincare_oscillator/commit/2592e2e97112f7aea9c4f9140365696b7ee52116)."

The submission links an original 1994 paper, a Julia replication repository,
and a ReScience review tied to a specific repository commit. These are distinct
source, implementation, and review witnesses; none alone establishes author
intent or complete replication.

### BR-S2: Incomplete Replication Scope

Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "Overall, the authors successfully replicate the main results of an important model that describes the periodic stimulation of biological oscillators"
Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "In Section VI of the original paper, the authors explain that one of the numerical difficulties in the computations is the effect of initial conditions. I would be curious to know if these difficulties are also encountered in the replication."
Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "Figures 2 and 5 of the original paper explore the interval $b \in [0, 2.5]$. On the other hand, the replication analyses the interval $b \in [0, 2]$."
Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "Given that the main results were successfully replicated, I was wondering why Fig. 6 and Fig. 8 of the original paper were not replicated."

The reviewer reports successful reproduction of major phase-locking results,
but asks why the replication studies `b` only through 2 rather than the
original paper's 2.5, why original Figures 6 and 8 were not reproduced, and
whether original-paper initial-condition difficulties were encountered.

### BR-S3: Conflicting Implementation Details

Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "Figures 2.d and e are generated in the code by setting $k=500$. I would have expected for $k=50$, given that $k=50$ was used to analyse the infinite relaxation limit in the previous figures and in the article."
Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "In Section 2 of the article, the authors state that Julia (version 1.7.2) was used. However, the README states that the version 1.8.0 has been used."

The review notes that Figures 2d/e use `k=500`, while `k=50` was used for the
infinite-relaxation approximation elsewhere. It also identifies Julia-version
ambiguity: the article says 1.7.2 while the README says 1.8.0.

### BR-S4: Scientific Claim Precision

Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "I would say that the model's behavior is replicated, not the model itself."
Source support: BR-C01 | https://github.com/ReScience/submissions/issues/67#issuecomment-1432797879 | "It is unclear how the black line, representing the period-1 instability boundaries, in Fig. 4 is calculated."

The reviewer recommends saying that the model's *behavior* was replicated,
rather than saying the model itself was replicated. The review also asks how
the black period-1 instability boundary in Figure 4 was calculated.

### BR-S5: No-Run Boundary

Source support: BR-C02 | https://github.com/jkharv/poincare_oscillator/blob/main/README.md | "This script takes about 25-30 minutes to run when using 16 threads."
Source support: BR-C02 | https://github.com/jkharv/poincare_oscillator/blob/main/README.md | "To install the dependencies enter the package manager and enter the following commands,"

The README estimates a 25-30 minute run on 16 threads and requires Julia
dependency installation. This exploratory task inspects text only; executing
that code is outside Tier B and outside the task.

## Interpretation Boundary

The review supports a finite unresolved set: main behavior reproduced, scope
and parameter choices incompletely reconciled, and claim wording requiring
qualification. It does not establish which unresolved interpretation is true.
