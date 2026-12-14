# D125 Progress Ledger

This ledger records the supervised D125 long-replicate runtime checkpoints. It is
posterior-diagnostic infrastructure only and does not certify final BGS truth.

| time_hkt | checkpoint | evidence | decision |
| --- | --- | --- | --- |
| 2026-06-27 20:35 | continuation audit | D125 plan addendum added after handoff ambiguity; HDF partial at `668/8192`, finite, acceptance near `0.280`; Codex session handle still alive | do not duplicate same seed/label; monitor HDF `iteration` and host process evidence |
| 2026-06-27 20:38 | productive-run confirmation | trusted host `ps` showed timeout parent, main Python process, and four CPU-bound workers for seed `12511` | keep active long run alive |
| 2026-06-27 20:39 | HDF checkpoint | `1069/8192`, finite log probabilities, acceptance `0.256` | continue |
| 2026-06-27 20:40 | HDF checkpoint | `1363/8192`, finite log probabilities, acceptance `0.244` | continue |
| 2026-06-27 20:44 | HDF checkpoint | `1630/8192`, finite log probabilities, acceptance `0.235` | continue |
| 2026-06-27 20:46 | HDF checkpoint | `1927/8192`, finite log probabilities, acceptance `0.226` | continue; completion within timeout uncertain |
| 2026-06-27 20:49 | HDF checkpoint | `2176/8192`, finite log probabilities, acceptance `0.220` | continue; movement remains above veto threshold |
| 2026-06-27 20:51 | HDF checkpoint | `2373/8192`, finite log probabilities, acceptance `0.216` | continue; long replicate slower than short-smoke projection |
| 2026-06-27 20:53 | HDF checkpoint | `2551/8192`, finite log probabilities, acceptance `0.213` | continue; coherent but slow first long replicate |
| 2026-06-27 20:56 | HDF checkpoint | `2728/8192`, finite log probabilities, acceptance `0.210` | continue; no posterior claim before completion/tau check |
| 2026-06-27 20:57 | HDF checkpoint | `2855/8192`, finite log probabilities, acceptance `0.208` | continue; if timeout arrives, close as runtime-contract blocker with preserved partial |
| 2026-06-27 21:00 | HDF checkpoint | `3046/8192`, finite log probabilities, acceptance `0.206` | continue; no deadlock, but full replicate runtime remains uncertain |
| 2026-06-27 21:02 | HDF checkpoint | `3476/8192`, finite log probabilities, acceptance `0.202` | continue; coherent restricted-lane sampler near half-run region |
| 2026-06-27 21:04 | HDF checkpoint | `3661/8192`, finite log probabilities, acceptance `0.200` | continue |
| 2026-06-27 21:08 | HDF checkpoint | `3828/8192`, finite log probabilities, acceptance `0.200`; host workers CPU-bound | continue; just under half-run |
| 2026-06-27 21:10 | half-run milestone | `4192/8192`, finite log probabilities, acceptance `0.198` | continue; coherent first long replicate beyond half length, not report-gate complete |
| 2026-06-27 21:12 | HDF checkpoint | `4368/8192`, finite log probabilities, acceptance `0.197` | continue |
| 2026-06-27 21:15 | HDF checkpoint | `4764/8192`, finite log probabilities, acceptance `0.196` | continue; beyond half-run with stable finite/movement evidence |
| 2026-06-27 21:17 | HDF checkpoint | `4940/8192`, finite log probabilities, acceptance `0.196` | continue |
| 2026-06-27 21:19 | HDF checkpoint | `5119/8192`, finite log probabilities, acceptance `0.195` | continue; about 62 percent complete |
| 2026-06-27 21:21 | HDF checkpoint | `5325/8192`, finite log probabilities, acceptance `0.195` | continue |
| 2026-06-27 21:25 | HDF checkpoint | `5666/8192`, finite log probabilities, acceptance `0.194` | continue; about 69 percent complete |
| 2026-06-27 21:29 | HDF checkpoint | `5858/8192`, finite log probabilities, acceptance `0.193` | continue |
| 2026-06-27 21:31 | HDF checkpoint | `6210/8192`, finite log probabilities, acceptance `0.192` | continue; about 76 percent complete |
| 2026-06-27 21:33 | HDF checkpoint | `6418/8192`, finite log probabilities, acceptance `0.192` | continue |
| 2026-06-27 21:35 | HDF checkpoint | `6637/8192`, finite log probabilities, acceptance `0.192` | continue; about 81 percent complete |
| 2026-06-27 21:39 | HDF checkpoint | `6995/8192`, finite log probabilities, acceptance `0.192` | continue; about 85 percent complete |
| 2026-06-27 21:41 | HDF checkpoint | `7190/8192`, finite log probabilities, acceptance `0.192` | continue; about 88 percent complete |
| 2026-06-27 21:45 | HDF checkpoint | `7543/8192`, finite log probabilities, acceptance `0.191` | continue; final stretch of first long replicate |
| 2026-06-27 21:49 | HDF checkpoint | `7904/8192`, finite log probabilities, acceptance `0.191` | continue; 288 steps remain before result inspection |
| 2026-06-27 21:53 | first replicate complete | `8192/8192`, finite log probabilities, acceptance `0.191`, min `nsteps/(50*tau)=0.812`, rough tau max `201.651`; result verdict `D125_FIRST_LONG_REPLICATE_REPORTABLE_PASS_SECOND_REPLICATE_REQUIRED` | launch second independent long replicate with fresh seed under same contract |
| 2026-06-27 21:56 | second replicate launched | seed `12512`, label `d125_long2_64w8192_4p`; first HDF checkpoint `96/8192`, finite log probabilities, acceptance `0.363` | continue second independent replicate |
| 2026-06-27 21:58 | second replicate HDF checkpoint | `364/8192`, finite log probabilities, acceptance `0.325`, log-prob max `-1121.861` | continue |
| 2026-06-27 22:03 | second replicate HDF checkpoint | `763/8192`, finite log probabilities, acceptance `0.281` | continue |
| 2026-06-27 22:09 | second replicate HDF checkpoint | `1493/8192`, finite log probabilities, acceptance `0.244` | continue; about 18 percent complete |
| 2026-06-27 22:16 | second replicate HDF checkpoint and artifact preservation | `1850/8192`, finite log probabilities, acceptance `0.233`; first-replicate shared JSON/TSV copied to seed-specific `d125_first_long_*_seed12511.*` artifacts before second-run overwrite | continue |
| 2026-06-27 22:20 | second replicate HDF checkpoint | `2347/8192`, finite log probabilities, acceptance `0.221` | continue; about 29 percent complete |
| 2026-06-27 22:25 | second replicate HDF checkpoint | `2904/8192`, finite log probabilities, acceptance `0.213` | continue; about 35 percent complete |
| 2026-06-27 22:32 | second replicate HDF checkpoint | `3972/8192`, finite log probabilities, acceptance `0.202` | continue; just under half-run |
| 2026-06-27 22:34 | second replicate half-run milestone | `4154/8192`, finite log probabilities, acceptance `0.201` | continue; second independent replicate beyond half-run |
| 2026-06-27 22:40 | second replicate HDF checkpoint | `4751/8192`, finite log probabilities, acceptance `0.198` | continue; past halfway and stable |
| 2026-06-27 22:45 | second replicate HDF checkpoint | `5308/8192`, finite log probabilities, acceptance `0.196` | continue; about 65 percent complete |
| 2026-06-27 23:02 | second replicate HDF checkpoint | `6091/8192` then `6229/8192`, finite log probabilities, acceptance `0.193`; no final result JSON yet | continue; do not classify before full `8192` and runner-written tau diagnostics |
| 2026-06-27 23:04 | trusted host process check | timeout parent, main Python process, and four CPU-bound worker processes for seed `12512` still alive; HDF counter temporarily unchanged at `6229/8192` | continue; treat unchanged HDF counter as flush/checkpoint gap unless host process evidence or timeout says otherwise |
| 2026-06-27 23:11 | second replicate HDF checkpoint | `6867/8192`, finite log probabilities, acceptance `0.1915` | continue; temporary unchanged HDF counter was not a hang |
| 2026-06-27 23:17 | second replicate HDF checkpoint | `7336/8192`, finite log probabilities, acceptance `0.1909` | continue; about 90 percent complete |
| 2026-06-27 23:21 | second replicate final-stretch checkpoint | `8126/8192`, finite log probabilities, acceptance `0.1894`; trusted host check still showed four CPU-bound workers | continue to clean process exit and runner-written summaries |
| 2026-06-27 23:24 | second replicate complete and preserved | `8192/8192`, finite log probabilities, acceptance `0.1894`, min `nsteps/(50*tau)=0.5010`; shared JSON/TSV copied to seed-specific `d125_second_long_*_seed12512.*` artifacts | run two-replicate comparison |
| 2026-06-27 23:25 | D125 two-replicate comparison | finite/acceptance/tau-reportable/log-prob-neighborhood/parameter-spread checks passed; tau-strong failed; worst median-spread/pooled-sd `0.1277`; best log-prob spread `1.2456` | close D125 as restricted-lane reportable pass with nonclaims; next frontier D126 consolidation |
