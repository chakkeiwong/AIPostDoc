# REAL-SG300-036: C.11 Capital Producer Source Packet

Date: 2026-05-19
Operation id: `OP-036`
Selected node: `REAL-C58-PRIMITIVE-OBJ-01`
Primary node: `REAL-SG300-C58`
Target chapter: Real side
Review target: `chapter_package`

## Research Question

What source object precedes the C.58 investment FOC?

## Source Witness

The paper states the capital law and adjustment-cost object:

```text
K_t = (1-delta)K_{t-1} + v_{i,t}(1 - S(I_t/I_{t-1})) I_t.
```

Source lines:

```text
/tmp/dynaremcp_qe_bgs_layout.txt:1798-1818
```

The same source says that in steady state:

```text
S = 0, S' = 0, S'' > 0.
```

## Claim Delta

The investment primitive object is now explicitly witnessed in Stopguard300. The derivative from
this object to C.58 is still unproved.
