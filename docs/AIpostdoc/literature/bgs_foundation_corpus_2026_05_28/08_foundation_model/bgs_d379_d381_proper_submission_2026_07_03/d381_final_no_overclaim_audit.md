# D381 Final No-Overclaim Audit

Date: 2026-07-03 HKT

Verdict:

```text
D381_NO_OVERCLAIM_AUDIT_PASS
```

This audit scans the report TeX and extracted PDF text for phrases that could
accidentally imply full-BGS replication, paper-error proof, publication-grade
posterior convergence, exact OBC validation, or structural QE/CBL effect-size
validation.

Phrase-verification status:

```text
restricted active-lambda forensic reconstruction: PASS
not final full-BGS replication: PASS
h185 full path fails approximation gate: PASS
publication-grade posterior convergence blocked: PASS
synthetic parity but no clean recovery: PASS
no structural QE/CBL effect-size validation: PASS
```

Risky-phrase contexts:

| source | line | term | classification | context |
| --- | ---: | --- | --- | --- |
| tex | 148 | exact OBC | allowed_nonclaim_or_blocker_context | exact OBC validation, structural QE/CBL effect-size validation, or final |
| tex | 148 | structural QE/CBL | allowed_nonclaim_or_blocker_context | exact OBC validation, structural QE/CBL effect-size validation, or final |
| tex | 153 | final full-BGS | allowed_nonclaim_or_blocker_context | final full-BGS committee submission. The phrase ``active-lambda |
| tex | 161 | final full-BGS | allowed_nonclaim_or_blocker_context | surface is a selected restricted surface, not a final full-BGS surface. |
| tex | 180 | structural effect-size | allowed_nonclaim_or_blocker_context | fourth. A fresh pipeline can exist and still fail structural effect-size |
| tex | 247 | paper is wrong | allowed_nonclaim_or_blocker_context | the paper is wrong. It tells us what the current reconstruction can and |
| tex | 340 | exact OBC | allowed_nonclaim_or_blocker_context | periodic-cycle path to exact OBC validation or to an accepted full-path |
| tex | 375 | final full-BGS | allowed_nonclaim_or_blocker_context | evidence; it may not claim final full-BGS replication. |
| tex | 12224 | exact OBC | allowed_nonclaim_or_blocker_context | not the same as validating the official cumulative policy masks as exact OBC |
| tex | 12227 | exact OBC | allowed_nonclaim_or_blocker_context | \section{Exact OBC Validation Of The Official Counterfactual Masks} |
| tex | 12257 | exact OBC | allowed_nonclaim_or_blocker_context | \(2\). But it also does not mean exact OBC acceptance. It means that no exact |
| tex | 12396 | structural effect-size | allowed_nonclaim_or_blocker_context | structural effect-size blocker, and the independent-regeneration blocker open. |
| tex | 12573 | exact OBC | allowed_nonclaim_or_blocker_context | improved by regenerating the stored paths from model and data. Exact OBC |
| tex | 13424 | structural effect-size | allowed_nonclaim_or_blocker_context | accepted-approximation lower-bound validation, structural effect-size |
| tex | 14395 | exact OBC | allowed_nonclaim_or_blocker_context | not the severe flag \(2\), but it is also not exact OBC acceptance. It means no |
| tex | 14430 | exact OBC | allowed_nonclaim_or_blocker_context | array entries, not alternative accepted regimes. They do not rescue exact OBC |
| tex | 14459 | structural QE/CBL | allowed_nonclaim_or_blocker_context | may not promote those quantities to exact structural QE/CBL effect-size |
| tex | 14489 | structural effect-size | allowed_nonclaim_or_blocker_context | validation, structural effect-size validation, and fresh counterfactual |
| tex | 14550 | exact OBC | allowed_nonclaim_or_blocker_context | evidence, while full-path exact OBC validation and full-path accepted |
| tex | 14574 | publication-grade posterior | allowed_nonclaim_or_blocker_context | \item Publication-grade posterior convergence and economic posterior moments |
| tex | 14585 | structural effect-size | allowed_nonclaim_or_blocker_context | its headline-style quantities are not structural effect-size evidence. The |
| tex | 14587 | structural effect-size | allowed_nonclaim_or_blocker_context | reproduction lane, but not an exact structural effect-size replication claim. |
| tex | 14590 | exact OBC | allowed_nonclaim_or_blocker_context | full-54 restoration, exact OBC validation of the official masks, accepted |
| tex | 14591 | publication-grade posterior | allowed_nonclaim_or_blocker_context | independent counterfactual generation, publication-grade posterior evidence, |
| tex | 14601 | final full-BGS | allowed_nonclaim_or_blocker_context | It does not meet the standard for a final full-BGS replication report. |
| tex | 14638 | publication-grade posterior | allowed_nonclaim_or_blocker_context | still does not certify publication-grade posterior convergence. This evidence |
| tex | 14640 | final full-BGS | allowed_nonclaim_or_blocker_context | validate any final full-BGS model. |
| tex | 14673 | fully replicated | allowed_nonclaim_or_blocker_context | wrong" or "the BGS paper has been fully replicated." The current honest claim |
| tex | 14729 | publication-grade posterior | allowed_nonclaim_or_blocker_context | counterfactual validation, publication-grade posterior convergence, or |
| tex | 14746 | publication-grade posterior | allowed_nonclaim_or_blocker_context | \item \textbf{Publication-grade posterior evidence.} This blocker has narrowed |
| tex | 14774 | exact OBC | allowed_nonclaim_or_blocker_context | \item \textbf{Full-path exact OBC comparator or accepted approximation |
| tex | 14828 | exact OBC | allowed_nonclaim_or_blocker_context | the official policy masks have not passed exact OBC validation, the headline |
| tex | 14840 | structural effect-size | allowed_nonclaim_or_blocker_context | that fresh pipeline is OBC-flagged. The third rung is structural effect-size |
| tex | 15034 | final full-BGS | allowed_nonclaim_or_blocker_context | identity if required, OBC validation, and final full-BGS surface remain open. |
| tex | 15041 | publication-grade posterior | allowed_nonclaim_or_blocker_context | publication-grade posterior convergence is still not certified. |
| tex | 15098 | final full-BGS | allowed_nonclaim_or_blocker_context | cross-surface drift. It is not enough for final full-BGS committee submission, |
| tex | 15119 | exact OBC | allowed_nonclaim_or_blocker_context | \item \textbf{Exact OBC or defended approximation.} The report needs either an |
| tex | 15135 | structural effect-size | allowed_nonclaim_or_blocker_context | create a structural effect-size claim. |
| tex | 16474 | final full-BGS | allowed_nonclaim_or_blocker_context | \hbox{final full-BGS model recovered and publication-grade replication |
| tex | 16509 | final full-BGS | allowed_nonclaim_or_blocker_context | restricted surfaces. No current branch is a promotable final full-BGS surface. |
| tex | 16516 | final full-BGS | allowed_nonclaim_or_blocker_context | surface provide restricted bridges; they do not prove that a final full-BGS |
| tex | 16521 | exact OBC | allowed_nonclaim_or_blocker_context | counterfactuals to exact OBC or accepted-approximation structural effect-size |
| tex | 16521 | structural effect-size | allowed_nonclaim_or_blocker_context | counterfactuals to exact OBC or accepted-approximation structural effect-size |
| tex | 16601 | final full-BGS | allowed_nonclaim_or_blocker_context | identified. The final full-BGS replication is blocked until the model-surface |
| tex | 16829 | exact OBC | allowed_nonclaim_or_blocker_context | \item The official lower-bound counterfactual needs either exact OBC |
| tex | 16936 | final full-BGS | allowed_nonclaim_or_blocker_context | honest boundaries and a final full-BGS replication claim. The former is now a |
| tex | 17019 | final full-BGS | allowed_nonclaim_or_blocker_context | same-surface code evidence. It is still not the final full-BGS model. A |
| tex | 17031 | paper is wrong | allowed_nonclaim_or_blocker_context | named. The report does not claim that the published paper is wrong, that the |
| tex | 17035 | fully replicated | allowed_nonclaim_or_blocker_context | appendix has been fully replicated. |
| tex | 17110 | final full-BGS | allowed_nonclaim_or_blocker_context | \item The report does not prove final full-BGS model recovery. Active-lambda |
| tex | 17139 | publication-grade posterior | allowed_nonclaim_or_blocker_context | \item The report does not certify publication-grade posterior convergence. |
| tex | 17188 | final full-BGS | allowed_nonclaim_or_blocker_context | bridge, not global identity of a final full-BGS implementation. |
| tex | 17190 | exact OBC | allowed_nonclaim_or_blocker_context | \item \textbf{Exact OBC or accepted approximation remains blocked.} D338 |
| tex | 17196 | structural QE/CBL | allowed_nonclaim_or_blocker_context | \item \textbf{Structural QE/CBL effect sizes remain blocked by the OBC gate.} |
| tex | 17229 | final full-BGS | allowed_nonclaim_or_blocker_context | replication-status report. It is not defensible as a final full-BGS |
| tex | 17238 | final full-BGS | allowed_nonclaim_or_blocker_context | the restricted report. It does not close final full-BGS model recovery. |
| tex | 17246 | final full-BGS | allowed_nonclaim_or_blocker_context | model files have been edited or repaired, and they are not a final full-BGS |
| tex | 17266 | publication-grade posterior | allowed_nonclaim_or_blocker_context | call this publication-grade posterior convergence. |
| tex | 17278 | final full-BGS | allowed_nonclaim_or_blocker_context | publication-grade known-truth recovery or final full-BGS validation. |
| tex | 17282 | fully replicated | allowed_nonclaim_or_blocker_context | positive claim is not that BGS has been fully replicated. The positive claim |
| tex | 17288 | final full-BGS | allowed_nonclaim_or_blocker_context | The path that would change this verdict is now precise. A final full-BGS |
| tex | 17293 | publication-grade posterior | allowed_nonclaim_or_blocker_context | accepted lower-bound standard, publication-grade posterior evidence, and |
| tex | 17316 | final full-BGS | allowed_nonclaim_or_blocker_context | reconstruction. It is not a final full-BGS replication, and it should not be |
| tex | 17335 | publication-grade posterior | allowed_nonclaim_or_blocker_context | reproduction, but it is not publication-grade posterior convergence evidence: |
| tex | 17350 | paper is wrong | allowed_nonclaim_or_blocker_context | published paper is wrong. It does not claim exact OBC validation. It does not |
| tex | 17350 | exact OBC | allowed_nonclaim_or_blocker_context | published paper is wrong. It does not claim exact OBC validation. It does not |
| tex | 17351 | structural QE/CBL | allowed_nonclaim_or_blocker_context | claim structural QE/CBL effect-size validation. It does not claim |
| tex | 17352 | publication-grade posterior | allowed_nonclaim_or_blocker_context | publication-grade posterior convergence. It does not claim clean synthetic |
| pdf_text | 145 | exact OBC | allowed_nonclaim_or_blocker_context | revision proof, publication-grade convergence, exact OBC validation, structural QE/CBL eect-size |
| pdf_text | 145 | structural QE/CBL | allowed_nonclaim_or_blocker_context | revision proof, publication-grade convergence, exact OBC validation, structural QE/CBL eect-size |
| pdf_text | 172 | publication-grade posterior | allowed_nonclaim_or_blocker_context | relevant to the paper-shadow liquidity channel, but D289 still leaves publication-grade posterior |
| pdf_text | 256 | paper is wrong | allowed_nonclaim_or_blocker_context | no exact spell candidate is found.     That evidence does not prove that the paper is wrong.           It |
| pdf_text | 359 | exact OBC | allowed_nonclaim_or_blocker_context | evidence, but it may not promote the 185-period periodic-cycle path to exact OBC validation or to |
| pdf_text | 578 | exact OBC | allowed_nonclaim_or_blocker_context | 8.8   Exact OBC Validation Of The O |
| pdf_text | 12269 | exact OBC | allowed_nonclaim_or_blocker_context | also reports that the exact OBC validation rung remains blocked for the o |
| pdf_text | 12507 | exact OBC | allowed_nonclaim_or_blocker_context | cial cumulative policy masks as exact OBC counterfactuals. That distinction is |
| pdf_text | 12512 | exact OBC | allowed_nonclaim_or_blocker_context | 8.8      Exact OBC Validation Of The O |
| pdf_text | 12550 | exact OBC | allowed_nonclaim_or_blocker_context | ag 2. But it also does not mean exact OBC acceptance. It means that no exact (l, k) |
| pdf_text | 12883 | paper is wrong | allowed_nonclaim_or_blocker_context | paper is wrong." It is "the paper's headline output path is reproducible, while the fully independent |
| pdf_text | 12895 | exact OBC | allowed_nonclaim_or_blocker_context | output reproduction is improved by regenerating the stored paths from model and data. Exact OBC |
| pdf_text | 14951 | exact OBC | allowed_nonclaim_or_blocker_context | 2, but it is also not exact OBC acceptance. It means no accepted (l, k) pair was found and the |
| pdf_text | 14987 | exact OBC | allowed_nonclaim_or_blocker_context | array entries, not alternative accepted regimes. They do not rescue exact OBC validation for the |
| pdf_text | 15023 | structural QE/CBL | allowed_nonclaim_or_blocker_context | ties. The report may not promote those quantities to exact structural QE/CBL eect-size validation. |
| pdf_text | 15125 | exact OBC | allowed_nonclaim_or_blocker_context | can be cited as limited cross-software evidence, while full-path exact OBC validation and full-path |
| pdf_text | 15172 | publication-grade posterior | allowed_nonclaim_or_blocker_context | 9. Publication-grade posterior convergence and economic posterior moments are not certi |
| pdf_text | 15190 | exact OBC | allowed_nonclaim_or_blocker_context | and computational boundaries, especially active liquidity, full-54 restoration, exact OBC validation |
| pdf_text | 15192 | publication-grade posterior | allowed_nonclaim_or_blocker_context | cial masks, accepted independent counterfactual generation, publication-grade posterior |
| pdf_text | 15249 | publication-grade posterior | allowed_nonclaim_or_blocker_context | D289 still does not certify publication-grade posterior convergence. This evidence supports |
| pdf_text | 15296 | paper is wrong | allowed_nonclaim_or_blocker_context | This checklist is the reason the report cannot yet say "the BGS paper is wrong" or "the BGS |
| pdf_text | 15297 | fully replicated | allowed_nonclaim_or_blocker_context | paper has been fully replicated." The current honest claim is narrower: the predecessor derivations |
| pdf_text | 15356 | publication-grade posterior | allowed_nonclaim_or_blocker_context | tion, exact structural counterfactual validation, publication-grade posterior convergence, or |
| pdf_text | 15376 | publication-grade posterior | allowed_nonclaim_or_blocker_context | 2.   Publication-grade posterior evidence. This blocker has narrowed materially, but the tar- |
| pdf_text | 15407 | exact OBC | allowed_nonclaim_or_blocker_context | 3.   Full-path exact OBC comparator or accepted approximation standard. The of- |
| pdf_text | 15483 | exact OBC | allowed_nonclaim_or_blocker_context | cial policy masks have not passed exact OBC validation, the headline QE/CBL eect |
| pdf_text | 15715 | publication-grade posterior | allowed_nonclaim_or_blocker_context | autocorrelation diagnostics remain adverse; therefore publication-grade posterior convergence |
| pdf_text | 15805 | exact OBC | allowed_nonclaim_or_blocker_context | 3.   Exact OBC or defended approximation.               The report needs either an accepted exact |
| pdf_text | 17318 | publication-grade posterior | allowed_nonclaim_or_blocker_context | active-liquidity model-design boundaries, publication-grade posterior nonclaims, exact-OBC failure |
| pdf_text | 17350 | exact OBC | allowed_nonclaim_or_blocker_context | cial-mask counterfactuals to exact OBC or accepted- |
| pdf_text | 17710 | exact OBC | allowed_nonclaim_or_blocker_context | cial lower-bound counterfactual needs either exact OBC validation or a defended ap- |
| pdf_text | 17952 | paper is wrong | allowed_nonclaim_or_blocker_context | named.   The report does not claim that the published paper is wrong, that the full BGS |
| pdf_text | 17956 | fully replicated | allowed_nonclaim_or_blocker_context | been established, or that the online appendix has been fully replicated. |
| pdf_text | 18095 | publication-grade posterior | allowed_nonclaim_or_blocker_context | 4. The report does not certify publication-grade posterior convergence.        The captured author |
| pdf_text | 18163 | exact OBC | allowed_nonclaim_or_blocker_context | 3.   Exact OBC or accepted approximation remains blocked. D338 accepts the initial-state |
| pdf_text | 18170 | structural QE/CBL | allowed_nonclaim_or_blocker_context | 4.   Structural QE/CBL eect sizes remain blocked by the OBC gate. Headline replay is |
| pdf_text | 18258 | publication-grade posterior | allowed_nonclaim_or_blocker_context | evidence. It must not call this publication-grade posterior convergence. |
| pdf_text | 18279 | fully replicated | allowed_nonclaim_or_blocker_context | that BGS has been fully replicated. The positive claim is that the restricted active-lambda recon- |
| pdf_text | 18290 | publication-grade posterior | allowed_nonclaim_or_blocker_context | standard, publication-grade posterior evidence, and same-object treatment of the required appendix |
| pdf_text | 18333 | structural QE/CBL | allowed_nonclaim_or_blocker_context | Therefore the report has no structural QE/CBL eect-size validation for the o |
| pdf_text | 18354 | paper is wrong | allowed_nonclaim_or_blocker_context | not claim that the published paper is wrong.      It does not claim exact OBC validation.       It does |
| pdf_text | 18354 | exact OBC | allowed_nonclaim_or_blocker_context | not claim that the published paper is wrong.      It does not claim exact OBC validation.       It does |
| pdf_text | 18355 | publication-grade posterior | allowed_nonclaim_or_blocker_context | not claim structural QE/CBL eect-size validation. It does not claim publication-grade posterior |
| pdf_text | 18355 | structural QE/CBL | allowed_nonclaim_or_blocker_context | not claim structural QE/CBL eect-size validation. It does not claim publication-grade posterior |

Interpretation: risky phrases are acceptable only when they occur as explicit
nonclaims, blockers, headings, or boundary statements. They are not acceptable
as positive claims. The current automated/manual audit verdict above should be
rerun after every report rebuild.
