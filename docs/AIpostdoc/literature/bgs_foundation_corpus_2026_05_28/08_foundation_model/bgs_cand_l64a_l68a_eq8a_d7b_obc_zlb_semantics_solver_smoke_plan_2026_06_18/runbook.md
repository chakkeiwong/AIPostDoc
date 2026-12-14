# D7b Runbook

Date: 2026-06-18

Plan:

```text
docs/plans/bgs_cand_l64a_l68a_eq8a_d7b_obc_zlb_semantics_solver_smoke_plan_2026_06_18.md
```

Question:

```text
Does the D7 adapter encode the BGS/YAML/pydsge lower-bound semantics in the right units?
```

Commands executed:

```text
sha256sum <D7 adapter> <YAML> <pydsge docs> <OBC proposition packet> <typed OBC fixture> <Dynare OccBin example>

awk 'BEGIN{trend=0.4123; mean_Pi=0.5475; tpr_beta=0.25; sig_c=1.5; elb=0.05; gamma=trend/100+1; PI=mean_Pi/100+1; beta=100/(tpr_beta+100); RN=PI/(beta*(gamma^(-sig_c))); conster=(RN-1)*100; xbar=-conster+elb; printf(...) }'

rg -n "relax='ZLB'|bind='ZLB'|occbin_constraints|bind rn < x_bar|relax rn >= x_bar|r = rn;|r = x_bar;" <D7 adapter>

rg -n --pcre2 "^[[:space:]]*(occbin_solver|stoch_simul|perfect_foresight_solver|estimation|osr|ramsey_policy|resid\\(|steady;|check;|model_diagnostics)" <D7 adapter> <D7b plan>
```

No Dynare solver, pydsge, simulation, estimation, likelihood, posterior, YAML edit, source `.mod`
edit, or candidate-family pruning was run in D7b.

