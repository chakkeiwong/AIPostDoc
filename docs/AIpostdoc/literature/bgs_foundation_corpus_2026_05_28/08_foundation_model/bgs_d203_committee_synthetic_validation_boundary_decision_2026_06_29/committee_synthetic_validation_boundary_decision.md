# Committee Synthetic Validation Boundary Decision

Decision: `low_amplitude_same_object_synthetic_bridge_passes_full_validation_open`

The current report may say that pydsge and Dynare evaluate the same synthetic likelihood objects to numerical tolerance on the tested zero-shock, bounded nonzero-shock, corrected, longer, and measurement-error-consistent low-amplitude paths.

The current report may say that D198 repaired the declared-truth shock scale for the low-amplitude samples, and that the scale-consistent truth beats the previous full-sigma truth and prior recovery points on the tested samples.

The current report must not say that the selected BGS candidate has passed publication-grade known-truth recovery. The accepted synthetic paths are low-amplitude stability paths, full-amplitude and 0.2-or-larger paths failed the current simulator ladder, and no reviewed accepted-amplitude protocol has been adopted.

Decision matrix:

| evidence | status | implication |
| --- | --- | --- |
| Amplitude feasibility ladder | 15 scale>=0.2 attempts rejected; 3 scale=0.15 attempts accepted | accepted synthetic evidence is low-amplitude, not full-amplitude B16 validation |
| Corrected synthetic Dynare replay | D193 parity_pass=True worst residual=4.36e-05 | same-object pydsge-Dynare likelihood bridge passes on corrected low-amplitude samples |
| Longer corrected samples | D195 mean per-observation gap=0.0865662; parity_pass=True | pre-D198 recovery pressure persisted before scale-contract repair and was cross-implementation |
| Measurement-error-consistent samples | D196 mean per-observation gap=0.0793536; parity_pass=True | fixed-R measurement consistency improves but does not by itself close recovery before scale repair |
| Scale-consistent declared truth | D198 scale-consistent truth gain=9.06329 per observation; D196 local beats=0; D197 endpoint beats=0 | previous recovery pressure is reclassified as declared-DGP scale mismatch for the tested low-amplitude samples |
| Cross-implementation residual bound | worst selected pydsge-Dynare likelihood residual across D193/D195/D196/D198=0.000109 | supports code bridge on tested synthetic paths, not posterior validity or full-amplitude recovery |

Allowed committee wording:

- The pydsge-Dynare synthetic likelihood bridge passes on the tested same-object synthetic paths.
- The D196-D197 recovery pressure is reclassified as a declared-DGP scale mismatch after D198.
- The low-amplitude scale-consistent known-truth diagnostic no longer fails on the previous recovery points.
- The synthetic-data blocker remains open pending a reviewed full-amplitude or accepted-amplitude validation protocol.

Forbidden committee wording:

- The selected BGS candidate has passed publication-grade synthetic recovery.
- The low-amplitude 0.15-scale paths certify the full-amplitude B16 DGP.
- pydsge-Dynare likelihood parity alone proves posterior validity.
- The committee-submission report is ready because D198 repaired the scale contract.
