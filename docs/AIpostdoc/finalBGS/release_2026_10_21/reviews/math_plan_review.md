# Independent mathematical/source review of the release master program

Date: 2026-10-21, Asia/Hong_Kong. Reviewer: native Codex colleague
`math_plan_review`, independent of the program author and manuscript editor.
Scope: read-only challenge of the plan and direct inspection of calibration
passages and their source; no manuscript edits and no whole-volume verdict.

Reviewed plan: `docs/plans/bgs_document_release_master_program_2026_10_21.md`,
SHA-256 `c741a70dce5e93014588ddbb2488be12819cfec1aec1f97ed924287c407d3632`.
Baseline PDF: `docs/AIpostdoc/finalBGS/bgs_final_2026_08_12.pdf`, SHA-256
`51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`.

## Verdict

**Focused amendments required before mathematical calibration or repair signoff;
safe baseline preparation and diagnosis may proceed.** The program has the
right comparator, preservation requirements, whole-document scope, and explicit
separation of compilation/process evidence from mathematical and reader
acceptance. It is substantially stronger than a checklist that merely records
that definitions and derivations were checked. The remaining material risk is
that its broad instructions are again satisfied by assertions instead of
reconstructed calculations and explicit source-to-report conversions.

The three requirements below should be added to the existing plan/issue record;
they do not require a new controller, schema family, or review ladder.

## Material amendments

### B1. Make calibration a falsifiable checkpoint with retained working

Phase 1 says to reproduce the five known cases and says that calibration supplies
the method. It does not explicitly state what evidence makes the method pass.
Naming all five cases or copying the previous diagnostic note would satisfy that
wording without demonstrating that the new review can diagnose another equation.

Require a calibration entry for each case that records the actual original
expression, the competing meanings or missing assumption, the reconstructed
calculation, the exact source anchor where relevant, and the downstream equations
that must be rechecked. The known cases all have to be identified correctly;
failure on one requires revising the review method before using its pass labels.
After repairs, independently redo each calculation against the repaired PDF.
Include at least the fresh investment-chain findings below, which were found
by this review rather than supplied by the PI. This is a calibration exercise,
not a held-out performance claim or proof of general error detection.

### B2. Require explicit conversions at every source/local notation boundary

“Source/version,” “units,” and “assumptions” are necessary but insufficient if
the report silently changes a variable while retaining its printed symbol.
Phase 2 should require each source-imported equation to have an exact source
equation/page anchor, an inspected source expression, and any local substitutions
or changes of convention. For a local derivation, identify its predecessors and
show the decisive manipulation. Mark unsupported or uninspected claims as open.

In the existing review record, retain the actual mappings when a quantity changes
between level, log deviation, detrended level, percentage/annualized units,
real/nominal units, shock innovation, or already-scaled linear shock. A familiar
symbol is not a mapping. A change in one convention must reopen the affected
downstream transitions and repeated presentations, including unchanged formulas
whose meanings depend on the corrected definition. A local equation cannot pass
merely because the same formula appears in a cited source with different units.

For linearization, the record must identify the expansion point and coefficient
transformation. In particular, changing the adjustment-cost argument from
`I_t/I_{t-1}` to `I_t/(gamma I_{t-1})` changes the derivative coefficients; it
cannot be implemented by changing the argument's steady state from gamma to one
while retaining the same curvature parameter without a chain-rule conversion.

### B3. Specify the independent mathematical review's closure set

Phase 4 promises independent reconstruction but does not explicitly require an
independent outcome for every material repair and its consequential dependents.
A reviewer could check the repaired equation while missing the next implication
that still uses its former meaning. Add: each mathematical repair closes only
after an independent witness checks the repaired result and all consequential
dependent transitions recorded in its issue row. Merge overlapping issues into
one checked chain where useful. Also independently challenge unchanged,
conclusion-bearing chains nominated by the full diagnosis; authors' local edits
are not the only possible source of error.

If a source disagreement or missing empirical artifact prevents that check,
the mathematical/source ledger remains open. Continue independent safe work.
Do not replace a missing check with a caveat if the report's conclusion relies
on the unverified claim. The final program status must state incomplete review
or the precise unresolved boundary instead of `release_candidate_agent_reviewed`
until the stated coverage and closure requirements are met. New experiments,
changed scientific scope, and publication remain outside the current mandate.

## Calibration findings and exact expected checks

I inspected the actual rendered baseline PDF pages 28, 120, 121, and 128
(printed pages 13, 105, 106, and 113), the active TeX passages, the earlier
diagnosis, and the relevant SW appendix/source-code excerpts. No old acceptance
label was used as evidence. Both mission validators were run and passed their
structural checks; that result supplies no mathematical acceptance.

| Case | Directly observed defect | Required discriminating calculation |
| --- | --- | --- |
| R01: (7.5) to (7.10) | The same productivity symbol multiplies production as a positive level and enters the marginal-product log as an additive deviation. The chapter initially calls its variables log deviations. | Define `A_t=exp(epsilon_t^a)` under unit steady productivity. Differentiate the level production function, retaining the fixed-cost distinction, then take the marginal-product log relative to its balanced-growth path. The result is `mpl_t=epsilon_t^a+alpha(k_t^s-l_t)`. |
| R02: display following (7.55) | Hat variables and their reference quantities are undefined. The unit coefficient on government spending is incompatible with uniform log deviations. | Start from `Y=C+I+G+a(Z)K_{-1}`. Define positive-variable log deviations, take a first-order expansion, divide by reference output, and distinguish `g_y hat G` from `(G-bar G)/bar Y`. State the shock-process rescaling too. |
| R03: (1.23) to (1.24) | The demand derivative is mentioned, but the product rule and nonzero common multiplier are omitted. | With `p=P_t^*` and demand `Q_j`, compute `d[(p-MC_j)Q_j]/dp = Q_j[(1-epsilon_p)+epsilon_p MC_j/p]`; multiply the expected sum by `-p/(epsilon_p-1)`. State atomistic fixed aggregates/costs, positive price, elasticity greater than one, and regularity permitting differentiation under expectation. The weighted sum is zero; its individual terms need not be. |
| R04: after (1.26) | `MC` is nominal in the objective but `log(MC/MCbar)` is called a real marginal-cost deviation. | Define `mc_t=log[(MC_t/P_t)/(bar MC_t/bar P_t)]`; derive the reset-price recursion and subsequent Phillips curve with this definition. Changing the definition alone does not explain the still-compressed recursion. |
| R05: utilization coefficient | `z_y` is called a steady-state share, although normal utilization has zero resource cost. | At `bar Z=1`, `a(1)=0`, show that the first-order cost is `a'(1) bar K_{t-1} hat Z_t`, with no first-order capital-deviation term. Map `a'(1)` to the steady real rental rate and make the dated capital-output ratio explicit. Never log the zero steady utilization-cost component. |

R01–R05 are correctly identified by the prior diagnosis. The program's proposed
equation-plus-transition rubric would catch them if the working above is actually
retained and checked. A rubric field saying “normalizations checked” would not.

## Fresh findings: investment normalization and signs

These are diagnostic additions to the execution queue, not a new scientific
scope or manuscript repair by this reviewer.

**N01: the adjustment-cost expansion point changes without a valid mapping.**
Active source `bgs_mathematical_economic_teaching_reconstruction.tex:4639`, visible on PDF page
121 / printed page 106, states `S(1)=S'(1)=0` immediately after defining
`x_t=I_t/I_{t-1}` for trending levels. The SW appendix (ECB WP 722, PDF page 51 /
printed page 50, section 1.3 following equations (10)–(11)) explicitly states
`S(gamma)=S'(gamma)=0`. That source page was visually inspected; the text extract
drops the gamma glyph and must not be treated as the exact equation.

Later, active source lines 5326–5381 say the normalized ratio has steady state
one, define `varphi=S''(1)`, use `S'(I_t/I_{t-1})=varphi x_t+O(x_t^2)`, and then
retain `gamma^2 varphi` in the collection line. These conventions cannot all be
identified without specifying a new normalized cost function. If
`x=I_t/I_{t-1}` and `S''(gamma)=varphi`, then

```text
x_t = gamma exp(i_t-i_{t-1}),
S'(x_t) = varphi gamma (i_t-i_{t-1}) + second-order terms,
x_t S'(x_t) = varphi gamma^2 (i_t-i_{t-1}) + second-order terms.
```

Alternatively define `S_tilde(v)=S(gamma v)`, in which case
`S_tilde''(1)=gamma^2 S''(gamma)`. Use one convention consistently. Recheck the
capital law, investment FOC, investment equation, investment-shock scaling,
and all repeated derivations together.

**N02: the schematic investment FOC reverses the adjustment signs.**
The display labeled `eq:sw-investment-foc-structure` writes

```text
1 = Q_t epsilon_t^i + A_today - E_t A_tomorrow.
```

Its prose defines `A_today` as today's marginal adjustment cost and
`A_tomorrow` as tomorrow's cost saved. The exact FOC
`eq:sw-foc-investment-complete` and the later collected linear relation require
the opposite signs for those definitions: minus the current cost plus the
discounted future saving. Either the signs or the definitions must change;
the current bridge is inconsistent with both surrounding derivations.

**N03: primitive and divided investment shock still share a symbol without
the actual conversion.** The collection equation contains `q_t+epsilon_t^i`.
Dividing by `D=(1+beta gamma^(1-sigma_c)) gamma^2 varphi` gives
`i_2 q_t+i_2 epsilon_t^i`, whereas the target investment equation has
`i_2 q_t+epsilon_t^i`. The prose acknowledges rescaling but says the divided
line “gives” the target without introducing distinct primitive and linear
shocks. Define `epsilon_linear=i_2 epsilon_primitive` at first order, and
propagate the same conversion to innovations and the capital-accumulation
equation. Source/code discrepancies about this scaling must remain visible.

Source-dispatch correction: these Chapter 7 passages also occur in the
forensic-main duplicate. The parent isolated rebuild identifies their rendered
route through `bgs_domain_reader_rewrite.tex` into
`bgs_mathematical_economic_teaching_reconstruction.tex`; the three fresh findings
were checked in that active copy before this review was finalized. Repair that
active copy, with compiled source mapping as the authority.

The local code witness
`03_code_and_replication_sources/sw2007_pfeifer_dsge_mod/Smets_Wouters_2007_45.mod`
explicitly discusses investment-shock coefficient differences in its opening
comments. Its executable-looking status does not resolve those differences.
No model execution was performed or needed for these algebraic findings.

## Improvements that do not block safe execution

- Use deterministic symbolic or finite-difference checks for decisive derivative
  and normalization identities when useful. Do not require a tool check for
  every display or treat it as economic validation.
- In final review, state the strongest remaining limitation: the process can
  establish a thoroughly reviewed candidate, not guarantee the absence of every
  error. The current human-acceptance boundary already handles this correctly.
- Use the plan's existing single issue record for the extra working and
  dependency closures. More administration is not the missing capability.

The reviewer remains available for one focused follow-up on these amendments.

## Focused follow-up

The revised program inspected later on 2026-10-21 explicitly retains calibration
working and post-repair rederivation, source expressions and exact anchors,
normalization/curvature mappings, downstream invalidation, and independent
closure of material repaired chains. **B1–B3 are addressed at the plan level;
the mathematical review plan is cleared for execution.** This is scoped plan
clearance only. No manuscript correction, mathematical closure, whole-document
read, or release acceptance follows from it. Chapter 7 diagnosis continues
read-only, with actual checks and remaining gaps to be recorded separately.
