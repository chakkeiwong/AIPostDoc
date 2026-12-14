# Perturbation-Extended Critical Survey Final Author Review

Date: 2026-07-31

Status: `PERTURBATION_EXTENDED_CRITICAL_SURVEY_HUMAN_READER_PENDING`

## Result

The critical Maliar--Maliar--Winant survey now contains a self-contained
perturbation Part and a literature-derived research proposal for using broader
local perturbation information in neural-solver training. The final report is
56 pages. It was read continuously in document order after compilation, and
the two defects found during that read were repaired and visually regressed.

The scientific verdict is direct. Raising perturbation order adds local
derivative information but does not enlarge the domain on which a finite Taylor
policy is warranted. Pruning controls recursive order contamination; it does
not repair off-center truncation error. Stable or transformed bases, risky
centers, deterministic paths, extended perturbation, regime-specific solutions,
distributional directions, and Taylor projection repair different failures.
None establishes that their union is a global solution.

The most defensible untested training design is therefore a reason-gated atlas
of local perturbation charts, each with a neural equilibrium-residual
correction, plus a free neural branch where no chart is admissible. Chart
admission must use distance, coefficient conditioning, feasibility, regime or
path consistency, remainder evidence, and fresh equilibrium residuals. Teacher
agreement cannot admit or promote a chart. This is a falsifiable synthesis, not
a theorem, implementation result, or global-accuracy claim.

## Reader-Comprehension Ledger

| Question | Author-review result | Remaining boundary |
| --- | --- | --- |
| Does the reader learn perturbation before it is used as a comparator? | Yes. Pages 13--24 move from the local expansion through risk, higher order, pruning, bases, centers, paths, regimes, high dimension, and Taylor projection. | A prepared human reader must still reconstruct the chain without the source papers. |
| Does each extension answer a diagnosed limitation? | Yes. The Part distinguishes coefficient accuracy, simulation stability, and broad-domain equilibrium accuracy, then assigns each method to one of those failures. | Author judgment cannot establish human comprehension. |
| Is the transition back to Maliar motivated? | Yes. Page 25 reframes the comparison as different combinations of local structure, state coverage, equilibrium enforcement, and independent validation. | PI whole-report verdict remains pending. |
| Does the conclusion answer the opening question? | Yes. Pages 50--52 give an ordered, falsifiable research program and explicitly reject a global-solution inference. | R1 remains in progress until a positive human-reader verdict. |

Ordered normal-resolution reading covered pages 1--56 in segments no longer
than six pages. The final candidate was reread at the two changed locations:
page 20 for Taylor projection and pages 34--35 for the Part transition.

## Mathematical-Integrity Ledger

| Object | Verdict | Basis and limit |
| --- | --- | --- |
| First-order certainty equivalence | `correct` within the stated regular SGU perturbation setting | The shock-scale derivatives of the policy constant vanish at first order under the source conditions; this does not say uncertainty has no realized first-order effect through states. |
| Second-order risk correction | `correct` within the stated normalization | Curvature and shock-scale terms shift the constant while state slopes and curvatures through second order retain the SGU structure stated in the source. |
| Pruning | `correct` | The text describes order-consistent recursion and separates stability/moments from Taylor accuracy. |
| Taylor projection equation (24) | `correct` after typography repair | Residual derivatives through order `q` vanish at one selected center; the text states that one such solve remains local. |
| Gated perturbation atlas | `heuristic only` | It is derived by synthesis across literatures. No inspected source proves convergence, superiority, or global accuracy. |
| Existing `dsge_hmc` pathwise comparator | `not implemented in the inspected baseline` | Chapter-level mathematics exists, but repository-wide code/test inspection found no executable pathwise perturbation solver. |

No MathDevMCP full-document pass was used as a substitute for source reading or
equation exposition. The decisive equations were checked against the captured
technical texts and the code-to-literature matrix.

## Source-Fidelity Ledger

| Evidence class | Result | Boundary |
| --- | --- | --- |
| Central full texts | SGU; pruning; stable/transformed perturbation; risky steady state; deterministic-path perturbation; Taylor projection; extended perturbation; OccBin; and heterogeneous-agent perturbation were technically inspected. | Each claim remains limited to the inspected version and stated model/assumptions. |
| Access-limited neighbors | Fernandez-Villaverde--Rubio-Ramirez, Levintal fifth order, Reiter, Bayer--Luetticke, Foerster et al., and Chen--Fowler are used only for identity or bounded scope. | No theorem, detailed algorithm, or ranking rests on metadata-only evidence. |
| Extended perturbation | Corrected to a nonlinear certainty-equivalent extended-path component plus a locally perturbed stochastic correction. | In the ZLB application the authors first introduce a smooth nonlinear Taylor rule, so the solved model is explicitly modified. |
| Search coverage | Three ResearchAssistant campaigns contain 93 requests, 994 provider rows, and 654 within-campaign unique records. False-positive families have explicit relevance dispositions. | Provider caps, HTTP 429, and the failed semi-global campaign are access evidence, not literature-absence evidence. |
| File identity | The valid Andreasen--Kronborg PDF is 531,857 bytes with SHA-256 `1b1e6b0014fb3ab05541697a27993ea7da4ff509d8b106c2173b15b4ad426628`. | A 5,501-byte HTML error page with a `.pdf` suffix is rejected. |

## Typography And Rendering Ledger

| Check | Result |
| --- | --- |
| Build | `latexmk -pdf -interaction=nonstopmode -halt-on-error` passed. |
| Pagination | 56 letter-size pages, 587,959 bytes. |
| References | No undefined citations or cross-references. |
| Boxes | No overfull boxes. Six underfull warnings remain in the two compact comparison tables; rendered text is legible. |
| Equation (24) | Missing backslashes before `\quad` were repaired; page 20 visually passes. |
| Section 26 callout | The takeaway no longer leaves one orphaned line on page 35; pages 34--35 visually pass. |
| Full rendered read | Pages 1--56 inspected in order at normal resolution. No clipping, overlapping content, or broken navigation was found. |

## Process-Inventory Boundary

The regenerated structural inventories bind the exact final hashes and report
56 pages, 95 units, 58 displayed equations, and 154 hierarchy nodes. Their
`claim_scope` is `not_reviewed`; they are inventories, not readability or
mathematical certification. The hierarchy tool incorrectly maps many sections
from nested input files to page 56. Its later page ranges must not be used as
continuous-reading or section-location evidence. The ordered rendered-page read
above is the review evidence.

## Run Manifest

| Field | Value |
| --- | --- |
| Repository commit inspected | `362344505461a4b2dbbceef85de23f1da0b0c5a8` |
| `dsge_hmc` baseline inspected | `4da47bb027d6b019d607b4c2f40af8ff8aef3d36` |
| TeX path | `10_synthesis/maliar_method_critical_literature_survey_2026_07_30.tex` |
| TeX SHA-256 | `aeb3260415300c7b362b6bff13e903931556d7a37d557d0d37694cf91227770f` |
| Perturbation Part SHA-256 | `532afcd1579ed3d5ada847e35e862642a9cebaf95f33507f3fea8275b78260cf` |
| PDF SHA-256 | `76c18dab99c60a915f5eb72b92afad3d919d89a244671d559382a96b3068db43` |
| Bibliography SHA-256 | `498eaff7c9ef9683157bfc895438a4c48ddc6e12fa7f2a267d204f1106ba0da5` |
| Environment | CPU-only document build; no TensorFlow, solver, GPU, training, likelihood, or HMC execution |
| Data version and seeds | N/A: literature and document execution only |
| Plan | `docs/plans/maliar_critical_survey_perturbation_extension_2026_07_31.md` |
| Result | this file |

## Decision

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Close author execution and present the 56-page survey for human reading | The perturbation literature is taught before comparison; the exact code baseline and untested frontier are separated; the proposal has comparators, criteria, vetoes, and falsifiers | No literature-plan veto fired; no-build and human-acceptance boundaries remain active | Whether a prepared human reader can reconstruct the full argument without opening the source papers | Obtain the PI/prepared-reader whole-report verdict on this exact PDF | Global solution, solver superiority, implementation readiness, downstream statistical validity, publication readiness, or R1 completion |

Final state: `PERTURBATION_EXTENDED_CRITICAL_SURVEY_HUMAN_READER_PENDING`.
