# Chapters 8–11 and Part IV opening: independent mathematical diagnosis

Date: 2026-10-21. Reviewer: math_plan_review. Baseline PDF SHA256
51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11.
Recorded scope: PDF147–182, inspected in ordered groups of at most six individual
90-dpi rendered pages, with text/source checks alongside. This is independent
mathematical diagnosis, not root continuous whole-volume or fresh-reader coverage.
No manuscript edits, model runs, or release acceptance.
The filename preserves the original broader assignment; root's separate
diagnosis covers PDF183–214. This report does not claim that later coverage.
The original90-dpi renders are retained as historical evidence and do not
satisfy the subsequently enforced minimum1000-pixel width/height audit rule.
The algebra/source findings remain valid; a conforming fresh rendered pass
must be recorded separately rather than retroactively changing this evidence.

That conforming follow-up is now complete. All36 PDF147–182 pages were
inspected individually at140dpi (1190×1540 pixels), in six ordered groups
with carried entry/exit understanding. The exact image hashes, observations,
and states are in `chapters_8_11_fresh_render_inspection.json`. The original
90-dpi record above remains historical. All120 equation-inventory records
in this scope have separately authored judgments in
`chapters_8_11_display_exposition_reviews.json` (79 mechanism,41 support);
96 retain repair obligations. Those counts establish assigned coverage only,
not correctness or acceptance of the unrepaired manuscript.

## Segment states and display checks

| PDF pages | Entry understanding | Checked content and exit understanding | Open defects |
|---|---|---|---|
|147–152|The Chapter7 SW block explains why future rates/inflation affect current demand; source/derivation defects remain there.|PartIII and Chapter8 introduce a notional/actual split, then solve one- and two-period scalar spells. Substituting (8.6) into (8.5) gives (8.7)–(8.9); eliminating tomorrow from (8.10)–(8.12) gives (8.13). Numeric -1.125, -1.0714286, -.1428571, .1428571 are correct conditional on the asserted continuation. Inequality convention assigns equality to slack. Exit: the algebra establishes path dependence, but the continuation's origin and certainty-equivalent interpretation remain unspecified.|OB-01,02,03; rendering overlap on PDF148 visual.|
|153–158|The algebra establishes path dependence, but the continuation's origin and certainty-equivalent interpretation remain unspecified.|(8.21)–(8.22) correctly substitute actual policy into scalar rows; (8.27)–(8.38) correctly collect linear blocks and invert conditional on nonsingularity. The Q matrix in (8.41) is orthogonal and transforms [1,2]' to [sqrt5,0]'. Chapter9 introduces (l,k) as slack-start and duration. Exit: conditional matrix maps work when forcing and terminal laws are specified; singularity is not yet correctly classified, and a one-spell search has not established general equivalence.|OB-04,05,06; source conditioning check pending.|

## Findings

|ID|Anchor|Diagnosis and required repair|
|---|---|---|
|OB-01|(8.1)–(8.4), PDF149–150; (8.19),PDF153|Rates are introduced as actual levels with zero floor, then Euler/policy rows are called local deviations without the steady nominal intercept/floor conversion. If i is a deviation, floor is -i_ss; if i is a level, the Taylor rule requires its intercept and r* has matching level units. State one convention and explicitly normalize it. Recheck every later chi/measurement conversion.|
|OB-02|(8.5)–(8.15),PDF150–151; (8.23),PDF154|The supposed ordinary continuation s1=.4,s0=.2 is selected without deriving it from the slack equation or specifying future forcing. For no future forcing, the slack coefficient condition is a*s1^2-(1+gamma*phi)*s1+rho=0. With a=.5,rho=.2,phi=1,s1=.4 it implies gamma=-.3, contrary to a positive rate sensitivity. Either give a genuinely consistent toy ordinary solution (including forcing) or label the continuation as imposed boundary data and limit the claim to conditional algebra; do not call an arbitrary terminal map the equilibrium continuation.|
|OB-03|(8.10)–(8.17),PDF151–152 and (8.24)–(8.26),PDF154|Conditional means are used as future realized notional rates/signs. With uncertain future innovations, sign(E rate) does not determine pathwise regime. Explicitly introduce the zero-future-shock/anticipated deterministic path approximation and distinguish it from stochastic rational-expectations equilibrium. Also the first slack date is not sufficient to prove all subsequent dates slack absent invariance of the terminal solution; check the full tail or state that condition.|
|OB-04|(8.30)–(8.33),PDF155|The same named NK rows silently drop r*_t and v_t from (8.2),(8.4). They are said to be schematic but the forcing location is not shown. Display the A/B/C/D/E stack with these terms or explicitly set them to zero for this illustration, and show how notional rate is reconstructed after actual policy row replacement.|
|OB-05|After (8.38),PDF156|Singular M can represent genuine conditional nonexistence or indeterminacy, not only redundant rows or a bad partition. Counterexample: scalar binding equation (1-a*s1)q=b with a*s1=1; b≠0 has no solution and b=0 has infinitely many. Rank-revealing preprocessing cannot repair this. State both cases and test augmented rank/uniqueness before assigning the failure to numerical partition.|
|OB-06|Chapter9 opening,PDF158|A single (l,k) spell is described as representing the same problem as a general OccBin regime sequence. Source assumptions restricting multiple crossings and future shocks must be stated before claiming equivalence; currently a scope question pending source/next-section check.|

## Status

The initial checkpoint ended at PDF158. The completed scoped diagnosis below
extends the recorded coverage through PDF182; identified defects remain open
for manuscript repair.


## Additional segment states (continuing the same independent pass)

| PDF pages | Entry understanding | Checked content and exit understanding | Open defects |
|---|---|---|---|
|159–164|Conditional matrix maps work when forcing and terminal laws are specified; singularity is not yet correctly classified, and a one-spell search has not established general equivalence.|(9.1)–(9.8), (9.20)–(9.24) correctly iterate a time-invariant affine law; the finite sum works without an inverse. The order Psi*N^k*Nhat^l correctly applies slack then binding then terminal restriction. The zero-row and inconsistent-row examples distinguish two rank situations. Exit: affine algebra works, but the scalar stored-values paragraph violates its own terminal condition; current-control uniqueness and an all-dates sign check remain required.|OB-03,05,06,07.|
|165–170|Affine algebra works, but the scalar stored-values paragraph violates its own terminal condition; current-control uniqueness and an all-dates sign check remain required.|Chapter10 reproduces OccBin M1/M2 and the last-binding-period solve correctly. (10.13)–(10.15) follow by collection. Gross-rate threshold1 is internally consistent. The source Section2.1–2.2 expressly requires zero expected future innovations and stable reference solution; these prerequisites are absent in the chapter. Exit: conditional backwards algebra is valid but the claimed equilibrium meaning still omits the approximation and terminal-validity assumptions.|OB-03,08; arrow-label overlap PDF167.|
|171–176|Conditional backwards algebra is valid but the claimed equilibrium meaning still omits the approximation and terminal-validity assumptions.|(11.1)–(11.7) copy generic max-system structure but omit the augmented matrices. The terminal index correction in (11.13) is consistent with x_t=[s_t-1,c_t] and first slack date t+k. Geometric sums and terminal solves are correct given inverses; Boehl's printed Prop1 comparison is indeed inconsistent with its own regime law. Exit: source-order equations require explicit expectation/max, shock-state, and one-spell restrictions; corrected endpoint formulas do not supply these missing transformations.|OB-06,08,09,10.|
|177–182|Source-order equations require explicit expectation/max, shock-state, and one-spell restrictions; corrected endpoint formulas do not supply these missing transformations.|(11.24) Q rotation and (11.25) solution are correct. Direct substitution into (11.26)/(11.27) gives the hatted slack and unhatted binding recursions (11.32)/(11.33), including intercept signs. Numeric maps (11.35)/(11.36) and margins -.010204 and .000715 are correct to rounding; the text correctly limits this to first-exit checks. PartIV opens six convention questions. Exit: the affine recursions check, but missing base cases and assumptions block a self-contained general solver derivation; BGS candidate timing is now the next dependency.|OB-05,09,10,11.|

## Additional findings

|ID|Anchor|Diagnosis and required repair|
|---|---|---|
|OB-07|PDF160, paragraph after(9.12)|The scalar law x_next=.8x+1 is now given terminal post-spell value0, but calls1,1.8,2.44 its stored conditional values. Those are forward values from x_t=0 and violate that terminal condition. To solve x_t+k=0, initial controls are -1.25,-2.8125,-4.765625 for k=1,2,3. Distinguish propagation from conditional control solution and use a coherent boundary example.|
|OB-08|Chapters8–11 generally; especially (11.1)/(11.3) to(11.8),PDF171–173|E[max(Z,b)] is replaced by max(E[Z],b) without a condition. They differ for a nondegenerate random future constrained quantity. Source OccBin Section2 expressly fixes future innovations at zero and cannot capture precautionary effects; Boehl's source also presents this expectation relocation without a general justification. State the deterministic anticipated-path/first-order approximation and the measurability exception. Do not call the result an exact stochastic rational-expectations solution.|
|OB-09|(11.2)–(11.7),PDF171; (11.8)–(11.10),PDF173|Adding epsilon_t+1 changes dimensions, but A,B,C,h,a,b,c retain names and no block definitions or zero-mean shock expectation are provided. The source gives the augmented blocks explicitly. Show them and explain that s_t-1 includes information updated by the current shock. Also define N=P^-1*M, which is absent. From(11.8), the local slack matrices are Phat=P-sum(hp), Mhat=M+sum(hm); make the sign derivation explicit instead of importing the source's ambiguous plus sign.|
|OB-10|(11.11),(11.15),PDF174; (11.32)/(11.33),PDF178|Unconstrained solution existence/stability and local control-block invertibility are assumed but unstated. A right-hand side being known does not establish a unique solution for c. Give dimensions, rank conditions, and base maps f(0,0,s)=Omega*s, g(0,0,s)=G*s, with terminal stable G and zero intercept. If k=0, l is redundant and must reduce to ordinary solution; current recursion is only stated for k>0.|
|OB-11|PDF175(11.21),PDF177–179|The written range j<l AND j>=l+k is empty for k>=0. It intends the union of before and after sets, so use OR/in-set-union explicitly in all repeats(9.13),(9.28),(11.21). Their prose says before and after, but the formal index expression must not be logically vacuous. Also checking only(11.22) as claimed after(11.33) omits both outside-spell conditions.|

## Source-supported scope corrections

Guerrieri–Iacoviello(2015), Section2 and2.1–2.2 (printed23–24):
reference-regime BK existence, return in finite time, and no future shocks
expected. The explicit limitation is no precautionary effect from as-yet
unrealized shocks. All corresponding local equations must carry that scope.
Boehl efficient-OBC working paper, Section2 assumptions1–2 and2.1–2.3:
unique stable ordinary solution, single-spell (l,k) representation, and an
applied earliest-start selection rule. This is the inspected source of the
local maps; it does not establish equivalence for arbitrary multiple-spell
regime paths. The paper's explicit formulas and algorithm make the restriction
visible even where its rhetoric is broader.

The geometric/matrix derivations were checked locally; no model was run.
Recorded diagnosis is complete for PDF147–182. Root owns the separate
PDF183–214 diagnosis and whole-document coverage reconciliation.

## Additional findings from the conforming rendered follow-up

The 140-dpi pass confirms the equation/source findings above and identifies
the following exact repairs. These are manuscript obligations; adding them
to this report does not close them.

|Anchor|Required repair|
|---|---|
|PDF148,161,167,176 comparison diagrams|The joining-arrow label “compare the same object” overlaps both boxes. Reserve a separate line or an adequate gap, and inspect the new rendered diagram.|
|PDF149–150 World A/B visual|Keep the caption with the diagram rather than splitting the explanation across the page turn.|
|PDF164 supplied margins|The four margins `.20,-.40,-.10,.05` verify dates0–3 only. Qualify the claimed complete sign screen unless a stable-tail invariance condition supplies the remaining dates.|
|PDF168 last-binding-period solution|Call the procedure backward induction or backward substitution. No optimization/value-function step has been supplied to justify “dynamic programming.”|
|PDF172 regime wording|Use “at or above” outside the binding spell, consistently with the convention that equality is slack.|
|PDF174 ordinary map|The map `c=Omega*s` applies to an ordinary continuation that remains slack. A current slack inequality alone does not justify it when a later binding spell is anticipated.|
|PDF177 map convention|Explicitly announce the change from source arguments `f(k,l,s)` to recursion arguments `f(l,k,s)`, or retain one order throughout.|
|PDF179 failure table|Allow genuine nonexistence and indeterminacy at a singular conditional solve. A different matrix partition is not a universal repair.|

No further numerical or source diagnostic is needed to establish these
confirmed defects. Candidate-only repair and independent verification remain
the next steps.
