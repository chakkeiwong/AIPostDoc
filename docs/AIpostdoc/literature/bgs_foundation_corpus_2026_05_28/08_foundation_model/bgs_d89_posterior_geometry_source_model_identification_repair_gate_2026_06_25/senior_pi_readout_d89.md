# Senior PI Readout: BGS D89

Date: 2026-06-25

## Bottom Line

D89 says we should not keep trying H2/H3 sampler variants right now.

H2/H3 are not just "hard to sample." They implement paper-zero CBL effects in a
way that leaves an active CBL empirical process behind. H2 still has a lagged
CBL cashflow in old-bank net worth; H3 removes that cashflow, but both H2 and
H3 still estimate `rho_cbl` and `e_cbl` and still observe `CBL = cbl`.

That makes the current H2/H3 posterior block look like a source/model
identification problem, not a sampler syntax problem.

## Decision

Use D75-D as the next restricted posterior protocol candidate unless we first
open a new source-backed CBL observation/state-contract repair node.

```text
primary phase verdict:
D89_H2_H3_WEAK_IDENTIFICATION_OR_NONIDENTIFICATION_REPORTED_WITH_EVIDENCE

practical next direction:
D89_RETURN_TO_D75D_RESTRICTED_POSTERIOR_PROTOCOL_RECOMMENDED
```

## Evidence You Should Care About

| branch | bank CBL effect | CBL data/process still active? | implication |
| --- | --- | --- | --- |
| D75-D | positive current and lagged CBL channels | yes | restricted positive-anchor candidate |
| H2 | current bank incentive effect zeroed; lagged old-bank CBL cashflow remains | yes | paper-zero candidate is internally mixed |
| H3 | current and lagged bank-effect rows zeroed | yes | cleaner zero bank-effect branch, but still estimates an observed CBL process |

D88 already tried the sampler/proposal route: quoted sampler syntax works, but
RWMH Student, IMH Student, and normal four-block RWMH all failed raw and
whitened convergence gates. D89 adds the source/model reason for why another
blind sampler rung is not a good next move.

## What This Does Not Mean

This does not prove D75-D is the true BGS model. It does not prove H2/H3 are
wrong. It says that H2/H3 need a source-backed model/observation repair before
more posterior runtime is meaningful.

## Next Work Unit

```text
D90_D75D_RESTRICTED_POSTERIOR_PROTOCOL_OR_CBL_OBSERVATION_STATE_REPAIR_DECISION
```

Recommended default: run the D75-D restricted posterior protocol with explicit
nonclaims around fixed/profiled `lamb_cbl=0.149`.

Alternative: before any H2/H3 runtime, create a narrow CBL observation/state
repair node asking whether paper-zero effect should also remove/fix the CBL
observable/process or leave it as measurement-only.
