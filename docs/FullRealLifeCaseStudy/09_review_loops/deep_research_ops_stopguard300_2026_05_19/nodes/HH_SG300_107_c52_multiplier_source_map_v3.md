# HH-SG300-107: C.52 Multiplier Source Map V3

Date: 2026-05-20
Operation id: `OP-107`
Selected node: `CH-HH-C52-MULTIPLIER-DERIVATION-03`
Primary node: `HH-SG300-C52`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

What source objects still control the C.52 multiplier derivation?

## Source Map

- C.1: primitive utility with external habit and labor disutility.
- C.2: budget constraint with deposits, wages, capital claims, bonds, taxes, and profits.
- C.3: Euler/SDF equation for deposits.
- C.4: efficient wage/MRS equation.
- C.52: linearized consumption Euler with habit, labor-gap, and real-rate wedge terms.
- YAML C.52: implementation witness using `h/gamma`, labor coefficient `c_2`, and `sig_c`.

## Claim Delta

The household branch now has an updated source map after C.57 has been locally parked. The remaining
frontier is not C.57's source sign; it is the full multiplier/labor normalization bridge from C.1-C.4
to C.52.
