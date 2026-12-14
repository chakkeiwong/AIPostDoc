# Canonical Notation Map: Borrow GK2013 By Default

Date: 2026-06-03

Micro-step:

```text
MS00D2_BGS_CANONICAL_GK2013_STUDY_COPY
```

Primary source:

```text
SRC-BGS-001 / GK2013_IJCB_QE123
```

## Authority Boundary

This is a learner notation map for the GK2013 study-copy layer. It condenses the accepted notation
contract into the symbols Chapter 1 should actually use. The full audit substrate remains
`source_grounded_notation_contract.md` and
`ms05_source_grounded_notation_contract_delta_2026_05_31.md`.

## Borrowing Rule

Chapter 1 should borrow GK2013's notation unless there is a reader-facing reason to deviate.
Deviations must be local and explained. BGS/YAML notation may be introduced only in the extension
bridge, not in the primary GK2013 model exposition.

## Core Notation Rows

| notation_group | canonical symbols | source_locations | accepted notation IDs | keep_or_bridge | learner note |
| --- | --- | --- | --- | --- | --- |
| household objects | `C_t,L_t,W_t,D^h_t,T_t,X_t,\Pi_t` | GK2013 eqs. (1)-(3) | `NOT-BGS-002`; `NOT-BGS-003`; `NOT-BGS-008`; `NOT-BGS-009`; `NOT-BGS-010`; `NOT-BGS-011`; `NOT-BGS-013` | `BORROWED_CANONICAL_NOTATION` | Be careful with `\Pi_t`: in this block it is household profits/dividends, not inflation. |
| preference parameters and marginal utility | `\beta,h,\chi,\varphi,u_{Ct}` | eqs. (1), (3), (4) | `NOT-BGS-004` to `NOT-BGS-007`; `NOT-BGS-014` | `BORROWED_CANONICAL_NOTATION` | The Chapter 1 explanation can state habit and labor disutility, then use only the SDF/labor FOC if space is tight. |
| safe pricing kernel | `\Lambda_{t,t+1},R_{t+1}` | eq. (4) | `NOT-BGS-015`; `NOT-BGS-012` | `BORROWED_CANONICAL_NOTATION` | Preserve timing: the safe gross return is one-period and dated `t+1` in the Euler equation. |
| private-security return | `R^k_{t+1},Z_{t+1},Q_t,\xi_{t+1},\delta` | eq. (5), eqs. (31)-(32) | `NOT-BGS-016`; `NOT-BGS-017`; `NOT-BGS-018`; `NOT-BGS-019`; `NOT-BGS-020` | `BORROWED_CANONICAL_NOTATION` | Explain that the private security is a claim on capital payoff and leftover capital value. |
| long-bond return | `R^b_{t+1},q_t,P_t` | eq. (6) | `NOT-BGS-021`; `NOT-BGS-023`; `NOT-BGS-022` | `BORROWED_CANONICAL_NOTATION` | Bond price `q_t` is distinct from private-security price `Q_t`. |
| individual bank stocks | `s_t,b_t,n_t,d_t` | eqs. (7)-(10) | `NOT-BGS-024`; `NOT-BGS-025`; `NOT-BGS-026`; `NOT-BGS-027` | `BORROWED_CANONICAL_NOTATION` | Lowercase means individual bank holdings/net worth/deposits. |
| banker value and agency friction | `V_t,\sigma,\theta,\Delta` | eqs. (9)-(10) | `NOT-BGS-028`; `NOT-BGS-029`; `NOT-BGS-030`; `NOT-BGS-031`; `NOT-BGS-D104` | `BORROWED_CANONICAL_NOTATION` | `\Delta` is relative divertibility of government bonds, not a generic difference operator. |
| bank SDF and multiplier | `\widetilde{\Lambda}_{t,t+1},\Omega_{t+1},\lambda_t` | eqs. (11)-(13), (16) | `NOT-BGS-032`; `NOT-BGS-033`; `NOT-BGS-034`; `NOT-BGS-D105` | `BORROWED_WITH_EXPLICIT_BRIDGE` | Use `\widetilde{\Lambda}` in TeX; the local text extraction garbles the tilde Lambda glyph. |
| spreads | `R^k_{t+1}-R_{t+1}`, `R^b_{t+1}-R_{t+1}` | eqs. (12)-(13), (22) | `NOT-BGS-035`; `NOT-BGS-D106` | `BORROWED_CANONICAL_NOTATION` | GK2013's footnote says its "excess return" means discounted return relative to frictionless value, not the finance risk premium alone. |
| adjusted leverage | `\phi_t` | eqs. (14)-(17) | `NOT-BGS-036` | `BORROWED_CANONICAL_NOTATION` | Distinguish leverage `\phi_t` from LSAP policy shares `\varphi^s_t,\varphi^b_t` or `\phi^s_t,\phi^b_t`. |
| aggregate bank and market stocks | `S^p_t,B^p_t,N_t,S_t,B_t` | eqs. (17)-(21), (24)-(25), (43)-(44) | `NOT-BGS-037` to `NOT-BGS-041`; `NOT-BGS-D107` | `BORROWED_CANONICAL_NOTATION` | Uppercase aggregates must not be mixed with lowercase individual-bank stocks. |
| central-bank purchases | `S^g_t,B^g_t,D^g_t` | eqs. (19)-(21), (41) | `NOT-BGS-042`; `NOT-BGS-043`; `NOT-BGS-044`; `NOT-BGS-D108` | `BORROWED_CANONICAL_NOTATION` | The central bank is not subject to the private banker incentive constraint in GK2013. |
| household direct holdings | `S^h_t,B^h_t,\kappa` | eqs. (23)-(25) | `NOT-BGS-048`; `NOT-BGS-049`; `NOT-BGS-050`; `NOT-BGS-D109` | `BORROWED_CANONICAL_NOTATION` | `\kappa` controls household arbitrage elasticity; it is central to avoiding overclaiming QE potency. |
| production and capital | `Y_t,A_t,K_t,\alpha,P^m_t,I_t` | eqs. (29)-(34), (42)-(43) | `NOT-BGS-052` to `NOT-BGS-058`; `NOT-BGS-D110` | `BORROWED_CANONICAL_NOTATION` | This is minimal GK closure, not the full SW empirical block. |
| retail and prices | `\epsilon,\gamma,P^*_t,P_t,\pi_t` | eqs. (35)-(37), (39)-(40) | `NOT-BGS-059` to `NOT-BGS-061`; `NOT-BGS-065`; `NOT-BGS-D111` | `BORROWED_CANONICAL_NOTATION` | If introducing inflation `\pi_t`, make clear it differs from profit/dividend `\Pi_t`. |
| government and conventional policy | `G,T_t,i_t,Y^*_t,R_t` | eqs. (38)-(40) | `NOT-BGS-062`; `NOT-BGS-011`; `NOT-BGS-064`; `NOT-BGS-066`; `NOT-BGS-012` | `BORROWED_CANONICAL_NOTATION` | Keep Taylor/Fisher equations as the conventional baseline before LSAP policy. |
| LSAP policy shares | `\varphi^s_t,\varphi^b_t` or bridge notation `\phi^s_t,\phi^b_t` | eq. (41), source extract lines 1460-1475 | `NOT-BGS-067`; `NOT-BGS-068` | `BORROWED_WITH_EXPLICIT_BRIDGE` | Source/extract appears inconsistent for the bond-purchase share; downstream should use distinct private-security and bond shares and log the correction. |
| resource costs and market clearing | `\Phi_t,S_t=I_t+(1-\delta)K_t,B_t=\bar B` | eqs. (42)-(44) | `NOT-BGS-069`; `NOT-BGS-037`; `NOT-BGS-039`; `NOT-BGS-103` | `BORROWED_CANONICAL_NOTATION` | These are closure equations; they should not displace the bank/QE mechanism. |

## Ambiguity Controls For Chapter 1

| token | required handling |
| --- | --- |
| `\Pi_t` vs `\pi_t` | Use `\Pi_t` for profits/dividends in the household budget and `\pi_t` for inflation in policy/pricing. |
| `Q_t` vs `q_t` | Use uppercase `Q_t` for private-security/Tobin's-Q price and lowercase `q_t` for long-bond price. |
| `S_t,s_t` and `B_t,b_t` | Lowercase is individual bank, uppercase is aggregate. Superscripts `p,h,g` identify private intermediaries, households, and government/central bank. |
| `\phi_t` vs policy purchase shares | `\phi_t` is bank adjusted leverage. Purchase shares should use a visually distinct notation, preferably `\varphi^s_t,\varphi^b_t` in Chapter 1 if the source typo is discussed. |
| `\Lambda` vs `\widetilde{\Lambda}` | Household SDF prices the safe benchmark; augmented bank SDF includes the marginal value of bank net worth. |
| `\Delta` | Relative government-bond divertibility/potency factor. Do not use as a generic difference. |
| BGS YAML variables | Introduce only after the canonical model, as extension/static alignment notation. |

## Chapter 1 Notation Verdict

```text
canonical_notation_borrowed_by_default_ready_for_review
```

Non-claim:

```text
notation_map_is_not_reader_facing_chapter_acceptance
```
