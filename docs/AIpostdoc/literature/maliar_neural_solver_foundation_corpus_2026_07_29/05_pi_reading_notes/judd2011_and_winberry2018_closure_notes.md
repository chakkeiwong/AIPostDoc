# PI Technical Notes: Judd (2011) And Winberry (2018)

Date: 2026-07-29

## Judd, Maliar, Maliar (2011)

Source: `02_citation_closure/source_attempts/judd2011_econstor.pdf`, DOI
`10.3982/QE14`, Econstor handle `10419/150320`.

The paper develops a generalized stochastic simulation algorithm and directly
separates approximation error from integration error. Its Sections 5--6 show
that one-node or low-node Monte Carlo integration can dominate the accuracy of
the solved policy, while deterministic quadrature or larger integration rules
can materially improve Euler errors. The paper also discusses numerical
stability, ill-conditioning, regularization, and fresh simulation-based error
assessment.

Mapping to the Maliar program: this supports a target-specific integration and
state/shock sampling ablation. It does not imply that quadrature can replace
the AiO product in a high-dimensional differentiable solver. Any variance
reduction must preserve the conditional product target or define a new target
and test it separately.

## Winberry (2018)

Source: `02_citation_closure/source_attempts/winberry2018_econstor.pdf`, DOI
`10.3982/QE740`, Econstor handle `10419/217124`.

The method approximates a high-dimensional cross-sectional distribution with a
finite parametric family and uses that representation for solving and Bayesian
estimating a heterogeneous-agent model. Sections 3--5 connect distribution
approximation, solution construction, simulation, and likelihood-based
estimation; the paper reports a Metropolis--Hastings estimation exercise and
explicitly discusses approximation error in the distribution representation.

Mapping to the Maliar program: this is evidence for making the downstream
criterion likelihood/posterior agreement rather than training residual alone.
It is not evidence that the Winberry representation or MCMC setup should be
transferred to Small NK or to the current `dsge_hmc` architecture.

## Evidence Boundary

Both notes are source-grounded technical reading notes for bounded role support.
They do not rank candidates, certify local code, establish posterior validity,
or close the literature survey.
