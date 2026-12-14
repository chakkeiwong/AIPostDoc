# Accepted-Amplitude Synthetic Validation Protocol

Decision: `scale_0p15_accepted_amplitude_lane_nominated_not_validation_closure`

The current evidence nominates scale `0.15` as the only tested synthetic amplitude that is finite and no-flag under the package-local simulator route. Scale `0.2` and all larger tested scales fail before producing usable synthetic JSON in D182.

D198 changes the interpretation of the low-amplitude evidence. The earlier D196-D197 recovery pressure was not a failure of the scale-consistent low-amplitude truth. Once the declared truth uses the same `0.15` shock scale as the generated residuals, the scale-consistent truth dominates the previous full-sigma truth and the D196/D197 recovery points on all tested samples. Dynare selected-point replay agrees with pydsge to tight likelihood tolerance.

D206 therefore nominates an accepted-amplitude validation lane, but it does not close the synthetic committee blocker. The lane is only a protocol frontier. To close the blocker, the selected final candidate still needs a declared data-generating process, shock-scale semantics, measurement covariance, truth vector, recovery criterion, cross-software replay, and either posterior/equivalent validation or an accepted infeasibility certificate.

Decision matrix:

| item | status | implication |
| --- | --- | --- |
| highest accepted amplitude | 0.15 | candidate accepted-amplitude lane exists only if the highest accepted amplitude is explicit |
| scale 0.15 accepted seeds | 3/3 accepted finite no-flag | scale 0.15 is reproducible across the tested D182 seeds |
| scale >=0.2 rejected attempts | 15 rejected | full-amplitude and larger-than-0.15 validation remain unavailable under this simulator route |
| scale-consistent truth dominance | min gain=8.98546888664 per observation; mean gain=9.06328834202 per observation; D196 beats=0; D197 beats=0 | D198 supports the low-amplitude truth contract against the previous recovery points |
| pydsge-Dynare selected-point parity | 12 selected replays; worst residual=0.000108556691885 | same-object cross-software likelihood parity supports a code bridge, not posterior validation |
| D203 boundary | full validation open | D206 can nominate a protocol lane but cannot close the committee blocker |

Allowed committee wording:

- Scale `0.15` is the current highest accepted amplitude under the tested package-local simulator route.
- The D198 scale-consistent truth repair supports the low-amplitude code bridge.
- The accepted-amplitude lane is a justified next validation frontier.

Forbidden committee wording:

- Scale `0.15` certifies the full-amplitude B16 DGP.
- The selected BGS candidate has passed publication-grade synthetic recovery.
- Low-amplitude pydsge-Dynare parity proves posterior validity.
- The committee synthetic blocker is closed.
