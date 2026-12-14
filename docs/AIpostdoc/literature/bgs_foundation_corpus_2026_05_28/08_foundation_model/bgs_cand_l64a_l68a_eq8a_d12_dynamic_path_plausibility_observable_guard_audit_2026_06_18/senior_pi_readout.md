# Senior PI Readout: D12 Dynamic Path Plausibility

Date: 2026-06-18

D12 says: the ZLB/OccBin adapter still works, but the candidate is not ready for policy or BGS
interpretation.

The representative shocks parse and run. The ZLB threshold and clamp behavior remain coherent.
QE/CBL helper variables do not blow up under an `e_r`-only shock.

The blocker is the financial block. The largest overall response is the bank incentive multiplier
`mu`, above 100 in absolute value on impact, and the largest watched response is bank net worth
`n`, around 19 to 23 depending on shock size. That is too large to treat as an economically
interpretable IRF without auditing the financial-block scale, sign, and source mapping.

The next step is not more policy simulation. It is a financial-block scale/sign source audit for
NRP-011 through NRP-017, especially `mu`, `nu_k`, `lamb_k`, `omeg`, `n`, `nn`, `lev`, and the L64/L68
branch rows.

