# D447 Math-Code Alignment Audit

Date: 2026-07-07

Target: `bgs_final_committee_report_d446.tex`

Status: `DIAGNOSTIC_REPAIR_QUEUE_READY`

## Boundary

This audit uses MathDevMCP structural math-code tools. Structural matches and
mismatches are diagnostic. They do not prove code correctness, pydsge
correctness, Dynare correctness, exact replication, or final BGS truth.

## Audits

### Kernel Decomposition

Math:

```text
K_P(theta)-K_D(theta) = (ell_P(theta)-ell_D(theta)) + (pi_P(theta)-pi_D(theta))
```

Code-shaped snippet:

```python
kernel_residual = k_p - k_d
likelihood_residual = ell_p - ell_d
prior_residual = pi_p - pi_d
```

MathDevMCP result: `structural_mismatch`.

Reason: the displayed math contains `theta` as the parameter-vector argument,
while the bounded code-shaped snippet encodes only values at one fixed common
point. This is not a substantive refutation of the accounting identity. It is a
good warning that D447 should describe the bridge as a fixed-point accounting
diagnostic at a common parameter vector, not as a general implementation proof
over all `theta`.

### Deposit-Return Bridge

Math:

```text
r_d = r_n - E_pi_next + v_u
```

Code-shaped snippet:

```python
r_d = r_n - E_pi_next + v_u
```

MathDevMCP result: `structural_match`.

Boundary: the result is structural term visibility only. It supports the
reader-facing explanation that the wedge changes the deposit return, but it
does not prove the full BGS implementation or the bank-block propagation.

## D447 Repair Implications

| Repair ID | Implication |
| --- | --- |
| `D447-R06` | In the likelihood bridge, add that the numerical comparison is at fixed common parameter points and does not certify a function-level implementation equality for all parameter vectors. |
| `D447-R07` | In the SW/BGS deposit-wedge section, say that the structural term check supports the sign/term convention only; full implementation correctness still depends on the broader parameter, observable, timing, and bank-block mapping. |
