# BGS D182 Synthetic Amplitude Feasibility Ladder Plan

Date: 2026-06-29

## Objective

Follow D181 by testing whether the selected B16 synthetic generator can
produce finite no-flag nonzero synthetic paths at amplitudes above the current
`scale=0.1` stability probes. This is a bounded feasibility ladder, not
posterior recovery.

## Entry Evidence

- D181: D173-D180 accepted only `scale=0.1` paths, generated as
  `scale * estimated shock_sigma`.
- D173: `scale=0.25` crashed for two 186-observation seeds.
- D179: fixed-R pydsge-Dynare parity passes on the accepted D178
  low-amplitude paths.

## Evidence Contract

Question: Is the full-DGP synthetic recovery blocker immediately blocked by
simulation stability, or is there a usable higher-amplitude range that can
support the next recovery protocol?

Primary diagnostic:

- run subprocess simulation probes at a bounded set of scales and seeds;
- record finite/no-flag/return-code status and max residual/observable size;
- classify the highest accepted amplitude and whether scale `1.0` is usable.

Scale ladder:

```text
scales = [1.0, 0.75, 0.5, 0.25, 0.2, 0.15, 0.125, 0.1]
seeds = [18201, 18202, 18203]
nobs = 186
```

Pass/decision criteria:

- `full_scale_generation_feasible`: scale `1.0` finite/no-flag for at least two
  seeds.
- `intermediate_amplitude_feasible`: some scale above `0.1` finite/no-flag for
  at least two seeds, but scale `1.0` does not pass.
- `only_low_amplitude_feasible`: only `0.1` passes.
- `generation_blocked_even_low_amplitude`: no tested scale passes.

Veto diagnostics:

- Do not use flagged or nonfinite paths as recovery evidence.
- Do not run posterior/MCMC.
- Do not edit source YAML/data/model files.
- Do not classify a higher-amplitude finite path as full recovery; it only
  nominates the next recovery protocol.

Nonclaims:

- no publication-grade synthetic recovery;
- no posterior validity;
- no committee readiness;
- no final BGS truth;
- no paper-error claim.

## Planned Artifacts

- `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d182_synthetic_amplitude_feasibility_ladder_2026_06_29/run/d182_simulate_probe.py`
- `.../run/d182_synthetic_amplitude_feasibility_ladder.py`
- `.../run/d182_amplitude_attempts.tsv`
- `.../run/d182_scale_acceptance_summary.tsv`
- `.../run/d182_synthetic_amplitude_feasibility_ladder_result.json`
- `.../d182_phase_result.md`
- `.../senior_pi_readout_d182.md`

## Skeptical Plan Audit

Wrong-baseline risk: a finite higher-amplitude path is not a recovery result.
Mitigation: D182 only classifies generation feasibility and next protocol.

Proxy-metric risk: max observable size does not prove economic reasonableness.
Mitigation: use it only as an explanatory diagnostic; finite/no-flag status is
the gate.

Runtime risk: higher scales may segfault in compiled pydsge code. Mitigation:
run each seed/scale in a subprocess and record crashes.

Artifact-answer risk: a ladder without a next-frontier classification would not
answer the blocker. Mitigation: write a scale summary and explicit next
frontier.

Audit verdict: pass to execute. D182 is bounded and directly follows D181.
