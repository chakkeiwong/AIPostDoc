# BEA Input-Output Methods: PI Technical Reading

Date read: 2026-07-16

Source unit: `BEA-IO-METHODS`

Technical source:

- Karen J. Horowitz and Mark A. Planting, *Concepts and Methods of the U.S.
  Input-Output Accounts*, September 2006, updated April 2009.
- Local PDF:
  `03_code_and_replication_sources/bea_concepts_and_methods_us_input_output_accounts_2006.pdf`
- SHA-256:
  `286177fae66d45e1f2de575631e39690409b1f76f5b23d4d753dd2522f73c5b3`

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which make/use, valuation, redefinition, classification, and requirements objects can a later industry-response design legitimately use? |
| Baseline | The official make and use accounting system itself, not a square industry network inferred without documenting its transformation. |
| Primary criterion | The source must distinguish accounting identities from estimated transactions and analytical assumptions, and it must map each matrix orientation to its economic object. |
| Vetoes | Treating commodities as industries; purchasers' values as producers' values; requirements coefficients as causal fiscal multipliers; balanced cells as all directly observed; a 1997 benchmark method as a current-vintage table; or a symmetric inverse as assumption-free data. |
| Explanatory only | Table count, matrix size, gross-output linkage magnitude, and whether BEA calls an object a model. |
| Not concluded | Current network calibration, structural production elasticity, causal propagation, shock incidence, a DSGE benchmark, or suitability of any unselected BEA table vintage. |
| Artifact | This note, updated equation and assumption ledgers, durable official-access record, and the canonical LaTeX/PDF dossier. |

## Source And Vintage Boundary

The handbook is an official BEA concepts source and remains the file linked from
BEA's methodology page. It is 266 pages and was updated in April 2009. The
preface states that the descriptions are primarily based on the 1997 benchmark
accounts and do not provide detailed database-operation methods. The current BEA
data page states that Supply-Use, Make-Use-Import before redefinitions, and Total
and Domestic Requirements tables have migrated to the Input-Output Interactive
Data Application.

The stable accounting definitions and printed matrix derivation are therefore
usable. The handbook does not select or validate a current table vintage, current
classification concordance, current balancing procedure, or current price basis.
No BEA data table was downloaded, transformed, or calibrated for this unit.

## Accounting Objects

The core accounts contain separate make and use tables.

- The make matrix `V` is industry by commodity. Rows show all commodities
  produced by an industry; columns show all industries producing a commodity.
- The intermediate use matrix `U` is commodity by industry. Rows show the use
  of a commodity by industries; columns show the commodity inputs purchased by
  an industry.
- Industry output is the row sum of the make table and the column sum of the use
  table including value added.
- Commodity output is the column sum of the make table and the row sum of the
  use table including final uses.
- Value added is industry gross output less intermediate inputs. Its economy-wide
  sum equals GDP, while gross output double-counts intermediate production.

These orientations are not cosmetic. A user-by-supplier model matrix must state
which table it starts from, whether rows are commodities or industries, and every
transpose or transformation applied.

## Classification And Secondary Production

An industry is a group of establishments with similar production processes. A
commodity is a group of similar products. An establishment is assigned to an
industry by its primary activity, while its secondary products remain visible in
the make table.

The standard tables are close to NAICS and preserve comparability with other
industry statistics. The supplementary tables move selected secondary output to
the industry where the product is primary. Three treatments matter:

- reclassification changes commodity classification but not industry output;
- redefinition moves secondary output across industries and changes industry
  output but not commodity output;
- reallocation moves the associated intermediate inputs and value added.

Redefinition decisions use judgments about whether production recipes differ.
Reallocations usually borrow the receiving primary industry's input pattern. The
supplementary tables are therefore a more homogeneous analytical construction,
not a raw establishment-classification table. A later model must choose between
standard and supplementary objects according to its estimand rather than mixing
them.

## Valuation Contract

The handbook distinguishes basic, producers', and purchasers' values.

- Producers' value is the price received by the producer and equals basic value
  plus commodity taxes under the handbook's U.S. convention.
- Purchasers' value is the price paid by the user and equals producers' value plus
  transportation costs and wholesale/retail margins.
- Reported seller and purchaser data often arrive on different bases, so BEA
  estimates taxes, transport, and margins to place transactions on the required
  bases.

Using purchasers' values as if every margin were a material input overstates
production linkages and mislocates trade and transportation services. Conversely,
removing margins without preserving the trade/transport commodities loses real
output. Every later exposure matrix must name its valuation basis.

## What Is Observed, Allocated, And Balanced

Economic Census and other source data provide important output, material, and
expense controls, but not every detailed transaction. The manual describes item-
flow allocations, industry-input judgments, prorates, related-industry proxy
structures, prior-benchmark distributions, commodity-flow methods, redefinitions,
and reallocations. Source coverage varies substantially across sectors.

The initial estimates almost never balance. Final uses and named value-added
components are reconciled first; remaining unallocated commodity output is then
assigned to intermediate industries through analyst review and balancing
transactions. Balancing enforces the commodity-row and industry-column
identities. It does not make each resulting cell a direct observation or causal
coefficient. Published aggregation also reflects data quality, practical table
size, historical comparability, and homogeneity judgments.

## Direct And Total Requirements

Let:

- `g` be the industry-output vector;
- `q` be the commodity-output vector;
- `U` be the commodity-by-industry intermediate-use matrix;
- `V` be the industry-by-commodity make matrix;
- `B` be commodity inputs per dollar of industry output;
- `D` be industry market shares in commodity production;
- `p` be scrap output as a share of industry output;
- `W` be the scrap-adjusted industry-by-commodity transformation matrix;
- `e` be commodity final demand.

The source defines

```text
B = U diag(g)^(-1)
D = V diag(q)^(-1)
W = (I - diag(p))^(-1) D
```

and derives

```text
q = (I - BW)^(-1) e
g = W (I - BW)^(-1) e.
```

The three total-requirements matrices are:

```text
commodity by commodity: (I - BW)^(-1)
industry by commodity:  W (I - BW)^(-1)
industry by industry:   (I - WB)^(-1)
```

The transformation is not assumption-free. The supplementary tables first use
an approximation to the commodity-technology assumption for redefinitions, then
the inverse uses an industry-technology assumption for remaining secondary
products. BEA explicitly avoids publishing symmetric dollar tables because that
would imply direct statistical observations that it does not possess.

## Analytical Assumptions And Import Boundary

The Leontief requirements model assumes homogeneous production units,
proportional inputs per unit of gross output, stable coefficients, no substitution,
no capacity response, and final demand determined outside the open model. It is a
short-run gross-output accounting exercise. It is not a DSGE equilibrium, a
structural production function, or a causal impulse response.

Total requirements include domestic and imported inputs. Domestic requirements
subtract an import matrix before inversion. The handbook states that industry and
final-use destinations of imports are unavailable and allocates each item's imports
in the same proportion across uses. Domestic propagation therefore inherits a
strong fixed-import-share assumption. Employment and income requirements add
constant employee- or income-per-dollar ratios; type-II requirements additionally
endogenize household income and consumption. These variants are new analytical
closures, not alternate measurements of the same object.

In April 2009 BEA replaced the word "multiplier" with "requirement" precisely to
prevent confusion. Requirements are gross-output coefficients and differ from
macroeconomic fiscal multipliers for GDP. Nekarda--Ramey's use of total
requirements to construct federal-demand exposure is therefore a shift-share
measurement input, not a structural fiscal multiplier.

## Mapping To The Industry-DSGE Mission

The handbook closes the L2 measurement-contract gap. Any future industry model
or empirical design must freeze:

- industry versus commodity outcomes and shocks;
- standard/before-redefinition versus supplementary/after-redefinition tables;
- make/use orientation and every transpose;
- gross output versus value added/GDP;
- total versus domestic requirements;
- basic, producers', or purchasers' valuation;
- benchmark/table vintage and classification concordance;
- treatment of secondary products, margins, imports, scrap, and aggregation;
- which cells are source-driven versus allocated or balanced.

The source does not select a current data vintage or a research question. Its main
scientific contribution is to veto false equivalences that would otherwise make a
later model-data comparison uninterpretable.

## Default And Assumption Audit

| Choice | Provenance | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- |
| establishment-based NAICS industry | handbook ch. 4 | enterprise/commodity response is mislabeled industry response | write unit and concordance explicitly | accounting definition |
| supplementary tables for requirements | handbook chs. 1, 4, 9, 12 | redefined analytical industry is compared with standard industry data | compare pre/post-redefinition output | source analytical convention |
| producers' valuation | handbook chs. 6, 8 | margins and transport are counted in wrong supplier cell | reconcile producers' and purchasers' bridges | required choice, not default |
| industry-technology transformation | handbook ch. 12 | secondary-product inputs are assigned incorrectly | compare commodity-technology sensitivity | analytical assumption |
| fixed coefficients/proportionality | handbook chs. 1, 12 | price, substitution, capacity, and state responses are called propagation | embed as nested static comparator only | strong model assumption |
| proportional import allocation | handbook ch. 12 | domestic network exposure is mismeasured by industry | compare import matrix or alternate import-use evidence | strong data limitation |
| balanced transaction cells | handbook chs. 6, 11 | constructed cells are treated as direct observations | retain source/allocation/balance provenance | accounting estimate |
| 1997 benchmark detail | handbook preface | obsolete classification and network are calibrated | select and hash a current BEA release later | historical methods baseline |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| make/use tables establish a valid accounting measurement spine | matrix orientation, output identities, valuation, and classifications are explicit | accepted for definitions | current-vintage implementation details | use as the L3 measurement contract | structural propagation |
| a use-table coefficient is a causal input elasticity | coefficient is expenditure per dollar of gross output | rejected | price and substitution behavior | keep as accounting/calibration object only | production function estimate |
| total requirements are fiscal multipliers | source explicitly changes terminology and distinguishes gross output from GDP | rejected | none for the conceptual distinction | label all requirements precisely | GDP multiplier or welfare effect |
| a symmetric network is directly observed | make/use tables require secondary-product and technology transformations | rejected | sensitivity to technology assumption | require transformation provenance | unique industry network |
| balanced cells are all measured transactions | handbook documents allocations and balancing records | rejected | cell-level source flags in current data | preserve construction uncertainty | fabricated or invalid accounts |
| source unit complete for L2 | all twelve chapters, glossary, equations, and current official access surfaces inspected | accepted with vintage boundary | current table selection deferred by no-build gate | close L2 and begin integrated L3 synthesis | selected data vintage, calibration, or benchmark |

## Post-Reading Red Team

The easiest overclaim is to present an official BEA inverse as a directly observed
causal network. Official status establishes the accounting framework and source
provenance, not the behavioral assumptions used to turn rectangular make/use
tables into a symmetric inverse. The industry-technology transformation,
proportionality, import allocation, and stable-coefficient assumptions remain
analytical choices.

A second risk is false precision. Balancing is essential for coherent accounts,
but some detailed transactions use incomplete source data, prior structures,
prorates, and analyst judgment. A model can legitimately use those estimates if
it preserves their construction status and tests aggregation/vintage sensitivity;
it cannot call every cell independently observed.

The measurement conclusion would be overturned only if a later official method
changes the relevant definitions or current data documentation reveals a different
table construction. It would not be overturned by a model fitting a single BEA
matrix. The correct L2 state is
`bea_measurement_contract_complete_current_vintage_unselected_no_build`.
