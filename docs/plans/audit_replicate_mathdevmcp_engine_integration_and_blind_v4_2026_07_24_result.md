# Audit-Replicate Grouped MathDevMCP Integration And Blind V6 Result

Date: 2026-07-25
Lane: `audit_replicate_controller` only
Milestone: `arc_milestone_20_generic_scientific_audit_engine`
Plan: `docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24.md`
Decision: `valid_fresh_phase10d_development_result_gate_failed_continue_p10e`

## Controlling Result

The fresh grouped v6 rerun is the controlling result. It completed under the
repaired LF-delimited physical-source coordinate contract and independently
reproduced the frozen adjudication, supported-only candidate projection, and
development score.

The earlier grouped v5 interpretation is invalid. Its packets were created
with Python `splitlines()` coordinates, which treated form-feed page separators
as source lines and produced an out-of-bounds source anchor. The v5 narrative
below is preserved as historical diagnostic evidence only. The correction is
documented in
`docs/plans/audit_replicate_mathdev_grouped_anchor_restart_audit_2026_07_25_result.md`.

## Invalid V5 Historical Narrative

Every subsection from here through `Invalid V5 Restart State` records the
superseded v5 interpretation. None of those v5 counts, hashes, verdicts, or
handoff statements are accepted scientific evidence. They are retained only
to show what the physical-anchor audit invalidated.

The optional MathDevMCP static sidecar is now integrated through the generic
obligation, specialist-review, and no-vote adjudication path. Repeated static
nominations are grouped by original kind and source file, all member identities
are conserved, and a grouped finding can project only members supported by
every owning specialist role.

The following original statement is superseded and must not be used as
evidence: the fresh grouped v5 development run was described as valid and
reproducible, and as improving
the frozen adjudicated v3 score from `0 exact / 1 partial / 16 missed` to
`1 exact / 2 partial / 14 missed`. Critical families not exact fell from nine
to eight. The unchanged gate of at least 15 exact families with every critical
family exact therefore failed. Validation and held-out work remain blocked.

The invalid v5 narrative characterized this as a narrow scientific-audit
improvement. That characterization was withdrawn after the source-anchor veto.

## Invalid V5 Preflight And Engineering Evidence

The plan survived its skeptical audit after rejecting raw MathDev output as
finding authority, direct scorer projection, ungrouped repetition, majority
vote, and reuse of v3 specialist results. The comparator remained the
adjudicated v3 score; nomination counts and the raw-sidecar mapping ceiling
remained explanatory only.

| Check | Result |
| --- | --- |
| Focused Audit-Replicate suite | `56 passed in 1.99s` |
| Later focused subset | `39 passed in 1.71s` |
| Python compilation | passed |
| Audit-Replicate mission validator | accepted, zero errors |
| `git diff --check` | passed |
| Production leakage scan | zero Corenflos, FilterFlow, Table 4, BayesFilter, Sinkhorn, VRNN, Piano, or Section 5.1 hits in the inspected production surface |
| No-sidecar compatibility | five-stage artifacts remain compatible when the option is absent |
| Sidecar identity | exact MathDevMCP checkout, commit, module origins, and module hashes validated |

## Invalid V5 Run Manifest

| Field | Value |
| --- | --- |
| Git commit at preparation | `0ac6dc4b718a54aa8c6ba096e02bdbc15d3d006f` |
| Command | `dynaremcp audit-replicate scientific-engine-prepare --corpus /tmp/corenflos21_fresh_blind_raw_corpus_v5_mathdev_grouped --out /tmp/corenflos21_generic_scientific_engine_v5_mathdev_grouped --mathdev-root /home/chakwong/python/MathDevMCP` |
| Environment | Python 3.11.15; CPU-only; no GPU execution |
| Data version | fresh 134-file corpus, byte-identical to the clean v4 corpus |
| Random seeds | N/A; deterministic static extraction and source review |
| Wall time | preparation wall time was not retained in the engine manifest; focused test wall times are recorded above |
| Plan file | `docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24.md` |
| Run directory | `/tmp/corenflos21_generic_scientific_engine_v5_mathdev_grouped` |
| Worker directory | `/tmp/corenflos21_specialist_workers_v5_mathdev_grouped` |
| Result file | this file |
| Author code executed/imported | no |
| Network, install, GPU, source mutation | none |

The corpus contained only retained paper/supplement text and the archived
author package. It excluded the development reference, scores, BayesFilter,
prior reviews, and result material.

## Invalid V5 Engine Evidence

```text
obligations:          410
selected:             103
deferred:             307
raw sidecar members:   24
grouped obligations:   13
selected groups:       13
unowned selected:       0
single-owner vetoes:    0
```

| Artifact | SHA-256 |
| --- | --- |
| manifest | `b7a1d68def8a7cccf40c042b96219d80219544d08c1dbc1db7de6561376cd5a9` |
| state | `4ec2c6086c0e3c15239bfba24cfcb4f2f9158b5d51f42efb1bb00e780ecb279b` |
| source graph | `4306a479d3cb88ad56be2f473954cb51970c9c6a0766ffd692efd543fa2edc50` |
| paper graph | `7bbc9ceac706ea3f2b47e79e478e009463d18fc2b37c3866daa93ccb49d24b8c` |
| code graph | `2ed98a20e131a365054a2b2496156eb15f9fcac35ff950fe574e19ccb2dee09e` |
| sidecar | `2def91773811d16d7a082126bd9e96b90b4408c099537db621fbe856f062250c` |
| obligations | `c5f5d55ce1a62d1efc92d5ee9809c531c9e131e12ecc2955bfe41204421f1bf1` |
| specialist packets | `c74c72bb0588d359cdeeb2d554b45ba6dab4db9342a8217830add4d61e79a650` |

## Invalid V5 Specialist Review

All four packet-only roles returned complete results. The original
reproducibility reviewer completed its source analysis but the editor crash
occurred before its final write. Because that managed session was no longer
resumable, exactly that missing role was replaced with one fresh packet-only
reviewer. The other three frozen results were not rerun.

| Role | Reviews | Adapter receipt SHA-256 | Status |
| --- | ---: | --- | --- |
| mathematics and claims | 48 | `e0adb2f6b1fa1e4cbd62dccc89df144909f50617714a1b14d396f9607fd32df7` | accepted |
| state and control flow | 36 | `b92ac7c1a4beb1a0c7eb919c354e68e27b55f40ddb3ec6ccd07786f65d091ab8` | accepted |
| experiments and statistics | 67 | `7aa20ac75cfc5dc80bcb819684fcbd43ad9f4a75fa917a2ec0557b8975808eb9` | accepted |
| reproducibility and package | 55 | `c701301da331c586056fc80aba12a2f697f3da95da6400436e47090a729902b4` | accepted after identity-envelope completion |

The replacement reproducibility result initially omitted `session_id` and
`worker_id`. Only canonical identity fields were added from the actual managed
session. The adapter's scientific payload hash remained
`27aaddc97dde44244df89cd40c32ba7b090dd08f1c5457846882ac564b120cfb`
before and after adaptation, and `scientific_content_changed` is false.

## Invalid V5 Adjudication

```text
candidate_finding_supported:       10
candidate_rejected:                 7
unresolved_evidence_required:      46
unresolved_mixed_evidence:         37
unresolved_specialist_conflict:     3
deferred_unreviewed_not_cleared:  307
```

No conflict was resolved by vote. Projection retained only the ten supported
rows and excluded 93 rejected, unresolved, mixed, or conflicted rows. Of the
13 grouped sidecar obligations, four produced a supported group; one two-member
termination group projected only the single commonly supported member. The
remaining groups stayed unresolved or conflicted rather than being cleared.

| Artifact | SHA-256 |
| --- | --- |
| adjudication | `19e8e5ad5d062061a7a60df90006c82c5129dcc850d79cb622f97d95eeb12aba` |
| supported candidate projection | `d0129338f33451a1ec93981f983c95b0ff6029b6d6f6a4d7764b1cf453b35d00` |
| development score, byte-identical repeat | `7e5bb715d3b9b33fb98a14c46436e7e81ce09143b1cbcb9b779fb009ac290c52` |

## Invalid V5 Development Comparison

| Measure | Adjudicated v3 | Grouped v5 | Change |
| --- | ---: | ---: | ---: |
| exact | 0 | 1 | +1 |
| partial | 1 | 2 | +1 |
| missed | 16 | 14 | -2 |
| critical not exact | 9 | 8 | -1 |
| mapped candidates | 1 / 8 | 4 / 10 | +3 mapped; denominators differ |
| unmatched candidates | 7 / 8 | 6 / 10 | descriptive only |

The v5 per-family statuses are:

- `R06` batched termination: partial, with only the source-supported group
  member projected.
- `R10` additional-state transport: partial.
- `R11` custom-gradient clipping: exact.
- all other families: missed.

The retained immutable v3 record preserves aggregate counts and hashes but not
the per-family row identity, and the `/tmp` v3 score is no longer present.
Therefore the aggregate improvement is established, but a family-by-family
transition or no-regression claim is `not checked`. The v5 `R06`, `R10`, and
`R11` rows are attributable to grouped sidecar obligations; the raw sidecar's
apparent `2 exact / 2 partial` ceiling was not used as evidence.

## Invalid V5 Scientific Verdict

| Claimed target | Quantity actually established | Verdict |
| --- | --- | --- |
| ordinary custom-gradient derivative | source callbacks clip returned/upstream derivative quantities outside the interval | wrong relative to an unmodified derivative claim; runtime activation and magnitude not checked |
| per-member batched continuation | a grouped source member permits mixed-batch early termination | partial source support; runtime occurrence and output consequence not checked |
| transport of selected additional state | source expression transports particle coordinates instead | partial source support; path activation and numerical effect not checked |

The packet reviews also exposed source-supported package/experiment mismatches,
including different Figure 1 and Table 4 objects and an undefined RNG name in
the documented example. These are useful supported candidates but remain
unmatched by the frozen family scorer; they cannot be counted as reference
recall or runtime failures.

## Invalid V5 Decision Table

| Decision field | Status |
| --- | --- |
| Primary criterion | engineering execution valid; development threshold failed |
| Veto diagnostics | no corpus, packet, identity, adjudication, or deterministic-score veto; promotion veto fired |
| Main uncertainty | whether generic relation synthesis can express required consequences and discover the 14 missed families without paper-specific rules |
| Next justified action | add paper-neutral consequence-bearing relation synthesis and missing-relation/absence reasoning, then run a new versioned Corenflos development regression |
| Not concluded | runtime correctness, complete defect recall, validation, held-out generalization, arbitrary-paper readiness, product/default/claim promotion |

## Invalid V5 Inference Status

| Class | Status |
| --- | --- |
| Hard veto screen | valid run; development promotion veto fired |
| Statistically supported ranking | N/A; deterministic single development corpus, not a stochastic comparison |
| Descriptive-only differences | nomination, supported-row, mapped-candidate, and unmatched-candidate counts |
| Default readiness | sidecar remains optional experimental infrastructure |
| Next evidence needed | a new paper-neutral version must pass at least 15/17 exact with every critical family exact before frozen validation is opened |

## Invalid V5 Post-Run Red Team

The strongest alternative explanation is that the improvement reflects the
development reference's alias surface rather than broadly useful audit
reasoning. The exact `R11` row is source-supported by both owning roles, but one
paper and one deterministic alias scorer cannot establish generality. The
result would be overturned as a capability claim by failure on a separately
frozen validation paper, by evidence of Corenflos-specific production logic,
or by loss of the target/computed/consequence distinction in a fresh run.

The weakest evidence is consequence synthesis: `R06` and `R10` identify the
mechanism but omit one required consequence concept, while six supported rows
remain unmatched. The next repair must improve generic relation and absence
reasoning, not add reference aliases or paper-specific detectors.

## Invalid V5 Restart State

The invalid v5 narrative advanced the frontier to
`milestone20_p10e_generic_consequence_relation_synthesis`. The source-anchor
audit withdrew that handoff pending the fresh v6 rerun documented below.

## Superseding Source-Anchor Correction (2026-07-25)

The v5 result is invalid under the repaired physical LF-delimited source
coordinate contract. Python `str.splitlines()` counted 11 form-feed page
separators as logical line boundaries in the retained supplement. The source
and paper graphs therefore exposed 747 logical lines, while the physical file
has 737 lines. The mathematics/claims and state/control packets cited
`04_text_extracts/corenflos21a_supplement_layout.txt:743` for obligation
`eo-obligation-8c31b2016616023f47cc`; that anchor is out of bounds.

The earlier artifacts and counts remain historical debugging diagnostics, but
the claims that the grouped v5 run was valid, that Phase 10d completed, that
the score `1 exact / 2 partial / 14 missed` established improvement, and that
Phase 10e was unlocked are withdrawn. The corrected decision is
`execution_invalid_repair_before_scientific_interpretation`. A fresh versioned
Phase 10d rerun must require byte-identical independent preparations and
mechanically validate every packet source span before any reviewer launch.

Preflight for that rerun passed on 2026-07-25: both mission validators accepted,
the focused source/graph/sidecar/obligation/specialist/adjudication/engine/
scoring/architecture surface passed `69/69`, compilation passed, and
`git diff --check` passed. Those checks establish engineering readiness only;
they do not restore the old scientific result.

## Fresh Grouped V6 Phase 10d Rerun (2026-07-25)

The fresh grouped v6 rerun is valid under the physical LF-delimited source
coordinate contract. Two independent preparation paths produced byte-identical
source graph, paper graph, code graph, MathDev sidecar, obligation ledger, and
specialist packet artifacts. All four packet-only reviews were fresh and every
reviewer and grouped-member source anchor was physically in bounds before
adjudication. The failed transport attempt and the incomplete state/control
envelope were not rebound; the mathematics retry and state/control envelope
repair were accepted only through the lossless adapter.

The evidence contract remains unchanged: the v3 adjudicated aggregate is the
baseline, the frozen reference and scorer are unchanged, and source-supported
adjudicated rows are the only scored candidates. The v6 preparation contained
410 obligations, 103 selected obligations, 307 deferred obligations, and 13
grouped sidecar obligations. Adjudication produced 7 supported, 1 rejected,
50 evidence-required, 44 mixed, and 1 conflicting rows; no conflict was
resolved by vote. Candidate projection retained only the 7 supported rows.

### V6 Run Manifest

| Field | Value |
| --- | --- |
| Git commit at preparation | `0ac6dc4b718a54aa8c6ba096e02bdbc15d3d006f` |
| Command | `PYTHONPATH=src CUDA_VISIBLE_DEVICES=-1 python3 -m dynaremcp.cli audit-replicate scientific-engine-prepare --corpus /tmp/corenflos21_fresh_blind_raw_corpus_v6_mathdev_grouped --out /tmp/corenflos21_generic_scientific_engine_v6_mathdev_grouped --mathdev-root /home/chakwong/python/MathDevMCP` |
| Environment | Python 3.11.15; CPU-only with GPU devices intentionally hidden |
| Data version | clean 134-file v6 corpus: two retained text extracts plus archived author package |
| Random seeds | N/A; deterministic static extraction and source review |
| Wall time | not retained; no runtime or performance conclusion is made |
| Plan | `docs/plans/audit_replicate_mathdevmcp_engine_integration_and_blind_v4_2026_07_24.md` |
| Run directory | `/tmp/corenflos21_generic_scientific_engine_v6_mathdev_grouped` |
| Independent preparation | `/tmp/corenflos21_generic_scientific_engine_v6_repeat_mathdev_grouped` |
| Worker directory | `/tmp/corenflos21_specialist_workers_v6_mathdev_grouped` |
| Result | this file |
| Author code executed/imported | no |
| Network, install, GPU, or source mutation | none |

| Artifact | SHA-256 |
| --- | --- |
| manifest | `9664744878f969ff4acdbbdf527543d66342774f69dc53009e3efbc448ebbf48` |
| state | `4ec2c6086c0e3c15239bfba24cfcb4f2f9158b5d51f42efb1bb00e780ecb279b` |
| source graph | `b06e69219ce2970e1ab2205c0ea343412cfacd5a997066193c78cd5db3efb6f9` |
| paper graph | `30a1962d2fa8ce8d04e7c7eba11b4ab98498bc653f167d443f20b1682379c40c` |
| code graph | `4912faf382a5a3013845380ee8800e88f87041eee60bd0ae17a70d260f72a6cd` |
| sidecar | `9567119df585a15b9e85c43a83ca636fe1559073c36fc70ca164b3e76be2ff9b` |
| obligations | `e0ded551c0c4e9e215605b8fe059be79b81d8ba2cfa2c531119ac0dedc7e44ce` |
| specialist packets | `b4f45954ba6d227425e9a460ff05f65c1fa2b73e887d80d0bbcb8b44127c2b1c` |
| adjudication | `7b9b6a3a357acb1d0e10fe316da2c9aea66b4dfaf88e753442a995f36dab2199` |
| candidate | `0db1d71cc897a68a589edea92dcbbd115fc34f18db05b81d0a788e41abc8d32f` |
| score and byte-identical repeat | `d9d90fa122c947d7ae5d9001c089e3653ba95bf0683fc67a987841df8c2b32e1` |

| Role | Reviews | Grouped members | Receipt SHA-256 |
| --- | ---: | ---: | --- |
| mathematics and claims | 48 | 8 | `7613389580c2d7cbf2774a51888f2a12f47e548f47fea3415401b0095033c4ac` |
| state and control flow | 36 | 11 | `3aafd7cb8cb9db7a4d44e7049438d1c20080213e863388c208b01c988bd75636` |
| experiments and statistics | 67 | 13 | `15680e8a41c21992c6ed400bd6ba73fd36023df73462d48be777ba26dedbfa1e` |
| reproducibility and package | 55 | 16 | `70140dee72e37711b5dd02a58d1ee633f326ab34248d94fbceea02838cd955b3` |

The unchanged scorer reports `1 exact / 2 partial / 14 missed`, with 8
critical families not exact. The exact family is `R11` custom-gradient
upstream clipping; `R06` batched termination and `R10` additional-state
transport remain partial. The score and its repeat are byte-identical, but the
unchanged promotion gate of at least 15/17 exact families with every critical
family exact fails. This is valid narrow development evidence, not a validation
result or generic capability claim.

Decision: `valid_fresh_phase10d_development_result_gate_failed_continue_p10e`.
The next repair is paper-neutral consequence-bearing relation synthesis and
missing-operation/absence reasoning. Validation and held-out execution remain
blocked.

## Independent Completion Audit

The completed v6 artifacts were re-audited after execution rather than accepted
from the result narrative alone.

| Check | Fresh audit result |
| --- | --- |
| Audit-Replicate mission-control validator | accepted, zero errors or warnings |
| Focused source/graph/sidecar/obligation/review/adjudication/engine/scorer suite | `75 passed in 2.18s` |
| Engine validation against the retained clean corpus | accepted, all five canonical stages complete |
| MathDev sidecar validation | accepted, 24 source-bound nominations |
| Obligation validation | accepted, 410 obligations |
| Packet validation | accepted, four complete role packets |
| Physical source-anchor audit | 2,138 packet/receipt anchor occurrences checked; zero out of bounds |
| Independent adjudication replay | byte-identical SHA-256 `7b9b6a3a357acb1d0e10fe316da2c9aea66b4dfaf88e753442a995f36dab2199` |
| Independent candidate projection | byte-identical SHA-256 `0db1d71cc897a68a589edea92dcbbd115fc34f18db05b81d0a788e41abc8d32f` |
| Independent score replay | byte-identical SHA-256 `d9d90fa122c947d7ae5d9001c089e3653ba95bf0683fc67a987841df8c2b32e1` |
| Python compilation and `git diff --check` | passed |

The clean blind corpus contains 134 files: two retained paper/supplement text
extracts and the archived author package. The audit found no BayesFilter answer
material, prior specialist result, score, or development reference in that
corpus. No author module or script was imported or executed.

## V3 To V6 Comparison

| Measure | Adjudicated v3 | Valid grouped v6 | Change |
| --- | ---: | ---: | ---: |
| exact | 0 | 1 | +1 |
| partial | 1 | 2 | +1 |
| missed | 16 | 14 | -2 |
| critical not exact | 9 | 8 | -1 |
| mapped candidates | 1 / 8 | 4 / 7 | +3 mapped; denominators differ |
| unmatched candidates | 7 / 8 | 3 / 7 | descriptive only |

The aggregate development result improved, but the development gate still
fails by a large margin: 14 of 17 reference families remain missed and eight
critical families are not exact. The retained v3 result does not preserve its
per-family row identities, so a complete family-by-family no-regression claim
is not checked.

## Attribution And Noise Audit

Five of the seven supported v6 candidates originated from grouped MathDev
sidecar nominations. All four candidates mapped by the frozen scorer are from
that set: `R06`, `R10`, and the two candidates jointly covering `R11`. The two
ordinary-engine supported candidates concern test/failure-path coverage and
remain unmatched. This gives direct evidence that the sidecar exposed the
relations responsible for the valid v6 mapped result.

It does not isolate a MathDev-only causal effect. V6 also used fresh reviewers
and a cleaner author-only corpus than the older feasibility run. Specialist
judgment was necessary to reject, narrow, or leave unresolved the raw static
nominations. Of 13 selected sidecar groups, only five survived as supported
candidates; the rest did not become findings. Nomination count is therefore
not a scientific success metric, and the sidecar remains optional diagnostic
infrastructure.

## Remaining Gaps

- `R06` and `R10` identify the source mechanism but still omit the required
  consequence relation, so both remain partial.
- Fourteen reference families remain missed, including covariance/driver
  mismatch, clean-environment dependency closure, manifest and output absence,
  experiment-protocol reconstruction, first-observation indexing, theorem
  scope, finite-epsilon claim limits, and bootstrap-variant scope.
- The engine reviewed 103 obligations but deferred 307 as unreviewed, not
  cleared. Adjudication left 50 evidence-required, 44 mixed, and one specialist
  conflict unresolved.
- Static inspection does not establish runtime activation, numerical effect
  size, empirical reproduction, or end-to-end package executability.
- Corenflos remains an exposed development regression. Validation and held-out
  papers cannot be opened until the unchanged development gate passes.
- The next generic repair must synthesize consequence-bearing relations and
  reason about missing operations/artifacts. Adding paper names, reference
  aliases, or Corenflos-specific detectors would invalidate the experiment.

## Final Decision Table

| Decision field | Status |
| --- | --- |
| Primary criterion | valid deterministic v6 execution; development promotion gate failed |
| Hard vetoes | no execution-validity veto; development promotion veto fired |
| Main uncertainty | whether paper-neutral relation and absence reasoning can recover the remaining scientific families without reference leakage |
| Next justified action | implement Phase 10e consequence-bearing relation synthesis and missing-operation/absence reasoning, then run a new fresh development regression |
| Not concluded | runtime correctness, complete recall, validation/held-out generalization, arbitrary-paper capability, product readiness, or default promotion |

## Final Inference Status

| Class | Status |
| --- | --- |
| Hard veto screen | execution valid; development promotion veto fired |
| Statistically supported ranking | N/A; deterministic development regression, not a stochastic method comparison |
| Descriptive-only differences | obligation, supported, mapped, and unmatched candidate counts |
| Default readiness | MathDev sidecar remains optional experimental infrastructure |
| Next evidence needed | at least 15/17 exact and every critical family exact on a new paper-neutral development version before frozen validation opens |

## Final Post-Run Red Team

The strongest alternative explanation is reviewer/corpus variation rather than
the MathDev candidate source alone. Sidecar provenance shows that all four
mapped candidates came from MathDev nominations, but the run does not isolate
that mechanism experimentally. The result would be overturned as generic
capability evidence by reference leakage, a Corenflos-specific production
rule, failure on frozen validation, or loss of source support under independent
review. The weakest current evidence is consequence synthesis and absence
reasoning: those gaps explain both the two partial families and most misses.
