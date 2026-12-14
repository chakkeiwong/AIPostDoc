# D58-I pac Source And Repair Witness

Date: 2026-06-21

## Verdict

```text
PAC_REPAIR_NODE_LEGITIMATE_SOURCE_BACKED_BOUNDED
```

Claude read-only review returned:

```text
PASS_TO_CONTINUE
```

## Source Facts

Source file:

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml
```

Relevant source lines:

```text
34:     ~ pac*KH*kh = (RK/R)*(rk(+1)-rd)
35:     ~ pac*BH*bh = (RB/R)*(rb(+1)-rd)
244:     pac     : 1  # hhs portfolio adjustment costs (calibration by GK=1)
367:     pac     : [gamma,2.0,4.0]
```

The model equations and package-local Dynare bridge agree at the visible
equation level:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

The source calibration says `pac : 1` and comments that this is the GK
calibration. The source prior says `pac : [gamma,2.0,4.0]`. The D58 Dynare
bridge translated this as:

```text
pac,2.0,0.1,20,GAMMA_PDF,2.0,4.0
```

## D58 Failure Evidence

| surface | evidence | interpretation |
| --- | --- | --- |
| active `pac` W49 | optimizer returns `pac=0.1000000597`; Hessian has 97 nonfinite entries | active prior/support path is boundary-seeking |
| fixed low `pac=0.1000000597` W48 | Hessian has 625 nonfinite entries | low `pac` value alone breaks W48 covariance |
| fixed source-calibration `pac=1` W48 | inherited W48 surface is finite/PD | source calibration is not obviously broken |

## Authorized Variants

| variant | kind | rationale |
| --- | --- | --- |
| `d58i_w48_pac_fixed025_m4cov` | fixed_pac_discriminator | YAML calibrates pac=1 with note 'calibration by GK=1', while D58 active pac is driven to a low boundary and low fixed pac breaks covariance. Fixed interior values test whether the failure is low-boundary scale behavior. |
| `d58i_w48_pac_fixed050_m4cov` | fixed_pac_discriminator | YAML calibrates pac=1 with note 'calibration by GK=1', while D58 active pac is driven to a low boundary and low fixed pac breaks covariance. Fixed interior values test whether the failure is low-boundary scale behavior. |
| `d58i_w48_pac_fixed200_m4cov` | fixed_pac_discriminator | YAML calibrates pac=1 with note 'calibration by GK=1', while D58 active pac is driven to a low boundary and low fixed pac breaks covariance. Fixed interior values test whether the failure is low-boundary scale behavior. |
| `d58i_w49_pac_lb050_m4cov` | active_pac_support_floor_repair | Source YAML prior is gamma mean 2/std 4 but calibration is pac=1. D58 active pac snaps to the 0.1 lower bound and creates nonfinite Hessian. This variant preserves the source prior moments while testing whether the package-local Dynare support floor, not the equation block, causes the failure. |
| `d58i_w49_pac_lb075_m4cov` | active_pac_support_floor_repair | Source YAML prior is gamma mean 2/std 4 but calibration is pac=1. D58 active pac snaps to the 0.1 lower bound and creates nonfinite Hessian. This variant preserves the source prior moments while testing whether the package-local Dynare support floor, not the equation block, causes the failure. |

## Non-Claims

These variants are diagnostics only. A pass would not prove posterior validity,
full 54-parameter recovery, final BGS truth, pydsge-Dynare equivalence, shock
extraction readiness, or counterfactual readiness.
