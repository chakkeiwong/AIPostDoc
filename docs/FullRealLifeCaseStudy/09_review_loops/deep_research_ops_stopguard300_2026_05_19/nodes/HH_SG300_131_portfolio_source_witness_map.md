# HH-SG300-131: Household Portfolio Source Witness Map

Selected node: `CH-HH-PORTFOLIO-FOC-TIMING-02`
Primary node: `HH-SG300-PORTFOLIO`
Operation type: `source_witness_operation`
Target chapter: Household block
Review target: `chapter_package`

## Research Question

Which local witnesses govern the household capital/bond portfolio FOCs C.55 and C.56?

## Witness Map

| Witness | Content | Claim role |
| --- | --- | --- |
| `/tmp/dynaremcp_qe_bgs_layout.txt:1695-1707` | household deposits, long-term bonds, capital assets, and portfolio adjustment-cost description | primitive asset-choice source |
| `/tmp/dynaremcp_qe_bgs_layout.txt:1708-1725` | real budget constraint C.2 and deposit Euler C.3 opening | household budget/discount source |
| `/tmp/dynaremcp_qe_bgs_layout.txt:2244-2251` | rendered C.55/C.56 no-arbitrage conditions | target portfolio FOCs |
| `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml:33-35` | YAML `pac*KH*kh` and `pac*BH*bh` portfolio equations | implementation witness |

## Source Reading

The rendered text and YAML agree on a local no-arbitrage shape:

```text
portfolio stock deviation = scaled expected excess return over deposits.
```

The YAML equations are:

```text
pac*KH*kh = (RK/R)*(rk(+1)-rd)
pac*BH*bh = (RB/R)*(rb(+1)-rd)
```

## Chapter Delta

The household portfolio frontier now has a source map separate from C.52 and C.57. This makes the
household chapter less dependent on the C.57 normalization fork and gives a clean asset-choice child
node.
