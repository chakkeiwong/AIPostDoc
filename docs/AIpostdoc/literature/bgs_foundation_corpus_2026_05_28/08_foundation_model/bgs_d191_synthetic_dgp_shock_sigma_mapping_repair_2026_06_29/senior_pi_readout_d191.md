# Senior PI Readout D191

Verdict: `synthetic_dgp_mapping_bug_confirmed_with_residual_joint_interaction`.

The D182 generator directly looked up shock names such as e_i in a prior-name list containing sig_i, so it fell back to unit shock sigmas and generated accepted paths with effective shock standard deviations near the amplitude scale. Setting active shock sigmas to the effective scale improves over the nominal declared truth, confirming a synthetic-DGP mapping bug. However, the D190 joint point still beats the effective-scale vector, so a residual policy/shock interaction diagnostic remains.

Practical implication: update the committee report so the synthetic blocker distinguishes code-bridge parity from the synthetic-DGP shock-parameter mapping error.
