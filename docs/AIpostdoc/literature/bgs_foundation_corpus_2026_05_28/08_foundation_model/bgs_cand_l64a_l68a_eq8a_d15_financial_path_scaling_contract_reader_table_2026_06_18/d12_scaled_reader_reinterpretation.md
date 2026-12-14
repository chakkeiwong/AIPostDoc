# D12 Scaled Reader Reinterpretation

Date: 2026-06-18

Input table:

```text
run/d12_reader_scaled_path_table.tsv
```

## Reinterpretation

D12 originally blocked broad path plausibility because the largest endogenous
response was `mu` and the largest watched response was bank net worth `n`.
That block was appropriate: without a scaling contract, the D12 paths were too
easy to misread as economic policy IRFs.

D13 and D14 narrow the blocker. The large financial responses are consistent
with source-normalized financial shadow values under large diagnostic
monetary shocks. D14 shows exact proportionality in the nonbinding region and
smooth taper once the lower bound binds.

## Reader Table

| label | shock | sigma multiple | binding count | `max_abs(mu)` | `mu/abs(shock)` | `max_abs(n)` | `n/abs(shock)` | `max_abs(lev)` | reader verdict |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `m140` | -1.40 | 4.6667 | 0 | 105.884794814 | 75.6319962956 | 19.2345349394 | 13.7389535281 | 7.5985366484 | nonbinding diagnostic; large but proportional |
| `m145` | -1.45 | 4.8333 | 1 | 109.607929513 | 75.5916755260 | 19.9093315577 | 13.7305734881 | 7.8649676456 | first-binding threshold; proportional with tiny taper |
| `m150` | -1.50 | 5.0000 | 1 | 112.909208369 | 75.2728055795 | 20.4964520508 | 13.6643013672 | 8.0957156785 | binding near threshold; smooth taper |
| `m175` | -1.75 | 5.8333 | 3 | 128.301424885 | 73.3150999342 | 23.1807032541 | 13.2461161452 | 9.1456601854 | stronger binding; diagnostic not IRF |

## What Changes From D12

D12's broad label:

```text
D12_DYNAMIC_PATH_MAGNITUDE_OR_SIGN_BLOCKER
```

is now narrowed for this specific symptom to:

```text
D15_SCALING_CONTRACT_REQUIRED_BEFORE_PATH_INTERPRETATION
D15_D12_FINANCIAL_MAGNITUDE_BLOCKER_NARROWED_TO_DIAGNOSTIC_SCALING_ISSUE
```

This is not a claim that every dynamic path is economically plausible. It means
the D12 `mu` and impact-`n` magnitudes no longer justify immediate model repair
or L64/L68 branch pruning by themselves.

## What Remains Open

- The candidate family still needs branch-preserving comparison before branch
  truth can be discussed.
- The D12 paths still use large diagnostic shocks: `m145` is 4.8333 sigma and
  `m175` is 5.8333 sigma relative to `sig_r=0.3`.
- The current path ladder tests only `e_r` paths; it does not test QE shock
  channels, `lamb_k`, or capital-divertibility channels.
- Policy IRF validation, QE transmission validation, pydsge validation, and
  final BGS model claims remain forbidden.
