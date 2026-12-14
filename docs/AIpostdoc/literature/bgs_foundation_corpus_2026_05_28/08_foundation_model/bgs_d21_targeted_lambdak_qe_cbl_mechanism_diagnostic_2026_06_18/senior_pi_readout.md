# Senior PI Readout: D21

Date: 2026-06-18

D21 tested the remaining mechanism shocks directly: lambda-k, QE bond, QE
capital, and CBL. It did not test policy validity or empirical fit.

The useful news is that the branch map is now much clearer:

- all 64 mechanism-shock paths extracted successfully after one same-file retry;
- all D21 mechanism shocks are nonbinding, so this is not yet a ZLB/OBC policy
  test;
- L64 and L68 both move financial/intermediary responses;
- L64 remains the largest financial hotspot, especially under QE-capital and
  lambda-k shocks;
- L68 is material, especially under QE-bond and QE-capital shocks;
- EQ8 is silent for these mechanism shocks, consistent with D20 showing EQ8
  needs a direct investment shock to be observed.

The planning-leading candidate remains `cand_l64a_l68a_eq8a`, not because it is
proven correct, but because source and code-witness evidence still favor
L64-A/L68-A/EQ8-A. The runtime evidence says the retained comparator branches
matter enough that they cannot be erased casually.

The next serious move is a D17-D21 branch-evidence synthesis gate. That gate
should decide which branches are planning-leading, retained stress comparators,
or still live blockers before we spend runtime budget on a policy-binding/OBC
ladder.
