# Chapter 16 consolidation review

Reviewer: /root/math_plan_review. Date: 2026-10-22.

Scope: the first conditional block, bgsrendercandidatespecifications, in
source/part_iv_candidate_and_evidence_archive.tex. Root owns edits.
Compared with ch16_before_consolidation.tex and ch16_consolidation.md.
The first consolidated block is retained at
/tmp/bgs_ch16_post_consolidation_initial.tex, SHA256
0efb39719fa11fa09c52ec17fb9413d17144cb19e7cd20395b7f5c218bc3696c.

**Final source verdict: PASS after the four focused repairs below.**
The initial findings are retained as an account of what was checked and
changed. Rendered-page review is still pending.

## Initial verdict

**Preservation and local algebra PASS; acceptance of the initial consolidation
BLOCKED by a local sign/reference ambiguity in the new aggregate-net-worth
paragraph.** Two further prerequisites need explicit local wording, and the
planned Euler-to-shadow substitution is still stated without being shown.
Root was notified of each finding. The announced Euler-before-SDF reorder
and removal of a repeated liquidity identity were not yet present in this
snapshot. Final repair verification will be recorded below.

This is a source comparison. It does not certify rendering, complete source
corpus coverage, new economic computations or human reading acceptance.

## Preflight

The risks were loss of a unique qualification when duplicates were removed,
aliases pointing to a different relation, reusing a difference with a
different sign or reference, and treating a current-return check as a
future-return check. The comparison examined every removed display, all old
labels, the dated diagnostics and each new bridge paragraph. Counts and
hashes identify coverage; they are not acceptance criteria.

## Findings requiring repair

### C16-R1 — Aggregate wealth differences need one sign and unit convention

Initial location: paragraph beginning “The change in entrant wealth joins
the surviving-bank change in absolute units.”

The preceding entrant comparison is
N_n^B n^B_{n,t} - N_n^A n^A_{n,t}, explicitly allowing branch-specific
steady entrant wealth. The new paragraph writes
N Delta n_t = Delta N_{e,t} + Delta_{Nn,t} without defining
Delta_{Nn,t} or the shared aggregate reference N.
Chapter 14's unsuperscripted Delta_{Nn,t} was defined as A minus B,
the opposite direction to the preceding Chapter 16 display.
That earlier convention cannot silently supply the missing definition.

For a B-minus-A comparison, define the absolute perturbation differences:

    Delta N_t = N^B n_t^B - N^A n_t^A,
    Delta N_{e,t} = N_e^B n_{e,t}^B - N_e^A n_{e,t}^A,
    Delta N_{n,t} = N_n^B n_{n,t}^B - N_n^A n_{n,t}^A.

Then Delta N_t=Delta N_{e,t}+Delta N_{n,t} follows by subtraction.
These are differences in level perturbations, not the total difference
including the two economies' steady wealth gap. N Delta n_t is valid
only when a common aggregate reference is explicitly imposed.

For the planned joint capacity calculation, differentiating the binding
relation is more informative than saying only a^N Delta N_t.
With A_k=QK_b, A_b=Q^bB_b and D=lambda_k-nu_k, at a common
zero-liquidity reference,

    D Delta A_k
      =(nu_b-lambda_b)Delta A_b
       +A_b(Delta nu_b-Delta lambda_b)
       +(nu_L+lambda_L)Delta L
       +nu_n Delta N +N Delta nu_n
       -A_k(Delta lambda_k-Delta nu_k).

This is a common-reference differential, not a subtraction of arbitrary
branch steady states. It reveals the induced coefficient movements the
prose currently asks the reader to supply.

### C16-R2 — State the capital-return hold in the spread diagnostic

Initial location: eq:c79-delta-gzspread.

Delta excess_t^{KB}=-E_t Delta r^b_{t+1} follows from
excess_t^{KB}=E_t r^k_{t+1}-E_t r^b_{t+1} only when
E_t Delta r^k_{t+1}=0. The lead-in fixes the SDF and deposit return
for the bond-value row but does not state this additional hold.
The later phrase “all other receiver terms fixed” supports the intended
diagnostic, but the condition belongs before the displayed comparison.

### C16-R3 — Name the normalized investment disturbance locally

Initial location: opening of “Investment Today And Capital Services Tomorrow,”
before eq:branch-eq8a.

The capital-law coefficient is correct for the source's normalized
investment-equation disturbance. Other passages use v_{i,t} for the
primitive log efficiency. This chapter must remind the reader that its
printed v_{i,t} means the normalized disturbance and that primitive
efficiency equals (1+b_i)gamma^2 S'' v_{i,t}. Otherwise the same symbol
appears to change meaning while the chapter claims fixed shock units.

### C16-R4 — Show the shifted Euler substitution

The map calls for substituting the shifted saving condition into the three
shadow-value rows. The initial passage recalls the conditions and prints the
shadow rows but leaves the substitution to the reader.

Let h_{t+1} stand, only for this calculation, for
(M theta nu_n/Omega)[(1+mu)hat nu_{n,t+1}+mu hat mu_{t+1}].
The corrected product rule and zero conditional mean of next period's news
imply

    E_t hat Omega_{t+1} = -r^d_t + E_t h_{t+1}.

Substitution gives

    hat nu_{n,t} = E_t h_{t+1},
    nu_k hat nu_{k,t}
      =beta Omega[R^k E_t(r^k_{t+1}-r^d_t)
                   +(R^k-R^d)E_t h_{t+1}],
    nu_b hat nu_{b,t}
      =beta Omega[R^b E_t(r^b_{t+1}-r^d_t)
                   +(R^b-R^d)E_t h_{t+1}].

The cancellation makes the one-date shift visible. When moving the Euler
paragraph earlier, retain local definitions of the household multiplier
ratio M_t and the safe real return known on the contracting date.
This is a missing explanatory step, not a new disputed model equation.

## Preservation and aliases

The initial block retains all **41 old equation labels**, with no duplicate
label inside the block and no added label. All outgoing equation references
have targets in the current source tree. Because all old labels remain
in the same active conditional, no source-level orphan among those references
is created. The pending build must verify active rendering and final numbers.

The combined alias eq:coherence-c62-return on eq:branch-c62-capital-return
is legitimate: both name

    R^k r_t^k=A(mc_t+f_t-k_t^s)+(1-delta)q_t-R^k q_{t-1}.

The old accompanying definition A=R^k-(1-delta) is retained immediately
before the display. It is not a differently normalized return.

The initial block has 46 displayed units against 54 in the preserved
version. Each non-verbatim old display was inspected:

| Old display | Disposition |
| --- | --- |
| Predecessor spine + deltas + choices = specification | Procedural roadmap replaced by the opening argument; no equation lost. |
| Bare bank-held asset-value expression | Retained inside the source entrant law and the asset-value difference. |
| Unsubstituted C.75 product rule | Substituted version retains steady M and news; R4 asks to show the transition. |
| Duplicate bank-held entrant law | Retained at eq:branch-l68a with branch-specific steady entrant wealth. |
| First C.62 payoff display | Identical row retained with both labels and steady A definition. |
| Investment-to-capital-to-shadow-value arrow | Retained inline with the same t/t+1 dates. |
| Duplicate long-bond level return | Retained at eq:branch-c79-level-return. |
| Closing predecessor-to-BGS roadmap | Replaced by the substantive full-equilibrium closure paragraph. |

No citation command was removed. The notation table, 4Y measurement
denominator, coordinate/intercept convention, bank-held leverage and
distinction among source, hybrid and full-total entry remain. Removed
classification tables have their substantive distinctions in local passages
and Chapter 15's source-anchored conflict sections.

## Checked dated and unit diagnostics

**C.75 and shadows:** the retained steps preserve
E_{t-1}hat M_t=-r^d_{t-1} and E_t hat M_{t+1}=-r^d_t.
Direct shadow sensitivities are beta Omega(R^k-R^d),
beta Omega(R^b-R^d) and one. Realized news is not silently set to zero.

**Bond payoff and fiscal service:** differentiating
R_t^b Q^b_{t-1}=xi+kappa_b Q_t^b gives the positive current-price
coefficient. The conversion kappa_price^b=s_79 kappa_b is equivalent
only when both sides change sign together. At fixed other fiscal terms,
the current inherited service increment is
(R^b Q^b B/gamma)Delta r_t^b with a positive expenditure sign.
The bond shadow value and spread instead use E_t Delta r^b_{t+1}.
The clocks remain distinct.

**Liquidity conversion:** L^{q,N}=P L^q and zero steady liquidity imply
tilde L=L^{q,N}/(PY)=L^q/Y, hence L^q=Y tilde L to first order.
Delta L=L^{q,cand}-Y tilde L is in one fixed real unit system.
(1-Y)tilde L is explicitly a subtraction of numerical conversion
coefficients in those units.

**Current versus lagged liquidity:** capacity receives
(nu_L+lambda_L)Delta L_t. Retained earnings receive
(theta/gamma)(R-R^L)Delta L_{t-1}; survival supplies theta and conversion
of the inherited stock into today's trend units supplies 1/gamma.
Both factors survive.

**Paired zero-error tests:** zero current bond error does not set its
conditional next-return error to zero; zero current liquidity error does
not set its inherited error to zero. The diagnostic retains both dated
conditions in each case, holding other receiving terms fixed. Under those
conditions the three bond changes and two liquidity changes vanish.
It does not prove full-equilibrium agreement.

**Entrant law:** source, full-total and historical hybrid remain separate.
Subtracting their laws in absolute units yields the entrant difference.
Bank leverage still includes LEV N_Y and still uses bank-held assets
regardless of the transfer base. There is no missing leverage factor.

**Capital clock:** the source/comparator loading difference is
[1-(1-delta)/gamma]b_i gamma^2 S'' v_i at the same normalized
innovation and fixed inherited capital/investment. Capital chosen at t
supplies K^s_{t+1}=U_{t+1}K^p_t; its payoff enters the date-t conditional
shadow value. The utilization cancellation, gross/net-output conversion
and historical compact-row qualification remain with the return formula.

**Historical liquidity helper:** set a=d_b theta, rho=rho_cbl,
B=mu lambda_L+Omega R and C=1+mu. For
nu_L=a rho B/(1-a rho C), fixing other arguments gives

    partial nu_L / partial lambda_L = a rho mu/(1-a rho C),
    partial nu_L / partial rho = a B/(1-a rho C)^2.

Both derivatives are correct with nonzero denominator. They remain
derivatives of the literal historical helper, not source C.38 or total
equilibrium derivatives.

**Policy consequence:** a higher expected capital spread lowers the
notional rate at positive spread-response coefficient and fixed other
rule inputs. If it pushes a binding notional rate farther below the
floor, the current actual rate stays at the floor; the exit date still
requires a regime solution. Shifting rate coordinates also requires
shifting the observation intercept, as the retained reference notes state.

## Final repair verification

Verified the source changes at 2026-10-22T08:11:21 UTC.

| Finding | Final status and checked repair |
| --- | --- |
| C16-R1 | PASS. All three wealth differences are explicitly B minus A and measured as absolute perturbations using their own steady levels. The text restricts N Delta n to a common aggregate reference. A separate product-rule calculation uses one specified reference economy and distinguishes that differential from subtracting full model solutions. |
| C16-R2 | PASS. The spread comparison now explicitly holds expected capital return fixed as well. |
| C16-R3 | PASS. The opening defines v_i as the normalized investment-equation disturbance and gives its conversion to primitive efficiency before printing the capital laws. |
| C16-R4 | PASS. The dated Euler conditions and multiplier definitions now precede the SDF row. The new continuation term H is defined locally, and the three displayed substitutions give the correct net-worth cancellation and the capital/bond funding coefficients. |

The new capacity display follows directly from
QK_b=a^B Q^bB_b+a^L L^q+a^N N:

    d(QK_b)=a^B d(Q^bB_b)+Q^bB_b da^B
            +a^L dL^q+L^q da^L+a^N dN+N da^N.

At zero reference liquidity, only L^q da^L vanishes; a^L dL^q
remains. The repaired text says this explicitly. It does not incorrectly
reuse a common-reference coefficient across different branch steady states.

For the new Euler substitution, combining
-(R^j-R^d)r^d_t-R^d r^d_t gives -R^j r^d_t for either
j=k or j=b. The new capital and bond displays use exactly those
coefficients. The net-worth funding terms cancel as claimed. The
predetermined real-return premise and zero conditional-mean news are local.

All 41 old labels still survive, with no duplicate in this block. The
outgoing reference targets remain present in the source tree. The
equivalent C.62 alias remains intact.

Exact source binding:

- Preserved ch16_before_consolidation.tex SHA256:
  98453e5f255720e6de7ebd2815fd68d9abf91ecac59ca9ba729c9ad0a13f51f0.
- Repaired first conditional block SHA256:
  0191b52c77e2cd37da41ddcdfd11159a5dab7ffd26793d3a02a2abda61c9e931.
- Whole part_iv_candidate_and_evidence_archive.tex SHA256 at review:
  3f20eab812cf1ff7ce87ca5d47d98fc1007c287adcf4adf686203bc9a008b730.

The exact repaired first block is retained at
/tmp/bgs_ch16_post_consolidation_repaired.tex. It is the scoped mathematical
binding; the whole-file hash also includes the later historical-evidence
conditional, which was outside this consolidation review.

No unresolved mathematical blocker remains in this source consolidation.
The repeated liquidity identity is a remaining editorial repetition, not
an algebraic loss or inconsistency; it does not alter the above verdict.
The monograph_v1 build and rendered-page review remain pending. No model
run, new estimate or whole-document acceptance is claimed here.
