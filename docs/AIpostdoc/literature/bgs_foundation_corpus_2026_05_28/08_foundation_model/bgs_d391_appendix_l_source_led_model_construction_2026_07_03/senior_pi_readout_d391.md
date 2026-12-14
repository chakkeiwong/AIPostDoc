# Senior-PI Readout: D391 Appendix L

Verdict: `D391_APPENDIX_L_SOURCE_CONTRACTS_PARTIAL_STEADY_STATE_OR_OBSERVABLE_BLOCKER`.

D391 made Appendix L more concrete but did not make it executable as an exact
same-object replication.  We can derive the private-loan price/return and
private-loan bank shadow-value algebra conditionally from Appendix L and the
benchmark bank algebra.  The remaining hard blockers are the private-loan stock
scale, aggregate patient/borrower measurement split, Moody's BAA measurement
equation route, and debt-stabilizer calibration.  The local data file contains
`BAASpread`; the missing part is the Appendix L model/observable wiring, not
the raw data column.

Recommended next action: D392 should inspect/search source code and data for
those four missing contracts.  If they cannot be found, the only legitimate
runtime work is an explicitly labeled approximation-node seed, not an exact
Appendix L replication.
