# BGS D114 Remaining Blocker Table

Date: 2026-06-26

| blocker | current evidence | why it blocks final code/doc | next legitimate action |
| --- | --- | --- | --- |
| active `lamb_cbl` estimation | D75 active retests collapsed near lower support and localized nonfinite Hessian behavior to `lamb_cbl`; D75-D fixes `lamb_cbl=0.149`. | Full active QE/CBL estimation is not repaired; D75-D remains restricted. | Either develop a new source/code parameterization for `lamb_cbl`, or report it as fixed/nonidentified sensitivity. |
| full 54-row pydsge/Dynare surface | D76 maps D75-D to 45 rows by fixing/defering exactly nine rows. | The candidate is not the full BGS estimation surface. | Restore rows only with source-backed rationale and bounded diagnostics; no blind optimizer branch. |
| posterior convergence/validity | D77 bounded MH200 and D110 pydsge smoke runs are finite but diagnostic only; D110 max smoke R-hat remains `1.3999056134183565`. | Cannot use posterior moments, shocks, IRFs, or counterfactuals as final evidence. | Separate posterior protocol with stated chain budget, diagnostics, seeds, convergence criteria, and veto rules. |
| nominal-policy/labor residual surface | D113 finds no one-scalar repair for `rho_r`, `rho_p`, `rho`, `phi_pi`, or `sig_l`; best profile point is the mode for each. | The residual block remains a mixing/geometry concern even though no cheap scalar source edit is supported. | Treat as watched residuals in report; future work should examine joint geometry or posterior protocol, not scalar freezes. |
| `mean_l` measurement ambiguity | D112 shows `mean_l=0` worsens log probability by `1.7391520473256605`; active `mean_l` remains likelihood-relevant despite demeaned `Lab` data. | Labor measurement contract remains ambiguous; freezing `mean_l` would be unjustified. | Keep active/watched and document ambiguity; no blind freeze. |
| pydsge-Dynare exact objective equivalence | D76 likelihood residual is sub-log-unit, but about two posterior units remain in prior/objective accounting. | Exact implementation identity is not proven. | Investigate prior-normalization/objective convention only if needed for final posterior protocol. |
| shock/counterfactual replication | Not authorized and not supported by posterior diagnostics. | Cannot claim QE/CBL headline replication or BGS figures. | Define target figures/variables after posterior gate passes. |
| final BGS truth claim | Current result is a restricted candidate family with explicit unresolved blockers. | Unique final model claim would overstate the evidence. | State restricted candidate status and remaining blockers. |
