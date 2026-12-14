# Maliar Linear-Narrative Opening: Author Review

Date: 2026-07-31

Status: `BOUNDED_OPENING_PILOT_HUMAN_READER_PENDING`

## Result

The eight-page opening replaces the former method-taxonomy introduction with
one continuous economic argument. A borrowing-constrained household first
reveals why the solution is a function, why expectations create a functional
fixed point, and why the borrowing limit creates two regimes. A controlled
move to the stochastic growth model then supplies the smooth interior steady
state required to teach perturbation. First order, second order, Taylor
geometry, and pruning enter only after the household has created their need.
The argument returns to the borrowing limit before asking what a neural network
should learn.

This is a bounded writing test. It does not replace the full 56-page scientific
baseline and cannot establish whole-survey readability. The updated writing
skill requires human feedback on this unit before expansion.

## Reader Comprehension

Author review finds a reconstructible chain:

```text
repeated saving decision
-> policy function rather than one number
-> Euler expectation and borrowing regimes
-> need for a smooth local approximation
-> first-order slopes and certainty equivalence
-> second-order curvature and risk displacement
-> local derivative information can fail off center
-> pruning repairs recursive order accounting
-> the borrowing kink still defeats one smooth chart
-> neural correction receives a precise economic role
```

The figures do distinct work. The timing loop fixes the source model's event
order. The square-root plot makes local derivative matching visible without
economic notation. The cash--consumption plot shows that the borrowing boundary
is part of the feasible set rather than an outlying observation.

One reader-path defect was found and repaired. The local-geometry figure had
floated between the sentence introducing a scalar transition and the displayed
transition itself, leaving the word `transition` at the top of the next page.
The figure now completes the local-accuracy argument before the pruning section
begins. Pages 4--6 were rendered and reread after the repair.

Human judgment remains necessary. In particular, the author cannot decide
whether the temporary move from the source household to the stochastic growth
laboratory feels illuminating or distracting to the target reader.

## Mathematical Integrity

| Item | Verdict | Basis and remaining limit |
| --- | --- | --- |
| Source household timing, Euler equation, and complementarity | `correct` | Follows the published consumption--saving transition and source-study notes. The opening does not yet derive Maliar's Fischer--Burmeister normalization. |
| Growth-model steady state | `correct` | The Euler condition and resource equation follow from log utility, Cobb--Douglas production, depreciation, and zero shock scale. This model is explicitly introduced as a smooth teaching laboratory, not as the source experiment. |
| First-order certainty equivalence | `correct` under the stated regular SGU conditions | The shock-scale derivative is zero; realized shocks still affect consumption through the state. |
| Second-order policy | `correct` in the stated SGU normalization | The display includes Taylor one-half factors, state curvature, and the leading volatility constant. Cross shock-scale terms that vanish in the source construction are omitted from the displayed rule. |
| Square-root Taylor example | `correct` | At `d=6`, `sqrt(7)` is approximately 2.65 while the second-order Taylor polynomial is -0.5. It illustrates local geometry, not an economic estimate. |
| Pruned recursion | `correct` as a schematic second-order representation | It teaches order separation. The constant `c sigma^2` is generic and is not a calibrated coefficient. |
| Neural correction `g=P+Delta` | `heuristic only` | It motivates the next literature question. No convergence or broad-domain accuracy result is asserted. |

## Source Fidelity

The source household is attributed to Maliar, Maliar, and Winant. The switch to
the growth model is declared before any perturbation derivation, with the reason
for the switch and the feature that carries over. Perturbation claims are
anchored in Schmitt--Grohe and Uribe; pruning is anchored in Kim et al. and
Andreasen et al.; the later alternatives are stated at the level supported by
the captured full texts or explicit access boundaries.

The pilot does not yet contain the two source-level findings about exact
Fischer--Burmeister differentiability and the omitted gross return in the
paper's displayed Bellman ratio. Those findings remain preserved in the frozen
full-content baseline and are obligations for later units. Their absence from
this bounded opening is staging, not deletion.

## Typography And Rendering

| Check | Result |
| --- | --- |
| Build | `latexmk -pdf -interaction=nonstopmode -halt-on-error` passed. |
| Pages inspected | All eight pages at 144 DPI in document order; pages 4--6 reread after repair. |
| References and citations | No undefined or multiply defined entries. |
| Box warnings | No overfull or underfull boxes. |
| Visuals | Three figures are legible, labeled without relying on color, and interpreted in adjacent prose. |
| Page composition | No clipping, orphaned sentence fragment, overlapping labels, or broken transition remains. |

The first attempted build used `mathpazo`, but the local TinyTeX installation
lacked the required Palatino font metrics. The manuscript uses installed Latin
Modern instead. No package installation was performed.

## Final Binding

- TeX:
  `10_synthesis/maliar_linear_narrative_opening_2026_07_31.tex`
- TeX SHA-256:
  `dd7c2801af19dc35e253c0abe1c448bb0711b35d0fcd7ae18b595fe9c1587302`
- PDF:
  `10_synthesis/maliar_linear_narrative_opening_2026_07_31.pdf`
- PDF SHA-256:
  `87c490aea2da95109c6b82b20faf296fecefec7fd1fc0bec697fd036b4a08d36`
- Bibliography SHA-256:
  `498eaff7c9ef9683157bfc895438a4c48ddc6e12fa7f2a267d204f1106ba0da5`
- failed full-content baseline PDF SHA-256:
  `76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43`

## Human Questions

After reading only the eight-page opening, a prepared reader should answer:

1. Why is the household's solution a function rather than one number?
2. What two regimes are encoded by the saving slack and Euler gap?
3. Why does the exposition move temporarily to a stochastic growth model?
4. What does first order capture, and what precise uncertainty effect does it
   omit?
5. What new information enters at second order?
6. Why can a Taylor polynomial match local derivatives and still violate an
   economic restriction farther away?
7. What products does naive recursive simulation manufacture, and how does
   pruning prevent them?
8. Why does pruning not solve the borrowing-limit kink?
9. What economic information would a perturbation term supply to a neural
   correction, and when should that term be withheld?
10. Does the switch to the smooth growth laboratory help the explanation, or
    does it break the continuity of the household story?

Full-survey expansion should proceed only after the human reader answers these
questions and identifies any interruption point in this exact PDF.
