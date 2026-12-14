# Senior-PI Readout: D326

D326 isolates the dominant D325 mismatch to material `e_lk` propagation differences in the `mu`, `nu_b`, and `nu_k` financial block rows. The source YAML and generated Dynare file both contain the same visible `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` equation, so the next node must inspect solver/linearization semantics rather than look for another surface-level equation typo.
