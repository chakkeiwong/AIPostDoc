# D58-M Source-Calibration Probe Witness

Date: 2026-06-21

## Purpose

D58-M asks whether the reduced D58-K bridge can replace diagnostic fixed values
with source calibrations while preserving finite/PD mode/covariance.

## Probes

| variant | assignment changes | source witness | rationale |
| --- | --- | --- | --- |
| `d58m_w48_phi_y_source0125_m4cov` | {'phi_y': 0.125} | ['259:     phi_y   : 0.125', '330:     phi_y   : [normal,0.125,0.05]'] | Replace D56H boundary/mode phi_y freeze with source calibration while keeping phi_y fixed. |
| `d58m_w48_lev_source2_m4cov` | {'LEV': 2.0} | ['235:     LEV : 2.00 # average leverage 1998Q1 - 2007Q4', '368:     LEV     : [normal,3.0,1.]'] | Replace D56H mode LEV freeze with source calibration while keeping LEV fixed. |
| `d58m_w48_lcbl_source2_m4cov` | {'lamb_cbl': 2.0} | ['230:     lamb_cbl  : 2', '370:     lamb_cbl: [gamma,3.0,3.0]'] | Replace D58 lower-bound lamb_cbl diagnostic fixed value with source calibration. |
| `d58m_w48_pac_source1_m4cov` | {'pac': 1.0} | ['244:     pac     : 1  # hhs portfolio adjustment costs (calibration by GK=1)', '367:     pac     : [gamma,2.0,4.0]'] | Replace D58 fixed pac=0.50 diagnostic value with source GK calibration pac=1. |

## Non-Claims

These probes keep the active parameter count at 48. A passing probe would only
improve the source-grounding of the reduced diagnostic bridge. It would not
restore the full 54-dimensional pydsge surface or certify posterior validity.
