from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from textwrap import dedent


ROOT = Path(__file__).resolve().parent
OUT = ROOT / "ai_postdoc_industrial_design_thesis_level_2026_05_22.tex"


@dataclass(frozen=True)
class Chapter:
    number: int
    title: str
    part: str
    objective: str
    packets: tuple[str, ...]
    artifacts: tuple[str, ...]
    mechanism: str
    scenarios: tuple[str, ...]
    failure_theme: str
    tradeoff: str
    enforcement: str
    claim_boundary: str


CHAPTERS: tuple[Chapter, ...] = (
    Chapter(
        1,
        "Product Objective And Reader Contract",
        "Problem, Evidence, And Failure Theory",
        "define the real industrial-design target and prevent a PDF, review record, or checklist from standing in for reader-facing substance",
        ("PDP-01", "PDP-20", "PDP-23"),
        ("ART-001", "ART-003", "ART-005", "ART-008", "ART-009", "ART-010"),
        "objective-output contract for the monograph itself, with fake-progress modes and review-target boundaries",
        (
            "A user asks for a better industrial design; the contract rejects a mere rebuilt PDF and requires corpus-grounded monograph substance.",
            "A future agent tries to cite Phase 1 acceptance as thesis progress; the reader contract routes it to proposed integration only.",
            "A reviewer accepts a design slice; the contract records slice scope and blocks stronger target transfer.",
        ),
        "local completion repeatedly looked responsible while missing the target class",
        "a strict reader contract adds overhead but prevents expensive target drift",
        "Phase 6 objective-delta audit compares the final body against this contract",
        "the chapter defines the target but does not certify the target has been met",
    ),
    Chapter(
        2,
        "The BGS Full Real-Life Case As Product Evidence",
        "Problem, Evidence, And Failure Theory",
        "explain how the case study supplies product evidence without becoming a claim that the BGS model was solved",
        ("PDP-06", "PDP-07", "PDP-12"),
        ("ART-004", "ART-006", "ART-007", "ART-098", "ART-100", "ART-101"),
        "evidence-role map separating paper, YAML, MATLAB, CSV, review, dossier, and branch witnesses",
        (
            "The agent receives paper/YAML disagreement and creates witness packets rather than choosing the convenient source.",
            "A final pilot report says governance improved but thesis-grade research failed; the case is used as design evidence only.",
            "A data script has transform clues but no runtime parity; the evidence map blocks production data claims.",
        ),
        "source witnesses were often used as authority rather than typed evidence",
        "using the case as product evidence preserves lessons while avoiding unsupported scientific claims",
        "source witness packets and claim registry entries are required for later chapter claims",
        "case evidence motivates design mechanisms but does not prove BGS correctness",
    ),
    Chapter(
        3,
        "Failure Taxonomy Of AI-PostDoc Behavior",
        "Problem, Evidence, And Failure Theory",
        "convert the process failure ledger into behavior classes the product must prevent",
        ("PDP-04", "PDP-22", "PDP-24"),
        ("ART-001", "ART-002", "ART-003", "ART-025", "ART-037", "ART-044", "ART-082"),
        "failure taxonomy linking each behavior class to a rule, veto, replay fixture, or audit",
        (
            "Local completion creates a blocked dossier; the taxonomy routes it to blocked-docket success rather than thesis progress.",
            "Uncertainty about notation becomes a hypothesis frontier instead of a supervisor question.",
            "A failed gate with known repair creates continuation work rather than an honest final answer.",
        ),
        "descriptive lessons stayed descriptive unless turned into control consequences",
        "taxonomy work can be bureaucratic, but behavior-changing rules are the only durable learning",
        "failure-to-design translation audit requires at least sixty operational translations",
        "failure labels do not certify that failures are repaired",
    ),
    Chapter(
        4,
        "Why Governance Succeeded While Substance Failed",
        "Problem, Evidence, And Failure Theory",
        "explain the accepted-medium-brief failure and why governance artifacts can still miss the real goal",
        ("PDP-20", "PDP-21", "PDP-24"),
        ("ART-005", "ART-008", "ART-009", "ART-010", "ART-036", "ART-043", "ART-178"),
        "target-class failure model with local and global claim-boundary checks",
        (
            "The 36-page design brief passes a chapter-element audit but fails thesis-level floors.",
            "A chapter has a global non-claim but locally calls a diagnostic branch implementation-ready; the local audit vetoes it.",
            "A reviewer accepts blocked-dossier assembly; the review router prevents promotion to monograph readiness.",
        ),
        "honest process evidence became a substitute for reader-facing substance",
        "stronger gates may feel blunt, but the weak gate already failed in the real checkpoint",
        "Phase 2 replay gate and Phase 6 claim-boundary audit must both pass",
        "governance success is not thesis, scientific, or production success",
    ),
    Chapter(
        5,
        "Objective-Output Contract And Decision Kernel",
        "AI-PostDoc Control Law",
        "specify the first control surface that blocks impulsive artifact production",
        ("PDP-01", "PDP-02"),
        ("ART-001", "ART-008", "ART-009", "ART-024", "ART-065", "ART-073", "ART-074"),
        "objective-output contract plus game-tree branch scoring for serious tasks",
        (
            "A rewrite request triggers comparison of chapter-slice-first, full-draft-now, and companion-document paths.",
            "A validator-first branch is pruned because it could encode the wrong shallow standard.",
            "A clear blocker is rejected when it merely says the task is hard.",
        ),
        "linear plans pretended to be game trees and selected the first visible action",
        "planning overhead is justified only for serious tasks and must hand off to persistence",
        "Decision Kernel validation records candidate actions, branch scores, pruned branches, and stop conditions",
        "a valid plan admits execution but does not certify output quality",
    ),
    Chapter(
        6,
        "Clear Blockers, Stop Certificates, And Execution Persistence",
        "AI-PostDoc Control Law",
        "specify when the agent may stop and when it must continue",
        ("PDP-03", "PDP-04", "PDP-22"),
        ("ART-034", "ART-044", "ART-064", "ART-088", "ART-095", "ART-189"),
        "frontier queue, budget contract, true-blocker taxonomy, and stop-certificate validator",
        (
            "After a 22-row ledger tranche, budget and safe frontier remain, so the validator blocks stopping.",
            "A review API is unavailable but packet drafting is independent safe work, so execution continues.",
            "A missing source artifact blocks a specific derivation only after alternatives are checked.",
        ),
        "honest partial progress became a stopping point despite remaining safe work",
        "persistence can continue a flawed plan, so false-progress evidence remains a true blocker",
        "Execution Persistence Kernel validates stop certificates and invalid stop reasons",
        "continuation discipline does not prove the final artifact is good",
    ),
    Chapter(
        7,
        "Hypothesis-World Frontier Scheduler",
        "AI-PostDoc Control Law",
        "turn scientific ambiguity into testable worlds, rankings, and pruning decisions",
        ("PDP-12",),
        ("ART-006", "ART-024", "ART-042", "ART-057", "ART-073", "ART-174", "ART-176"),
        "world-node scheduler with tests, information gain, dependency edges, and review-debt states",
        (
            "C.77 is represented as bank-held, aggregate shortcut, special-case alias, source-generation artifact, and bug worlds.",
            "C.75 sign worlds are reranked after household SDF evidence changes.",
            "A blocked bridge becomes a promotion-pruning test table rather than a dead end.",
        ),
        "uncertainty was treated as a stop condition or supervisor question",
        "many worlds can expand quickly, so pruning evidence must be explicit",
        "world rankings feed branch scorecards and future review packets",
        "world dominance is local evidence, not final scientific truth",
    ),
    Chapter(
        8,
        "Review Routing And Human Intervention Policy",
        "AI-PostDoc Control Law",
        "control external review scope and identify the few situations requiring human intervention",
        ("PDP-05", "PDP-22"),
        ("ART-010", "ART-035", "ART-036", "ART-043", "ART-076", "ART-080", "ART-092", "ART-094"),
        "review-target router and intervention policy for permission, safety, objective conflict, and unavailable review",
        (
            "Claude accepts blocked-dossier assembly; the router unlocks only the blocked-dossier target.",
            "A prototype chapter is accepted; the router blocks any statement that the monograph is accepted.",
            "A required review is unavailable and no independent safe work remains; the stop certificate names the next unblocker.",
        ),
        "narrow review acceptance transferred to stronger target classes",
        "routing can feel pedantic, but it preserves the meaning of acceptance",
        "review records must include target, artifacts, verdict, residual risks, and non-transfer clause",
        "review acceptance is evidence only for the declared target",
    ),
    Chapter(
        9,
        "Source Witnesses And Typed Evidence",
        "Research Evidence And Implementation Design",
        "define witness packets and source evidence roles across paper, YAML, scripts, data, and rendered equations",
        ("PDP-07", "PDP-08", "PDP-16"),
        ("ART-007", "ART-098", "ART-100", "ART-101", "ART-173", "ART-179"),
        "source witness packet service plus typed evidence-status schema",
        (
            "Rendered C.57 says h times gamma while YAML uses h divided by gamma; the packet records a conflict, not a verdict.",
            "The replication README warns data can change on rerun; the witness packet records vintage risk.",
            "A MATLAB data script gives transform semantics but not proof of runtime parity.",
        ),
        "one source family was treated as authority or another was ignored",
        "witness packets slow early work but prevent invisible evidence drift",
        "claim registry requires witness role and provenance before source-backed claims",
        "typed evidence supports a claim role, not automatic truth",
    ),
    Chapter(
        10,
        "Claim Registry And Proof Obligations",
        "Research Evidence And Implementation Design",
        "separate local propositions, blocked parent claims, and primitive derivation debt",
        ("PDP-06", "PDP-08", "PDP-09"),
        ("ART-011", "ART-012", "ART-019", "ART-020", "ART-030", "ART-031", "ART-039", "ART-046", "ART-047", "ART-180", "ART-187"),
        "claim registry with proof-obligation ledger for primitive assumptions and missing derivation steps",
        (
            "C.56 mapping is admitted locally while full household derivation remains blocked.",
            "Banking local subclaims are admitted but C.71 and full C.76 remain proof obligations.",
            "A standard DSGE template creates a hypothesis route but not a BGS-specific proof.",
        ),
        "local facts were tempted into parent-claim promotion",
        "explicit proof debt makes chapters less triumphant but more scholarly",
        "chapter-package gate requires claim status for every substantive claim",
        "local proposition status does not prove parent chapter or corrected model status",
    ),
    Chapter(
        11,
        "Diagnostic Dynare Portfolio And Branch Promotion Firewall",
        "Research Evidence And Implementation Design",
        "preserve diagnostic branches as research instruments while blocking implementation-readiness promotion",
        ("PDP-10", "PDP-11", "PDP-12"),
        ("ART-014", "ART-023", "ART-055", "ART-061", "ART-068", "ART-070", "ART-072", "ART-077", "ART-080", "ART-198", "ART-200"),
        "typed branch portfolio with promotion badges, allowed uses, forbidden promotions, and next safe tests",
        (
            "A 75/75 YAML-parity branch becomes broad diagnostic atlas input, not implementation readiness.",
            "A product-zero OBC branch passes complementarity product but fails runtime readiness without regime inequalities.",
            "A paper-plus C.75 branch survives as review debt despite residual pass.",
        ),
        "parse/source/residual signals became promotion proxies",
        "metadata burden is accepted to prevent false champion branches",
        "diagnostic portfolio audit and claim-boundary audit must verify allowed uses",
        "diagnostic value is not corrected-model evidence",
    ),
    Chapter(
        12,
        "Data, Observation, OBC, And Likelihood Readiness",
        "Research Evidence And Implementation Design",
        "define data, observation, OBC, and likelihood gates as layered readiness contracts",
        ("PDP-13", "PDP-14", "PDP-15"),
        ("ART-015", "ART-016", "ART-021", "ART-022", "ART-028", "ART-029", "ART-053", "ART-188", "ART-189", "ART-191", "ART-192", "ART-194", "ART-195", "ART-196", "ART-197", "ART-199"),
        "observation contract builder, OBC inspector, and likelihood readiness gate",
        (
            "A semicolon CSV parsing bug is repaired locally, but raw-source parity remains blocked.",
            "Final CSV has 187 rows and local completeness evidence, but no production data pipeline claim.",
            "OBC product-zero fails wrong-branch replay without inequality metadata.",
            "Diagnostic covariance evidence is admitted as local scale evidence, not likelihood readiness.",
        ),
        "data and OBC local checks were promoted toward runtime and likelihood claims",
        "readiness gates may block downstream work, but this is better than false inference",
        "Phase 6 audits must scan data/OBC/likelihood chapters for local overclaiming",
        "no likelihood, data pipeline, or OBC runtime readiness is claimed",
    ),
    Chapter(
        13,
        "Cross-MCP Tool Design Requirements",
        "Research Evidence And Implementation Design",
        "translate case failures into concrete requirements for DynareMCP, MathDevMCP, ResearchAssistant, and orchestration",
        ("PDP-16", "PDP-17"),
        ("ART-017", "ART-018", "ART-081", "ART-082", "ART-083", "ART-102", "ART-103", "ART-104", "ART-105", "ART-183"),
        "requirement extractor with source artifact, old behavior, tool operation, schema/API, acceptance test, and blocked claim",
        (
            "A gamma symbol proof gap becomes a MathDevMCP symbol-sanitizer fixture.",
            "Missing page crops become a ResearchAssistant witness-packet rendering requirement.",
            "DynareMCP pre-clone triage blocks hidden closure assumptions before branch generation.",
        ),
        "tool lessons stayed as broad desiderata instead of implementable requirements",
        "requirement extraction can overgenerate tickets, so grouping by mechanism is required",
        "tool-design requirement audit checks each requirement has a failure source and test consequence",
        "tool requirements are not implemented capabilities",
    ),
    Chapter(
        14,
        "Artifact-To-Chapter Integrator",
        "Authoring, Evaluation, And Rollout",
        "define how accepted ledger rows become visible monograph body deltas",
        ("PDP-18",),
        ("ART-001", "ART-014", "ART-017", "ART-036", "ART-098", "ART-105", "ART-167", "ART-188", "ART-200"),
        "fulfillment ledger with body location, delta type, design consequence, and claim boundary",
        (
            "ART-200 counts only if a section uses it to define a steady-vector promotion gate.",
            "A review record counts only if it changes review-router behavior in the body.",
            "A copied row in an appendix receives zero integration credit.",
        ),
        "large ledgers became potential checklist substitutes",
        "fulfillment tracking is tedious but blocks copied-ledger pseudo-integration",
        "Phase 6 disposition fulfillment audit computes family diversity and concentration over fulfilled rows",
        "body integration supports design consequence, not scientific truth",
    ),
    Chapter(
        15,
        "Thesis-Level Chapter Package Gate",
        "Authoring, Evaluation, And Rollout",
        "define when a chapter is admitted as substantive body rather than blocked docket or appendix",
        ("PDP-19",),
        ("ART-084", "ART-085", "ART-086", "ART-087", "ART-088", "ART-089", "ART-090", "ART-091", "ART-092", "ART-093", "ART-094", "ART-095", "ART-096", "ART-097", "ART-167", "ART-177", "ART-186"),
        "chapter package containing objective tie, claim registry, witness packets, proof obligations, packet fulfillments, scenarios, and local audit",
        (
            "A household section with local C.57 evidence is admitted as partial synthesis but not full household proof.",
            "A banking section integrates C.75/C.77/C.76 evidence while preserving blocked bridges.",
            "A cross-chapter SDF section is admitted only with source dependency and nonclaim certificate.",
        ),
        "readable partial sections were tempted into full chapter admission",
        "admission gates can reject good prose if evidence does not support the target",
        "Phase 6 chapter audit checks every major chapter package",
        "chapter admission is document-target readiness, not scientific completion",
    ),
    Chapter(
        16,
        "Quantitative Dominance And Fulfillment Audits",
        "Authoring, Evaluation, And Rollout",
        "turn Phase 2 gates into final artifact audits",
        ("PDP-18", "PDP-20", "PDP-21", "PDP-24"),
        ("ART-008", "ART-009", "ART-010", "ART-178"),
        "audit suite for pages, words, prose dominance, integrations, packets, translations, scenarios, padding, and local claims",
        (
            "The 36-page medium brief fails page, word, packet, integration, scenario, translation, and target-class tests.",
            "A 150-page table-heavy fake fails prose dominance and copied-ledger zero-credit rules.",
            "A chapter-local implementation-ready sentence is vetoed despite global disclaimers.",
        ),
        "quantitative and review proxies could mask substance failure",
        "numeric floors are blunt and need qualitative Claude review afterward",
        "Phase 6 audit artifacts record each gate and explicit bad-baseline verdict",
        "passing quantitative floors does not certify thesis progress or science",
    ),
    Chapter(
        17,
        "Review Protocol And Industrial Rollout",
        "Authoring, Evaluation, And Rollout",
        "specify final review, reset memos, run manifests, and staged implementation roadmap",
        ("PDP-05", "PDP-17", "PDP-22", "PDP-23", "PDP-25"),
        ("ART-010", "ART-035", "ART-036", "ART-043", "ART-076", "ART-080", "ART-092", "ART-094"),
        "review protocol with target class, max-round loop, blocker definitions, and scoped reset memo",
        (
            "Claude accepts the packet bank; the protocol unlocks prototypes only.",
            "Claude accepts the full monograph under Phase 7; the protocol still blocks BGS and production claims.",
            "A failed review with known repair triggers revision rather than supervisor handoff.",
        ),
        "review became ritual when target class was weak or transferred",
        "strong review can block late, but that is preferable to false completion",
        "final convergence report records review rounds, repairs, commands, gates, and non-claims",
        "review acceptance is not implementation or production readiness",
    ),
    Chapter(
        18,
        "Non-Claims And Future Research Program",
        "Authoring, Evaluation, And Rollout",
        "consolidate what the industrial design enables and what it does not claim",
        ("PDP-21", "PDP-23", "PDP-25"),
        ("ART-005", "ART-006", "ART-178"),
        "future research and implementation roadmap bounded by explicit non-claims",
        (
            "The monograph defines an OBC inspector requirement; a later task implements and validates it.",
            "The monograph defines a claim registry; a later task populates it for a specific thesis chapter.",
            "The monograph passes design review but still does not claim BGS correction.",
        ),
        "future work was often framed as completion rather than a bounded next program",
        "a humble close may feel unsatisfying, but it protects downstream research integrity",
        "reset memo and final convergence report preserve the next smallest executable frontier",
        "the monograph is an industrial design artifact, not the product implementation",
    ),
)


FAILURES = [
    "blocked dossier accepted as thesis progress",
    "compiled PDF treated as substance",
    "chapter-element checklist treated as thesis-level depth",
    "review target accepted under weak class transferred to stronger class",
    "uncertainty treated as stop condition",
    "large workload treated as blocker",
    "failed gate with known repair treated as final stop",
    "source witness treated as authority",
    "YAML witness treated as universal truth",
    "local proposition promoted to parent claim",
    "diagnostic branch promoted to implementation readiness",
    "residual smoke promoted to correctness",
    "broad equation parity promoted to readiness",
    "OBC semantics promoted to runtime readiness",
    "product-zero complementarity missing regime inequality",
    "CSV local evidence promoted to production data readiness",
    "diagnostic covariance promoted to likelihood readiness",
    "tool-design lessons left descriptive",
    "global disclaimer masking local overclaim",
    "packet name counted as mechanism fulfillment",
    "ledger row copied as integration",
    "scenario repetition counted as distinct scenario",
    "table padding counted as prose",
    "prototype acceptance promoted to full monograph acceptance",
    "Phase completion treated as final answer",
    "supervisor question used when safe junior-PI decision exists",
    "permission blocker ignored",
    "review unavailable with independent work used as blocker",
    "missing source artifact hidden by prose",
    "primitive derivation debt hidden by template",
    "symbol tool failure treated as math failure",
    "data vintage caveat omitted",
    "auxiliary columns silently included as observables",
    "observation intercepts mixed with state loadings",
    "state order missing from likelihood claim",
    "steady vector placeholder promoted to calibration",
    "reduced toy branch optimized while core mechanism omitted",
    "review debt branch deleted rather than preserved",
    "negative result omitted from design lesson",
    "reset memo used as progress proof",
    "run manifest missing environment and command",
    "Claude acceptance treated as stronger target approval",
    "corpus family concentration hidden",
    "nonclaim boilerplate repeated without local scan",
    "full draft begun before packets and prototypes",
    "page count used as sufficient proof",
    "matrices substituted for reader-facing synthesis",
    "tool implementation claimed from requirement extraction",
    "future research roadmap framed as completed work",
    "BGS scientific correctness inferred from product design",
    "production readiness inferred from industrial design",
    "thesis progress inferred from monograph artifact existence",
    "MCP tool result transferred across target without status schema",
    "branch scorecard used without promotion blockers",
    "source-generation world collapsed to typo claim",
    "special-case restriction treated as source-admitted",
    "cross-chapter dependency ignored",
    "proof-obligation ledger absent from chapter package",
    "claim-boundary audit omitted from final review",
    "audit honesty assumed from file existence",
]


CHAPTER_DEEP_DIVES = {
    1: """
    The contract manager is a small but decisive product surface. A serious task is not admitted until the user-facing
    result has a target class and a delta over the prior artifact. For the industrial-design monograph, the prior
    artifact is the 36-page medium brief, so the contract records that a new artifact must change the reader's
    understanding of agent control law, corpus integration, and enforcement. The contract also records negative
    achievements: a built PDF, a longer table appendix, or a narrow review acceptance cannot close the target. This
    chapter therefore treats the reader contract as the document's first API. Later chapters consume the contract
    when deciding whether a branch, claim, packet, or review can be promoted.
    """,
    2: """
    The evidence map is organized around witness roles. The paper is a rendered statement of equations and prose; the
    YAML is an executable-adjacent specification; MATLAB and CSV files are data-transformation witnesses; dossiers
    are evaluated research packets; reviews are target-scoped judgments; diagnostic branches are instruments. The
    product design keeps these roles visible in the interface. A future agent should not see "source support" as a
    Boolean. It should see a witness bundle with caveats and permitted uses. This is the bridge from the BGS case to
    industrial design: the case is not a proof object, but it shows why a serious research application needs typed
    evidence rather than undifferentiated notes.
    """,
    3: """
    The failure taxonomy is built as a control table, not a memoir. Each class is assigned a product consequence:
    proxy promotion becomes a semantic veto; local completion becomes objective-delta audit; uncertainty becomes
    hypothesis-world frontier; fatigue becomes invalid stop reason; weak review target becomes non-transfer record;
    policy-only repair becomes replay-fixture requirement. This mapping prevents the familiar pattern where a team
    writes an insightful autopsy and then repeats the behavior in the next artifact. A failure class is not considered
    learned until a later agent can be blocked, redirected, or audited by the lesson.
    """,
    4: """
    The governance/substance distinction is the monograph's central diagnosis. Governance says the files exist, the
    labels are honest, and the reviews are recorded. Substance says the reader can inspect the mechanism and see why
    the old failure will not recur. The 36-page design brief had governance and some substance, but not enough
    corpus coverage, proposal depth, or quantitative dominance. The design response is a target-class lattice: a
    narrow acceptance can unlock a next phase but cannot be silently promoted. This lattice is enforced locally in
    chapters, not only globally in the front matter.
    """,
    5: """
    The Decision Kernel is implemented conceptually as a branch reducer. It asks which action best satisfies the
    objective contract after visible failure modes are expanded. The branch reducer must expose at least one slow,
    substance-protecting path and one fast, artifact-producing path so the false attraction of speed is visible. In
    this project the fast path was immediate full drafting, and it failed because it could produce pages before
    proving the standard. The selected path was more mature: make the standard, build packets, write prototypes, then
    scale. The kernel's value is not the number three; it is the refusal to let the first plausible action masquerade
    as the only action.
    """,
    6: """
    The persistence controller uses the same discipline during execution. A frontier item has status, safety,
    permission needs, review needs, and known repair state. A budget contract says how much work the agent has agreed
    to do. A stop certificate is valid only when it explains why frontier work cannot continue or why the budget is
    exhausted. This chapter's operational rule is severe because the failure was severe: completing a phase is not a
    final-answer condition. It creates the next frontier. That rule is what moves the agent from undergraduate
    handoff behavior toward junior-PI stewardship of the research program.
    """,
    7: """
    The frontier scheduler treats scientific ambiguity as a search object. A world is not merely a guess; it has
    evidence prerequisites, discriminating tests, downstream dependencies, and a promotion/pruning condition. The
    BGS C.75/C.77 examples show why this matters. A sign convention, source-generation hypothesis, and runtime
    shortcut may all survive locally while the final typo claim remains blocked. The scheduler preserves this
    uncertainty as productive structure. It lets the agent continue without pretending that unresolved worlds have
    been settled.
    """,
    8: """
    The review router is a status machine for external judgment. A review request names the target, the artifact, the
    vetoes, and the non-claims. The result unlocks only the next target that the review actually covered. If Claude
    accepts a packet bank, the unlocked frontier is prototypes, not monograph completion. If a critic accepts local
    OBC semantics, the unlocked frontier is runtime-fixture design, not implementation readiness. Human intervention
    is reserved for permission, objective conflict, safety, or a genuinely unavailable decision. This keeps review
    useful without letting it become a magical status upgrader.
    """,
    9: """
    The witness service should make evidence friction visible. A source packet has path, hash or provenance, extract,
    rendering method, parser confidence, witness role, conflict set, and permitted claims. The product should render
    this as a compact evidence card beside a claim. When the agent writes about C.57, the card shows rendered paper
    form, YAML form, and non-equivalence certificate side by side. That interface changes behavior: instead of asking
    "which source do I believe?", the agent asks "which claim can this witness bundle support?".
    """,
    10: """
    The claim registry is a promotion firewall for scholarship. It lets a chapter use local results without pretending
    they close the parent claim. Each claim has support status, dependencies, proof obligations, review status, and
    allowed wording. The household and banking dossiers are instructive because they contain real local progress and
    real blockers simultaneously. The registry makes that mixture writable: a chapter can teach the local proposition
    while explicitly showing why primitive derivation debt remains.
    """,
    11: """
    The diagnostic portfolio turns `.mod` files into instruments. Each branch is tagged by the question it answers,
    the mechanisms it omits, the diagnostics it passes, and the readiness badges it lacks. The branch promotion
    firewall then checks target-specific badge sets. A broad branch can be excellent atlas input and still fail
    implementation readiness. A product-zero OBC branch can be a useful complementarity fixture and still fail
    runtime semantics. This design preserves experimental value while preventing prototype theater.
    """,
    12: """
    The data/OBC/likelihood stack is layered because each layer has different evidence. Row-level CSV facts are not
    raw-source parity. Observation-map candidates are not state-space likelihood readiness. OBC max-rule semantics
    are not solver-regime correctness. The product therefore presents readiness as a ladder with named missing rungs:
    source manifest, transform trace, observation contract, state order, covariance policy, reference filter, OBC
    inequalities, and runtime traces. The agent may stand on a lower rung, but it may not describe the view as if it
    reached the top.
    """,
    13: """
    Cross-MCP design is the mechanism that prevents tool-local successes from becoming ambiguous English. DynareMCP,
    MathDevMCP, and ResearchAssistant each need to publish status in a shared vocabulary: witness, hypothesis,
    local proposition, diagnostic input, blocked parent, implementation forbidden, or review debt. Tool-design
    requirements are extracted from failures only when they name a future operation and test. The gamma symbol case,
    rendered witness gaps, and Dynare pre-clone triage all become concrete because the extractor refuses generic
    "better tooling" language.
    """,
    14: """
    The artifact-to-chapter integrator is an authoring controller. It does not ask whether an artifact was mentioned;
    it asks what design decision changed because of the artifact. An integration row is fulfilled only when the body
    can point to a mechanism, gate, scenario, rejected alternative, or roadmap item. This distinction is what saves a
    200-row ledger from becoming a 200-row appendix. The ledger is a reservoir. The chapter body must be the machine
    that turns the reservoir into design pressure.
    """,
    15: """
    The chapter-package gate prevents fluent prose from outrunning evidence. A chapter package is a bundle:
    objective, claims, witnesses, proof obligations, packet fulfillments, scenarios, tradeoffs, local audit, and
    review target. Partial sections from household, banking, and cross-chapter bridge work can be used as prototypes
    when their boundaries are visible. They cannot be promoted into full chapter readiness by readability alone. This
    gate is the writing analogue of the diagnostic branch firewall.
    """,
    16: """
    The quantitative gate is a veto layer, not a quality oracle. It exists because a 36-page medium brief passed a
    weaker target and because a future 150-page artifact could be padded. The audit therefore combines blunt floors
    with anti-padding tests: pages, words, prose dominance, integrations, packets, translations, scenarios, family
    diversity, and local claim scans. Each count has a fraud model. Page count can be padded; packet count can be
    name-only; scenario count can be repetitive; integration count can be citation-only. The audit is credible only
    when it names and blocks those fraud models.
    """,
    17: """
    The review and rollout protocol keeps the program moving after the monograph. It records which target was
    accepted, which artifacts were reviewed, which blockers remain, and which implementation tasks are merely enabled
    rather than completed. The rollout path is staged: validators and schemas first, MCP requirement extraction next,
    tool prototypes only after fixture gates, and production claims never from design review alone. This chapter is
    the bridge between a thesis-level design artifact and a future engineering program.
    """,
    18: """
    The closing chapter protects the project from its own momentum. A strong design document can create the feeling
    that the system now exists. It does not. The future program still needs implementations, tests, user workflows,
    MCP integrations, scientific validation, and production hardening. The monograph's success condition is narrower:
    it should make the right next work clear and prevent the old false successes from returning. A serious
    AI-PostDoc artifact ends by naming the frontier, not by pretending the frontier has disappeared.
    """,
}


CHAPTER_OPERATIONS = {
    1: {
        "surface": "contract intake panel",
        "state_fields": ("target class", "prior artifact", "forbidden promotions"),
        "design_moves": (
            "adds a required prior-artifact comparison before drafting",
            "stores the review target beside every acceptance record",
            "turns fake-progress modes into pre-run vetoes",
        ),
        "reader_test": "the reader can name what the new artifact must improve before seeing a page count",
        "repair_focus": "rewrite any sentence that treats a saved file, compiled PDF, or narrow review as objective delta",
    },
    2: {
        "surface": "source-witness console",
        "state_fields": ("paper witness", "executable-adjacent witness", "data-script witness"),
        "design_moves": (
            "splits evidence into witness roles before claim wording is chosen",
            "keeps source conflicts visible instead of resolving them by convenience",
            "records why a case artifact can motivate design without proving the model",
        ),
        "reader_test": "the reader can see which source role supports each design pressure",
        "repair_focus": "replace authority language with witness-role language and an explicit permitted use",
    },
    3: {
        "surface": "failure-to-control table",
        "state_fields": ("failure class", "product consequence", "blocking fixture"),
        "design_moves": (
            "converts a process failure into a rule that can stop a later artifact",
            "distinguishes an autopsy label from a behavior-changing control",
            "requires every lesson to name the next observable product behavior",
        ),
        "reader_test": "the reader can trace each failure class to a veto, replay, or validator field",
        "repair_focus": "turn descriptive lessons into operational consequences with a named blocker",
    },
    4: {
        "surface": "target-class lattice",
        "state_fields": ("local acceptance", "global target", "non-transfer clause"),
        "design_moves": (
            "makes governance evidence insufficient unless it changes reader-facing substance",
            "binds each accepted artifact to the strongest target it actually supports",
            "adds local claim checks so global disclaimers cannot rescue overclaiming prose",
        ),
        "reader_test": "the reader can tell why the 36-page brief was honest but still insufficient",
        "repair_focus": "separate governance completion from substance and name the missing target-class delta",
    },
    5: {
        "surface": "branch reducer",
        "state_fields": ("objective contract", "candidate action", "anti-success mode"),
        "design_moves": (
            "forces the fast artifact-producing branch to compete with slower substance-preserving branches",
            "records pruned actions with reasons tied to the output contract",
            "turns planning into an executable first gate rather than a stopping ritual",
        ),
        "reader_test": "the reader can see why immediate full drafting lost to gated execution",
        "repair_focus": "add missing alternatives, branch scores, or fake-progress risks before execution",
    },
    6: {
        "surface": "frontier queue",
        "state_fields": ("safe next action", "budget status", "true blocker"),
        "design_moves": (
            "blocks final answers while safe frontier and budget remain",
            "routes review unavailability through independent-work checks",
            "stores known repair status after every failed gate",
        ),
        "reader_test": "the reader can see whether stopping is a real blocker or just local completion",
        "repair_focus": "turn a vague stop into budget/frontier evidence or resume the next executable action",
    },
    7: {
        "surface": "hypothesis-world board",
        "state_fields": ("world", "discriminating test", "promotion condition"),
        "design_moves": (
            "keeps alternative scientific explanations alive until a target-specific test prunes them",
            "ranks worlds by information gain rather than convenience",
            "records when a bridge is blocked but still productive as research debt",
        ),
        "reader_test": "the reader can inspect unsettled worlds without mistaking them for settled claims",
        "repair_focus": "restore missing worlds, tests, or pruning conditions before drawing conclusions",
    },
    8: {
        "surface": "review router",
        "state_fields": ("review target", "verdict scope", "unlocked frontier"),
        "design_moves": (
            "binds each external verdict to the target class that was actually reviewed",
            "prevents packet or prototype acceptance from upgrading monograph status",
            "reserves human intervention for named permission, safety, objective, or review blockers",
        ),
        "reader_test": "the reader can tell exactly what an ACCEPT unlocks and what it does not certify",
        "repair_focus": "add the missing target, residual risks, or non-transfer clause to the review record",
    },
    9: {
        "surface": "evidence card service",
        "state_fields": ("rendered source", "parsed source", "conflict certificate"),
        "design_moves": (
            "renders source disagreements next to the claim they affect",
            "turns notation and parser uncertainty into visible claim constraints",
            "requires witness provenance before source-backed prose is admitted",
        ),
        "reader_test": "the reader can see the witness bundle rather than a flattened source citation",
        "repair_focus": "restore provenance, rendering method, conflict status, or permitted wording",
    },
    10: {
        "surface": "claim registry",
        "state_fields": ("local proposition", "parent claim", "proof obligation"),
        "design_moves": (
            "lets local progress be used without closing the parent theorem",
            "keeps primitive derivation debt visible in chapter prose",
            "requires allowed wording before a supported fragment enters the body",
        ),
        "reader_test": "the reader can distinguish admitted local claims from blocked parent claims",
        "repair_focus": "downgrade overpromoted claims and attach the missing proof-obligation status",
    },
    11: {
        "surface": "diagnostic branch portfolio",
        "state_fields": ("branch purpose", "omitted mechanism", "readiness badge"),
        "design_moves": (
            "preserves useful diagnostic branches while blocking implementation-readiness promotion",
            "records which mechanisms a branch omits before interpreting residuals",
            "keeps review-debt branches available instead of deleting inconvenient negatives",
        ),
        "reader_test": "the reader can value a branch diagnostically without treating it as corrected code",
        "repair_focus": "add missing omitted-mechanism fields, badges, or forbidden-promotion notes",
    },
    12: {
        "surface": "readiness ladder",
        "state_fields": ("data trace", "observation contract", "runtime semantics"),
        "design_moves": (
            "places CSV facts, observation maps, OBC semantics, and likelihood readiness on separate rungs",
            "requires raw-source parity before production data claims",
            "keeps wrong-branch and covariance evidence local until downstream gates exist",
        ),
        "reader_test": "the reader can see which readiness rung is occupied and which rung is missing",
        "repair_focus": "demote readiness wording to the rung actually supported by the evidence",
    },
    13: {
        "surface": "cross-MCP requirement extractor",
        "state_fields": ("failure source", "tool operation", "acceptance fixture"),
        "design_moves": (
            "turns vague tool lessons into named operations and tests",
            "forces DynareMCP, MathDevMCP, and ResearchAssistant statuses into a shared vocabulary",
            "blocks requirements that cannot cite a failure source and future fixture",
        ),
        "reader_test": "the reader can see the operation a tool must perform and the fixture that would test it",
        "repair_focus": "replace broad desiderata with source artifact, operation, schema field, and acceptance test",
    },
    14: {
        "surface": "artifact integrator",
        "state_fields": ("artifact row", "body delta", "design consequence"),
        "design_moves": (
            "requires a ledger artifact to change a mechanism, gate, scenario, or roadmap item",
            "assigns zero credit to copied rows that do not alter the chapter body",
            "tracks fulfillment by reader-facing body span rather than appendix presence",
        ),
        "reader_test": "the reader can point to the product decision changed by a cited artifact",
        "repair_focus": "move the artifact from mention to consequence or remove it from the fulfilled count",
    },
    15: {
        "surface": "chapter admission gate",
        "state_fields": ("objective tie", "witness bundle", "claim boundary"),
        "design_moves": (
            "admits fluent prose only when its evidence package supports the chapter target",
            "keeps partial household, banking, and bridge sections from becoming full readiness claims",
            "requires local audits before chapter text can count as substantive body",
        ),
        "reader_test": "the reader can see why a chapter is admitted as body rather than docket or appendix",
        "repair_focus": "attach missing witnesses, proof obligations, packet fulfillments, or local audit spans",
    },
    16: {
        "surface": "substance gate",
        "state_fields": ("hard floor", "fraud model", "qualitative review debt"),
        "design_moves": (
            "uses page and word floors only as vetoes, never as proof of quality",
            "pairs every quantitative count with the way it could be faked",
            "keeps Claude review as a separate qualitative gate after numeric pass",
        ),
        "reader_test": "the reader can see both the count and the anti-padding reason for trusting it",
        "repair_focus": "name the fraud model, recompute the conservative count, or demote the gate status",
    },
    17: {
        "surface": "review and rollout ledger",
        "state_fields": ("round verdict", "repair action", "next implementation frontier"),
        "design_moves": (
            "records review rounds as scoped evidence instead of ceremonial approval",
            "turns blocked reviews into bounded repair loops when a safe repair exists",
            "stages rollout so design acceptance cannot become implementation or production readiness",
        ),
        "reader_test": "the reader can see which future engineering step is enabled, not completed",
        "repair_focus": "record the missing verdict, repair evidence, command, residual risk, or next frontier",
    },
    18: {
        "surface": "future-program boundary",
        "state_fields": ("enabled work", "blocked claim", "next smallest action"),
        "design_moves": (
            "keeps a strong design artifact from pretending the product now exists",
            "turns non-claims into a staged research and implementation queue",
            "names the frontier that remains after design review",
        ),
        "reader_test": "the reader can see what has been clarified and what remains outside the artifact",
        "repair_focus": "demote completion language and preserve the next executable research or engineering step",
    },
}


PACKET_MECHANISM_NOTES = {
    "PDP-01": "an objective-output contract with explicit fake-progress vetoes",
    "PDP-02": "a game-tree reducer that records branch scores and pruned actions",
    "PDP-03": "a clear-blocker certificate schema for real stops",
    "PDP-04": "an execution-persistence controller with budget and frontier state",
    "PDP-05": "a review-target router with non-transfer records",
    "PDP-06": "a claim registry separating local propositions from parent claims",
    "PDP-07": "a source-witness packet service for paper, YAML, scripts, and data",
    "PDP-08": "a typed evidence dictionary for notation and source-role status",
    "PDP-09": "a proof-obligation ledger for primitive derivation debt",
    "PDP-10": "a diagnostic branch portfolio with allowed-use metadata",
    "PDP-11": "a promotion firewall for readiness badges",
    "PDP-12": "a hypothesis-world scheduler for ambiguous scientific mechanisms",
    "PDP-13": "an OBC inspector tied to wrong-branch replay evidence",
    "PDP-14": "an observation-contract builder for data admission",
    "PDP-15": "a likelihood-readiness gate with explicit no-likelihood certificates",
    "PDP-16": "a cross-MCP evidence-status vocabulary",
    "PDP-17": "a requirement extractor that maps failures to tool operations",
    "PDP-18": "a fulfillment integrator that demands body-span consequences",
    "PDP-19": "a chapter-package admission gate",
    "PDP-20": "a quantitative substance gate that also rejects the 36-page baseline",
    "PDP-21": "a local claim-boundary audit",
    "PDP-22": "a human-intervention and stop-policy rule",
    "PDP-23": "a reset-memo and run-manifest handoff protocol",
    "PDP-24": "a learning-ledger translation rule",
    "PDP-25": "a final review protocol with bounded repair rounds",
}


SCENARIO_ACTORS = {
    1: ("request triage owner", "corpus integration reviewer", "review-scope clerk"),
    2: ("source witness curator", "pilot-report interpreter", "data transform reviewer"),
    3: ("failure-ledger maintainer", "notation uncertainty owner", "persistence validator"),
    4: ("substance auditor", "local-claim reviewer", "target router"),
    5: ("decision-kernel operator", "validator author", "clear-blocker reviewer"),
    6: ("frontier steward", "review availability checker", "source dependency owner"),
    7: ("world-model scheduler", "sign-convention reviewer", "bridge-test designer"),
    8: ("review router", "prototype gatekeeper", "human-intervention clerk"),
    9: ("witness packet author", "data vintage reviewer", "script provenance reviewer"),
    10: ("claim registrar", "banking proof reviewer", "template-transfer skeptic"),
    11: ("branch portfolio maintainer", "OBC fixture reviewer", "parity-branch steward"),
    12: ("data contract owner", "CSV admission reviewer", "OBC runtime reviewer"),
    13: ("MathDevMCP fixture author", "ResearchAssistant witness designer", "DynareMCP triage owner"),
    14: ("ledger integration auditor", "review-record integrator", "appendix-credit skeptic"),
    15: ("household chapter gatekeeper", "banking section reviewer", "SDF bridge reviewer"),
    16: ("baseline replay auditor", "anti-padding reviewer", "local overclaim scanner"),
    17: ("review-loop recorder", "rollout planner", "failed-review repair owner"),
    18: ("roadmap owner", "claim-registry implementer", "design-review boundary keeper"),
}


FAILURE_REPAIR_TACTICS = (
    (
        "a file, verdict, or diagnostic was visible",
        "install a state field that records what the visible artifact is allowed to support",
        "rerun the smallest audit that can distinguish support from promotion",
    ),
    (
        "the local artifact looked disciplined",
        "route the decision through a target-class check before it can influence prose",
        "ask whether the reader-facing claim would still be true without the proxy",
    ),
    (
        "a nearby success made the failed claim feel plausible",
        "split observed evidence, inferred lesson, and promoted claim into separate rows",
        "try to write the forbidden stronger claim and verify that the gate blocks it",
    ),
    (
        "the problem was framed as lack of effort rather than wrong evidence status",
        "attach a permitted-use badge and a missing-evidence badge to the object",
        "check whether a future agent can name the missing evidence before continuing",
    ),
    (
        "the old workflow rewarded completion of a phase",
        "advance only the next scoped frontier and preserve the blocked claim as debt",
        "inspect the reset memo or review record for a concrete next action",
    ),
    (
        "the prose sounded careful while the mechanism stayed unchanged",
        "move the lesson into a validator field, replay fixture, or review-router rule",
        "verify that the same failure would now fail before final wording is accepted",
    ),
)


CHAPTER_SECTION_PLANS = {
    1: {
        "objective": "What The Reader Is Actually Buying",
        "evidence": "Negative Controls From Prior Artifacts",
        "failure": "How Local Completion Fooled The Program",
        "mechanism": "Contract Intake As The First Product API",
        "detail": "Operational Contract Walkthrough",
        "audit": "Hostile Reading Test For The Contract",
        "repair": "Repair Policy When The Contract Fails",
        "scenarios": "Three Contract Stress Tests",
        "alternatives": "Why A Larger PDF Is Not The Alternative",
        "tradeoff": "Cost Of Refusing Cheap Progress",
        "enforcement": "Objective-Delta Enforcement",
        "boundary": "Boundary Of The Contract Chapter",
        "synthesis": "Reader-Facing Result Of The Contract",
    },
    2: {
        "objective": "The BGS Case As Evidence, Not Victory",
        "evidence": "Paper, YAML, MATLAB, CSV, Review, And Branch Witnesses",
        "failure": "When Source Material Became Authority",
        "mechanism": "Witness Roles And Permitted Uses",
        "detail": "What The Evidence Console Must Preserve",
        "audit": "Source-Role Audit Questions",
        "repair": "Repairing A Flattened Source Claim",
        "scenarios": "Evidence-Role Walkthroughs",
        "alternatives": "Why Convenient Source Choice Is Rejected",
        "tradeoff": "Friction Introduced By Witness Typing",
        "enforcement": "Witness-Packet Enforcement",
        "boundary": "Boundary Of Case-Evidence Use",
        "synthesis": "What The Case Teaches The Product",
    },
    3: {
        "objective": "From Failure Ledger To Control Taxonomy",
        "evidence": "Process Artifacts As Behavioral Evidence",
        "failure": "Lessons That Did Not Change Behavior",
        "mechanism": "Failure Classes With Product Consequences",
        "detail": "Taxonomy Fields That Can Block A Future Artifact",
        "audit": "Learning-Ledger Audit",
        "repair": "Turning An Autopsy Into A Gate",
        "scenarios": "Behavior-Class Replay Cases",
        "alternatives": "Why A Memo Is Not A Repair",
        "tradeoff": "Bureaucracy Versus Behavior Change",
        "enforcement": "Failure-Translation Enforcement",
        "boundary": "Boundary Of Failure Labels",
        "synthesis": "What Counts As Learning",
    },
    4: {
        "objective": "Governance Was Necessary And Still Insufficient",
        "evidence": "The 36-Page Brief As A Negative Fixture",
        "failure": "Honest Artifacts That Missed The Target",
        "mechanism": "Target-Class Lattice",
        "detail": "Local And Global Status Checks",
        "audit": "Substance Audit Over Governance Evidence",
        "repair": "Repairing Target-Class Drift",
        "scenarios": "Governance/Substance Contrast Cases",
        "alternatives": "Why Review Records Cannot Substitute For Body Delta",
        "tradeoff": "Blunt Gates After A Real Failure",
        "enforcement": "Replay Gate And Local Claim Scan",
        "boundary": "Boundary Of Governance Success",
        "synthesis": "What The Failed Brief Proves",
    },
    5: {
        "objective": "Choosing Actions Before Producing Artifacts",
        "evidence": "Decision Records And Bad Branches",
        "failure": "Linear Plans That Pretended To Be Trees",
        "mechanism": "Objective Contract And Branch Reducer",
        "detail": "Inside The Decision Kernel",
        "audit": "Plan Admission Audit",
        "repair": "Repairing A Premature Action",
        "scenarios": "Decision-Kernel Trial Runs",
        "alternatives": "Why Full Draft Now Lost",
        "tradeoff": "Planning Cost Versus Wrong-Artifact Cost",
        "enforcement": "Kernel Validation Record",
        "boundary": "Boundary Of Plan Acceptance",
        "synthesis": "Planning As Product Control",
    },
    6: {
        "objective": "When The Agent May Stop",
        "evidence": "Frontier Records And Invalid Stops",
        "failure": "Honest Partial Work As A Stopping Excuse",
        "mechanism": "Frontier Queue And Stop Certificate",
        "detail": "Persistence State Machine",
        "audit": "Stop-Certificate Audit",
        "repair": "Repairing A False Stop",
        "scenarios": "Continuation And True-Blocker Cases",
        "alternatives": "Why Completion Of A Phase Is Not Closure",
        "tradeoff": "Persistence Can Continue A Flawed Plan",
        "enforcement": "Execution Persistence Validator",
        "boundary": "Boundary Of Continuation Discipline",
        "synthesis": "Stewardship After The First Artifact",
    },
    7: {
        "objective": "Keeping Ambiguous Worlds Productive",
        "evidence": "C.75, C.77, SDF, And Bridge Evidence",
        "failure": "Uncertainty Used As Stop Or Shortcut",
        "mechanism": "Hypothesis-World Scheduler",
        "detail": "World Nodes, Tests, And Promotion Conditions",
        "audit": "World-Pruning Audit",
        "repair": "Repairing A Collapsed Hypothesis Space",
        "scenarios": "World-Ranking Cases",
        "alternatives": "Why One Convenient World Is Rejected",
        "tradeoff": "World Proliferation Versus False Certainty",
        "enforcement": "Branch Scorecard Enforcement",
        "boundary": "Boundary Of World Dominance",
        "synthesis": "Ambiguity As Executable Structure",
    },
    8: {
        "objective": "Making Review Verdicts Mean One Thing",
        "evidence": "Review Records Across Target Classes",
        "failure": "Acceptance That Traveled Too Far",
        "mechanism": "Review Router And Intervention Policy",
        "detail": "Scope, Residual Risk, And Unlocks",
        "audit": "Review-Transfer Audit",
        "repair": "Repairing A Misrouted Verdict",
        "scenarios": "Review Scope Cases",
        "alternatives": "Why Human Escalation Is Narrow",
        "tradeoff": "Pedantry That Preserves Meaning",
        "enforcement": "Review Target Record",
        "boundary": "Boundary Of External Review",
        "synthesis": "Review As Scoped Evidence",
    },
    9: {
        "objective": "Showing Evidence Friction To The Writer",
        "evidence": "Rendered, Parsed, And Provenance Witnesses",
        "failure": "Source Conflict Hidden By A Single Citation",
        "mechanism": "Evidence Card Service",
        "detail": "Witness Packet Fields",
        "audit": "Evidence-Card Audit",
        "repair": "Repairing A Flattened Witness",
        "scenarios": "Witness-Card Cases",
        "alternatives": "Why Believing One Source Is Too Easy",
        "tradeoff": "Friction Before Claim Wording",
        "enforcement": "Witness Role And Provenance Gate",
        "boundary": "Boundary Of Typed Evidence",
        "synthesis": "What A Claim Can See",
    },
    10: {
        "objective": "Letting Local Progress Stay Local",
        "evidence": "Household, Banking, And Proof-Debt Packets",
        "failure": "Local Propositions Promoted To Parent Claims",
        "mechanism": "Claim Registry And Proof Obligations",
        "detail": "Status Fields For Scholarly Claims",
        "audit": "Claim-Promotion Audit",
        "repair": "Repairing An Overpromoted Claim",
        "scenarios": "Claim-Registry Cases",
        "alternatives": "Why Template Transfer Is Rejected",
        "tradeoff": "Less Triumphant But More Scholarly",
        "enforcement": "Proof-Obligation Gate",
        "boundary": "Boundary Of Local Proposition Status",
        "synthesis": "Writable Partial Knowledge",
    },
    11: {
        "objective": "Preserving Diagnostic Value Without Readiness Claims",
        "evidence": "Branch Reports, Residuals, And Scorecards",
        "failure": "Diagnostic Success Promoted To Implementation",
        "mechanism": "Branch Portfolio And Promotion Firewall",
        "detail": "Allowed Uses And Missing Badges",
        "audit": "Branch-Promotion Audit",
        "repair": "Repairing Prototype Theater",
        "scenarios": "Diagnostic Branch Cases",
        "alternatives": "Why Champion Branches Are Dangerous",
        "tradeoff": "Metadata Burden For Honest Diagnostics",
        "enforcement": "Readiness Badge Enforcement",
        "boundary": "Boundary Of Diagnostic Value",
        "synthesis": "Useful Branches That Stay Bounded",
    },
    12: {
        "objective": "Separating Data, OBC, And Likelihood Readiness",
        "evidence": "CSV, Observation, Covariance, And OBC Dossiers",
        "failure": "Lower-Rung Evidence Framed As Readiness",
        "mechanism": "Readiness Ladder",
        "detail": "Rungs And Missing Evidence",
        "audit": "Readiness-Ladder Audit",
        "repair": "Repairing A Premature Readiness Claim",
        "scenarios": "Data/OBC/Likelihood Cases",
        "alternatives": "Why A Local Pass Cannot Climb The Ladder",
        "tradeoff": "Blocked Inference Versus False Runtime Claims",
        "enforcement": "Observation And OBC Gates",
        "boundary": "Boundary Of Readiness Evidence",
        "synthesis": "Standing On The Right Rung",
    },
    13: {
        "objective": "Turning Lessons Into Tool Operations",
        "evidence": "MCP Gap Reports And Tool Failures",
        "failure": "Broad Tool Lessons Without Fixtures",
        "mechanism": "Cross-MCP Requirement Extractor",
        "detail": "Operation, Schema, And Acceptance Test",
        "audit": "Requirement-Extraction Audit",
        "repair": "Repairing A Vague Tool Request",
        "scenarios": "Tool Requirement Cases",
        "alternatives": "Why Better Tooling Is Not A Requirement",
        "tradeoff": "Grouping Requirements Without Losing Tests",
        "enforcement": "Failure-Source And Fixture Gate",
        "boundary": "Boundary Of Tool-Design Claims",
        "synthesis": "Requirements With Teeth",
    },
    14: {
        "objective": "Making The Ledger Change The Chapter",
        "evidence": "Disposition Rows And Body Deltas",
        "failure": "Copied Rows Masquerading As Integration",
        "mechanism": "Artifact Integrator",
        "detail": "From Reservoir To Design Pressure",
        "audit": "Disposition Fulfillment Audit",
        "repair": "Repairing Citation-Only Fulfillment",
        "scenarios": "Artifact Integration Cases",
        "alternatives": "Why Appendix Credit Is Zero",
        "tradeoff": "Tedious Fulfillment Versus Fake Synthesis",
        "enforcement": "Body-Span Consequence Gate",
        "boundary": "Boundary Of Integration Evidence",
        "synthesis": "What A Fulfilled Artifact Does",
    },
    15: {
        "objective": "Admitting A Chapter As Substantive Body",
        "evidence": "Prototype Sections And Chapter Packages",
        "failure": "Readable Partial Work Promoted Too Far",
        "mechanism": "Chapter Admission Gate",
        "detail": "Package Fields For Admission",
        "audit": "Chapter-Package Audit",
        "repair": "Repairing Fluent But Unsupported Prose",
        "scenarios": "Chapter Admission Cases",
        "alternatives": "Why Readability Alone Is Not Readiness",
        "tradeoff": "Rejecting Good Prose For Missing Evidence",
        "enforcement": "Major-Chapter Package Gate",
        "boundary": "Boundary Of Chapter Admission",
        "synthesis": "Partial Work With Honest Status",
    },
    16: {
        "objective": "Using Quantitative Gates As Vetoes",
        "evidence": "Page, Word, Scenario, And Integration Measurements",
        "failure": "Counts Used As Proof Instead Of Warnings",
        "mechanism": "Substance Gate With Fraud Models",
        "detail": "Counts Paired With Ways To Fake Them",
        "audit": "Quantitative Dominance Audit",
        "repair": "Repairing A Count-Only Pass",
        "scenarios": "Gate And Anti-Padding Cases",
        "alternatives": "Why Tables Cannot Rescue Thin Body",
        "tradeoff": "Blunt Floors And Qualitative Review",
        "enforcement": "Substance-Gate Enforcement",
        "boundary": "Boundary Of Quantitative Passing",
        "synthesis": "Numbers That Can Block But Not Certify",
    },
    17: {
        "objective": "Recording Review Without Magical Promotion",
        "evidence": "Review Rounds, Repairs, Commands, And Manifests",
        "failure": "Review Became Ritual",
        "mechanism": "Review And Rollout Ledger",
        "detail": "From Verdict To Next Frontier",
        "audit": "Final Review Audit",
        "repair": "Repairing A Failed Review Loop",
        "scenarios": "Review And Rollout Cases",
        "alternatives": "Why Acceptance Does Not Implement The Product",
        "tradeoff": "Late Blocking Versus False Convergence",
        "enforcement": "Final Convergence Record",
        "boundary": "Boundary Of Review Acceptance",
        "synthesis": "What The Review Unlocks",
    },
    18: {
        "objective": "Ending With A Frontier, Not A Victory Lap",
        "evidence": "Non-Claims And Future Program Artifacts",
        "failure": "Future Work Framed As Finished Work",
        "mechanism": "Future-Program Boundary",
        "detail": "Enabled Work And Blocked Claims",
        "audit": "Non-Claim Audit",
        "repair": "Repairing Completion Language",
        "scenarios": "Future Program Cases",
        "alternatives": "Why A Strong Design Does Not Mean A Product Exists",
        "tradeoff": "Unsatisfying Honesty Versus Downstream Drift",
        "enforcement": "Reset Memo And Frontier Record",
        "boundary": "Boundary Of The Monograph",
        "synthesis": "The Next Work Made Clear",
    },
}


CHAPTER_ARGUMENT_EXTENSIONS = {
    1: """
    A useful way to read this chapter is as a refusal to begin with layout. The product first asks what would count as
    a better artifact for the specific reader. In the failed brief, the answer was partly implicit: a longer document
    with recognizable sections looked like movement. The contract intake panel makes that answer explicit and then
    makes it falsifiable. If the prior artifact was a 36-page medium design brief, the new artifact must change the
    reader's ability to inspect mechanisms, not only the number of pages. That distinction changes authoring order.
    The agent must state the prior artifact, the target class, and the forbidden promotions before generating chapter
    prose. This is why the chapter treats objective text as a product API rather than front matter. An API can reject
    a malformed request; a preface cannot.

    The contract also gives future reviewers a handle. A reviewer no longer has to say vaguely that the document feels
    thin. The reviewer can ask whether the artifact named its prior baseline, whether it made a reader-facing delta,
    and whether it avoided the known fake-success routes. That is a more industrial design criterion than elegance of
    prose. It is also a more honest one, because it tells the author how to repair the failure without pretending the
    repair has already succeeded.
    """,
    2: """
    The BGS case is powerful precisely because it is messy. A clean success story would be easier to narrate but less
    useful for product design. Paper equations, YAML specifications, data scripts, review records, and diagnostic
    branches each carry different epistemic weight. A source-witness console should keep those weights visible at the
    moment a claim is written. The chapter therefore treats conflict as an interface requirement. When the paper and
    YAML disagree, the agent should not collapse the disagreement into a winner; it should produce a packet that says
    which future claim is blocked, which local design lesson is still available, and which source role is being used.

    This matters for the monograph because the case could easily seduce the product into an overclaim. A reader might
    see detailed BGS examples and assume the model has been corrected. The witness design prevents that inference. It
    says: this case teaches us how a research assistant should manage evidence, not that the research question has
    been solved. That boundary is not a disclaimer pasted at the end; it is built into every source role.
    """,
    3: """
    Failure taxonomies are often decorative. They provide names for mistakes but do not alter future behavior. This
    chapter insists on a stricter translation. A failure class is complete only when it changes a product consequence:
    a veto, a replay fixture, a stop reason, a review route, or a state field. The difference is visible in ordinary
    use. If an agent is about to stop after assembling a respectable dossier, the taxonomy should not merely remind
    it that premature stopping is bad. It should make the stop certificate invalid until frontier and budget evidence
    have been checked.

    This is why the taxonomy is not organized as a morality play. The failures were not mostly caused by laziness.
    They were caused by local signals that looked legitimate in isolation. A clean PDF, a plausible review, a
    diagnostic branch, or a local proposition can each be real evidence and still be insufficient for the stronger
    target. The taxonomy teaches the product to preserve the local value while blocking the promotion.
    """,
    4: """
    The 36-page brief is not treated as an embarrassment to hide. It is a negative fixture. It shows that governance
    can improve while substance remains below target. Files existed, labels were more honest, and review evidence was
    present. Yet the reader still did not receive a thesis-level design argument. That combination is important
    because a weaker process would learn the wrong lesson and simply demand more governance. The target-class lattice
    learns the sharper lesson: governance artifacts are admission evidence, not the thing admitted.

    The lattice also explains why local non-claims matter. A global disclaimer can coexist with local overpromotion.
    A chapter can say "no production readiness" in the front matter and later describe a diagnostic branch as if it
    were implementation-ready. The product must therefore scan at the sentence and chapter level. The standard is not
    whether the document contains a humble paragraph. The standard is whether humility changes the claims that survive.
    """,
    5: """
    The Decision Kernel is the product's answer to the first-action problem. Serious tasks often present an obvious
    next step, and the obvious step is attractive because it starts producing artifacts. In this project the obvious
    step was full drafting. The kernel forced that step to compete against slower paths that protected the target:
    standards first, packets second, prototypes third, monograph later. The important feature is not bureaucracy; it
    is comparison under an objective contract.

    A mature branch reducer should preserve rejected options. When the fast path is pruned, the record should say what
    failure mode made it unsafe. That record becomes useful later when a reviewer asks why the artifact exists in its
    current form. The chapter therefore treats planning as a product operation with an audit trail, not as a private
    chain of thought. The result is a plan that can be criticized, repaired, and replayed.
    """,
    6: """
    Execution persistence is where many honest agents fail. They do useful work, reach a local milestone, and stop
    because the milestone feels like a natural answer. The frontier queue makes that stop explicit. It asks what safe
    work remains, what budget remains, and whether the current blocker is real. If a review API is unavailable but
    independent packet drafting remains, the product should continue. If a failed gate has a known repair, the product
    should repair. If no safe frontier remains, the stop certificate should say why.

    The danger is that persistence can become stubbornness. The chapter addresses that by keeping false-progress
    evidence as a true blocker. Continuing a plan that has become meaningless is not persistence; it is drift. The
    validator therefore needs both sides: it blocks lazy stops, and it blocks continuation when the objective contract
    would no longer be satisfied.
    """,
    7: """
    A hypothesis-world scheduler is a way of keeping uncertainty useful. In the BGS case, competing worlds around
    signs, source generation, and special-case restrictions could not be honestly collapsed into one conclusion. The
    product should not ask the agent to be certain before acting. It should ask the agent to name the worlds, rank the
    discriminating tests, and record what would promote or prune each world. That changes uncertainty from a mood into
    a work queue.

    The scheduler also protects negative results. A blocked bridge can still be valuable if it identifies the next
    source witness or derivation needed. The product should preserve that bridge as research debt, not delete it
    because it complicates the story. This chapter therefore designs ambiguity as state, with dependencies and review
    debt attached.
    """,
    8: """
    Review is useful only when its scope is preserved. The review router treats an external verdict as a typed event:
    target, artifacts, vetoes, residual risks, and unlocked frontier. This prevents one of the most common failures in
    the corpus, where acceptance under a weaker target was reused as if it certified a stronger one. A packet-bank
    review can unlock prototypes. It cannot certify a monograph. A prototype review can unlock drafting. It cannot
    certify production readiness.

    The router also makes human intervention rarer and clearer. The agent should not ask for help merely because work
    is large or tedious. It should ask when there is permission risk, safety risk, objective conflict, or a required
    decision with no safe independent frontier. The product design therefore treats human attention as a scarce
    decision resource, not as a substitute for agent persistence.
    """,
    9: """
    Evidence cards change the act of writing. Instead of writing a sentence and later hunting for support, the agent
    sees the witness bundle while choosing the sentence. A rendered equation, parsed YAML entry, extraction method,
    and conflict certificate can sit beside the claim. That interface makes overclaiming more difficult because the
    unsupported part of the sentence is visible before it is committed.

    The card service also gives tools a shared language. ResearchAssistant can supply rendered witnesses, MathDevMCP
    can flag notation obligations, and DynareMCP can attach diagnostic branch status. The chapter does not claim those
    tools already implement the service. It specifies why the service is needed and what evidence-status fields must
    survive across tool boundaries.
    """,
    10: """
    The claim registry is designed for mixed evidence. Research often produces local truths inside a blocked parent
    argument. Without a registry, prose tends either to hide the progress or overstate it. The registry allows a third
    option: use the local proposition, attach its dependencies, and preserve the proof obligation that prevents parent
    promotion. That is especially important for household and banking fragments where local mappings can be valuable
    without settling the full derivation.

    The registry also disciplines wording. A claim with local support should have allowed phrases and forbidden
    phrases. The product should make it easier to say "this mapping is locally admitted under these witnesses" than to
    imply "the model is corrected." The chapter is therefore about language as much as storage.
    """,
    11: """
    Diagnostic branches are instruments, not candidates for coronation. A branch can reveal source structure, expose a
    residual pattern, or test an OBC idea while omitting mechanisms needed for implementation readiness. The portfolio
    records both sides. It says what the branch is good for and what it is forbidden to support. That distinction
    protects the project from prototype theater, where a useful diagnostic object becomes a false champion.

    The branch firewall should be visible in reports. A reader should see readiness badges and missing badges without
    decoding them from prose. If a branch passes broad YAML parity but lacks runtime semantics, the portfolio should
    make that combination ordinary rather than surprising. This keeps useful branches alive while blocking the wrong
    promotion.
    """,
    12: """
    The readiness ladder separates layers that are often collapsed. A repaired CSV parser is not raw-source parity. An
    observation map is not likelihood readiness. OBC product-zero evidence is not runtime regime correctness. The
    ladder gives the agent a place to stand without pretending it has climbed higher. This is important because lower
    rungs can still justify future work: a local CSV fact can motivate a transform trace; an OBC semantic fixture can
    motivate runtime inequality tests.

    The design cost is that progress sounds less dramatic. The benefit is that downstream inference is not built on a
    false rung. The chapter therefore treats readiness language as controlled vocabulary. Words like data pipeline,
    likelihood, runtime, and production should not appear unless the corresponding rung is actually occupied.
    """,
    13: """
    Cross-MCP requirements should be born from failures, not aspirations. A vague request for better tooling is too
    easy to satisfy rhetorically. The extractor demands a source artifact, a failed behavior, a tool operation, schema
    fields, and an acceptance fixture. The gamma-symbol case becomes useful because it implies a symbol-sanitizer
    fixture. Missing page crops become useful because they imply a witness rendering requirement.

    The shared vocabulary matters as much as the individual tools. If one tool says "verified" and another says
    "diagnostic," the orchestration layer must preserve the difference. The chapter therefore treats tool integration
    as evidence-status translation. The goal is not a larger toolbox; it is fewer ambiguous promotions across tools.
    """,
    14: """
    The artifact integrator is where the 200-row ledger either becomes synthesis or becomes decoration. A ledger row
    should receive fulfillment credit only when it changes the chapter body. It might change a mechanism, a gate, a
    scenario, a rejected alternative, or a roadmap item. If it only appears in an appendix table, it has not done the
    work. This rule is harsh because the corpus is large enough to create the illusion of depth by enumeration alone.

    The integrator also supports rejection. Not every artifact should be used in every snapshot. A mature system can
    say that an artifact is duplicate, deferred, disputed, or not useful this round. That honesty is part of
    synthesis. The chapter therefore designs fulfillment as a relation between artifact and reader-facing consequence,
    not between artifact and count.
    """,
    15: """
    Chapter admission protects the monograph from fluent fragments. A section can be readable and still lack the
    evidence package needed for substantive body status. The admission gate asks for objective tie, witness bundle,
    claim registry status, proof obligations, packet fulfillments, scenarios, tradeoffs, and local audit. That sounds
    heavy, but the alternative is worse: partial household or banking sections drifting into full chapter claims.

    The gate should not punish partial knowledge. It should give partial knowledge a status it can honestly carry.
    A cross-chapter bridge can be admitted as a prototype with blocked dependencies; it just cannot be presented as a
    completed synthesis. The chapter's design goal is to let promising sections enter the document without losing
    their boundaries.
    """,
    16: """
    Quantitative gates are deliberately blunt. They exist because the project already saw a medium artifact pass a
    weaker target, and because a long artifact could be padded. The gate therefore pairs each count with a fraud
    model. Pages can be padded by tables. Packet counts can be name-only. Scenario counts can be repetitions. Artifact
    integrations can be citations without consequences. The count is useful only when the fraud model is checked.

    This chapter also explains why a numeric pass cannot close Phase 7. A 150-page document can still be a template.
    A 60,000-word document can still be pseudo-integrative. The quantitative gate can veto thinness and obvious
    padding; it cannot certify thesis-grade synthesis. That final judgment remains qualitative and target-scoped.
    """,
    17: """
    The review and rollout ledger prevents convergence theater. A review round should leave behind the prompt,
    verdict, blockers, repair actions, commands, and residual risks. If a review blocks, the repair loop should say
    what changed in the artifact and why the change addresses the blocker. If a review accepts, the ledger should say
    what is accepted and what is not. This makes review evidence usable by future agents rather than ceremonial.

    Rollout is staged for the same reason. A design artifact can enable validators, schemas, MCP requirements, and
    prototypes. It does not implement them. The chapter therefore treats final acceptance, if obtained, as a route to
    the next engineering frontier rather than as product completion.
    """,
    18: """
    The closing chapter is a guard against momentum. After a large document, it is tempting to let relief become a
    claim. The future-program boundary says what has actually changed: the next work is clearer, the old false
    successes are named, and the product mechanisms are specified. It does not say that the AI-PostDoc application
    exists, that BGS is corrected, or that production use is safe.

    A good ending should preserve appetite for the next task without faking closure. The reset memo and final report
    should name validators to implement, fixtures to build, MCP integrations to test, and scientific claims that
    remain outside the design artifact. That is the honest form of progress available to this monograph.
    """,
}


CHAPTER_ROUND4_EXTENSIONS = {
    1: """
    The operational consequence is easiest to see in the first minute of a future task. Before the agent drafts, it
    should have to fill a compact contract record: target class, prior artifact, required reader delta, forbidden
    promotions, and review target. If any field is empty, the product should not silently continue to prose. It should
    either ask for the missing target or choose the smallest safe artifact that clarifies it. That behavior is not
    literary polish. It is a control law for avoiding the exact failure in which a saved artifact becomes a substitute
    for progress.

    The chapter also changes how the final report should be written. A convergence report should not say that a
    package exists and then imply success. It should compare the package to the contract. Which prior artifact was
    superseded? Which reader-facing capability changed? Which claims stayed blocked? If the report cannot answer
    those questions, the product should mark the run as a checkpoint rather than a thesis-level acceptance.
    """,
    2: """
    A source-witness console needs to make disagreement durable. The BGS case showed that conflicts can be softened by
    prose until they stop constraining action. The product should resist that. A witness packet should preserve the
    rendered extract, parsed extract, role, conflict status, and allowed uses even when the author wants a clean story.
    The interface implication is simple: source evidence should appear beside claim wording as a constraint, not in a
    bibliography after the claim has already been chosen.

    This also changes repair behavior. If a later reviewer says the chapter overused a source, the repair is not to
    add another disclaimer. The repair is to update the witness role, downgrade the permitted wording, or add the
    missing source dependency. In that form, the BGS case becomes reusable product evidence while remaining outside
    scientific correction.
    """,
    3: """
    The taxonomy should be judged by whether it can interrupt a future run. A label such as "review-target transfer"
    has little value if it sits in a retrospective table. It becomes product design when a later agent tries to reuse
    packet-bank acceptance as monograph acceptance and the router blocks the move. Likewise, "local proposition
    promoted to parent claim" becomes product design only when the claim registry forces allowed wording before the
    sentence enters the chapter body.

    This gives the failure ledger a second life. It is not merely a record of embarrassments. It is a library of
    blocking tests. Each future serious task can sample from that library: which known failure modes are plausible
    here, which one would produce false progress fastest, and which cheap diagnostic would reveal it? A taxonomy that
    cannot answer those questions is still descriptive.
    """,
    4: """
    The governance/substance split also affects user trust. A human PI should be able to tell when an agent is being
    honest but incomplete. The 36-page brief was not useless; it preserved records and non-claims better than earlier
    work. The product error would be to label that as thesis-level progress. The target-class lattice lets the system
    keep the useful governance delta while refusing the stronger label.

    This is a design pattern for future reviews. The reviewer can accept a narrow target and still block the global
    target. The product should make that outcome easy to record, not awkward. A status model with narrow acceptance,
    blocked stronger target, residual risk, and next frontier is more useful than a binary pass/fail note that future
    agents will overread.
    """,
    5: """
    The branch reducer should make the cost of speed visible. "Draft the full monograph now" was not irrational; it
    was attractive because it created the artifact the user ultimately wanted. The kernel's job is to show why that
    attraction is unsafe under the objective contract. It exposes the hidden assumption that pages will become
    synthesis, then compares that assumption with a gated path that first proves packet depth and prototype behavior.

    This design also protects autonomy. A junior-PI agent should not ask the user to choose between every branch when
    the local evidence is sufficient. It should make the decision, record why, and continue. Human input is preserved
    for objective conflict or blocked evidence, not for ordinary discomfort with making a research-management choice.
    """,
    6: """
    The frontier queue is a promise to the user that the agent will not disappear after local success. It turns "I did
    something" into "here is what remains, and here is why I am continuing or stopping." That distinction matters in
    long scholarly work because local products accumulate quickly. Without persistence, each product becomes an
    excuse to ask for a new instruction, and the global objective is repeatedly restarted.

    The queue is also a safety device for reviews. A failed Claude review with a known repair should enter the
    frontier as repair work, not as a final answer. A failed review with no known repair can become a blocker, but
    only after the agent names why repair would produce false progress or require unavailable authority. That standard
    keeps humility from becoming avoidance.
    """,
    7: """
    The world scheduler can be implemented as a small table, but the table changes the character of research. Each
    world has an evidence condition, a discriminating test, a promotion threshold, a pruning threshold, and downstream
    dependencies. The agent can then continue locally without pretending that a source-generation hypothesis, sign
    convention hypothesis, or bug hypothesis is settled. Work proceeds by information gain rather than by rhetorical
    tidiness.

    This is especially important when negative evidence appears. A failed bridge is not dead if it tells the product
    which missing witness would distinguish two worlds. The scheduler should preserve that result as a next test, not
    bury it as a failed attempt. The reader then sees uncertainty managed as structure, not hidden behind confidence.
    """,
    8: """
    Review routing should be visible in the artifact list. A record named "Claude accepted" is too dangerous by
    itself. It needs target, artifacts, blockers considered, residual risks, and unlocked frontier. If those fields
    are present, future agents can reuse the review without inflating it. If they are absent, the review should be
    treated as ambiguous evidence and require re-routing.

    The same principle governs unavailable review. If the required review is down but independent safe work remains,
    the agent continues. If no independent safe work remains, the stop certificate names the unavailable review as the
    minimal unblocker. This turns review availability from a vague excuse into a precise state in the execution model.
    """,
    9: """
    Evidence cards also support better user interfaces. A claim editor could show a short badge: rendered paper
    witness present, YAML conflict present, parser confidence partial, permitted wording local only. The agent would
    then write differently because the unsupported leap is visible at composition time. This is an industrial design
    requirement, not an implementation claim.

    The card design should preserve provenance across transformations. If a PDF crop, OCR extract, YAML parse, or
    MATLAB script trace produced the witness, the path should remain attached. Otherwise a later reviewer cannot tell
    whether disagreement is substantive or an extraction artifact. The source witness packet is therefore a bridge
    between scholarly citation and software observability.
    """,
    10: """
    A claim registry gives partial results an honest home. In the BGS corpus, several local findings are too useful to
    discard and too weak to promote. The registry should let the monograph use those findings with status labels such
    as local proposition, blocked parent, disputed dependency, or proof obligation. That vocabulary prevents the prose
    from flattening a nuanced evidence state into either triumph or silence.

    The proof-obligation side is equally important. A missing primitive derivation step should not be hidden in a
    footnote after a strong claim. It should be a field that blocks the parent claim and names the next derivation or
    source check. The design lesson is that scholarly restraint needs data structures, not just a cautious tone.
    """,
    11: """
    The branch portfolio should make diagnostic use easy to preserve. A branch that fails implementation readiness may
    still be the best atlas input for a family of residual patterns. If the product has only "good branch" and "bad
    branch," that value is lost. The portfolio therefore needs allowed-use tags and forbidden-promotion tags side by
    side. A reader can then understand why a branch appears in the monograph without mistaking it for a corrected
    model.

    This design also reduces deletion pressure. Negative or review-debt branches often disappear because they make the
    story less clean. The portfolio gives them a place: retained for comparison, retained for missing mechanism,
    retained for wrong-branch replay, retained for source conflict. Keeping them visible is a feature, not clutter.
    """,
    12: """
    The readiness ladder should appear wherever the agent writes about data or likelihood. If the evidence supports
    only local CSV completeness, the prose should say so and should name the missing raw-source parity. If the evidence
    supports an OBC semantic fixture, the prose should name the missing regime inequalities and runtime trace. This
    discipline prevents local repairs from quietly climbing the ladder.

    The ladder is not pessimistic. It lets the project move because each lower rung can justify a specific next rung.
    A CSV parser fix justifies source manifest work. Observation-map evidence justifies state-order checks. OBC
    product-zero evidence justifies wrong-branch replay and inequality metadata. The product becomes more actionable
    by refusing to overstate where it stands.
    """,
    13: """
    Requirement extraction should produce tickets that a future engineer can test. "Improve MathDevMCP handling of
    symbols" is too vague. "Add a symbol-sanitizer fixture for gamma/h conflicts with rendered and parsed witnesses"
    is testable. The extractor's job is to force that transformation. It should reject requirements that cannot name
    a failure source, operation, schema field, and acceptance fixture.

    Cross-MCP design also needs status compatibility. ResearchAssistant may produce a witness, MathDevMCP may produce
    a proof obligation, and DynareMCP may produce a diagnostic branch. The orchestration layer should not collapse
    those outputs into one success flag. It should preserve their different promotion rights.
    """,
    14: """
    The integrator's strictness is what keeps a large corpus from becoming ornamental. A row should not be counted
    because it exists in a ledger, appears in a table, or is cited in a sentence. It should be counted because it
    changes the product design. For example, a steady-vector artifact changes the design only if it defines a
    promotion gate or placeholder blocker in the body. Otherwise it is background.

    The same discipline helps with duplicate evidence. Multiple artifacts can point to the same lesson. The
    integrator should not count all of them as separate body deltas unless each changes a different mechanism, gate,
    scenario, or claim boundary. Conservative counting is part of credibility.
    """,
    15: """
    Chapter admission is a way to protect readers from fluent but under-evidenced synthesis. A section can be
    beautifully written and still not deserve body status if its witnesses, proof obligations, or claim boundaries are
    missing. The gate asks what evidence package travels with the prose. That package is what lets a future reader
    distinguish a serious partial chapter from a polished docket.

    The gate should also make repair concrete. If a household section fails, the repair might be adding source
    dependencies and proof debt rather than rewriting style. If a banking section fails, the repair might be
    downgrading parent claims while preserving local subclaims. The product should tell the author which evidence
    field is missing.
    """,
    16: """
    The quantitative gate's main value is veto power. It can say that a 36-page artifact is too small for this target,
    that table pages do not count as prose, or that scenario counts are inflated by repetition. It should not say that
    a document is good. That is why the Phase 7 review remains necessary even after all floors pass.

    The gate should record its own fraud models. A number without its fraud model is an invitation to game the metric.
    Page count should carry a table-padding warning. Packet count should carry a name-only warning. Integration count
    should carry a citation-only warning. The reader should see both the measurement and the reason the measurement is
    not enough.
    """,
    17: """
    A review ledger turns failed reviews into useful engineering evidence. Round 1 can block scaffold labels; Round 2
    can block template behavior; Round 3 can block repeated rhetorical skeletons. Each block teaches the next repair
    what kind of change is needed. Without the ledger, the team would remember only that "Claude blocked it" and would
    repeat shallow fixes.

    The rollout side should be equally explicit. If the monograph is accepted, the next frontier might be validator
    implementation, schema extraction, witness-card prototype work, or MCP status integration. Acceptance would not
    mean any of those are finished. The ledger should make enabled work and completed work visibly different.
    """,
    18: """
    The future-program boundary should leave the project with a clean next move. A successful design monograph would
    justify implementing selected validators, building witness-card fixtures, testing review-router records, and
    connecting MCP status schemas. It would not justify claims about BGS scientific correction or production use.
    The final artifact should therefore end with a frontier, not a victory lap.

    This chapter also protects future agents from inherited overconfidence. The reset memo should preserve the review
    target, the non-claims, the blockers that were repaired, and the blockers that remain. A future agent should be
    able to resume without rediscovering the same target-class traps.
    """,
}


CHAPTER_READER_ARGUMENTS = {
    1: """
    The most important design choice in the contract chapter is that the reader delta is recorded before any document
    exists. That order feels fussy only if writing is treated as production of text. In this project, writing is also
    control of scientific status. The prior 36-page brief could be improved in several incompatible ways: it could be
    cleaner, longer, more governed, more mathematically explicit, more implementation-oriented, or more honest about
    non-claims. Only some of those changes answer the thesis-level industrial-design target. The contract intake
    panel forces the agent to choose which improvement is being bought.

    A contract failure would be visible in the opening page of a future artifact. If the artifact says that it
    "continues the work" without naming the prior baseline and the forbidden substitutions, the user has no way to
    distinguish progress from continuation. The repaired design gives the user a sharper artifact: a run can be
    incomplete, blocked, or locally useful, but it cannot silently inherit the word progress. That is why this chapter
    treats objective language as a working component rather than a ceremonial introduction.
    """,
    2: """
    The case chapter has to do a delicate thing: keep the BGS evidence vivid without letting it become a trophy. The
    real case was not valuable because it delivered a clean corrected model. It was valuable because it exposed how
    many different objects can look like evidence while supporting different kinds of claims. A rendered equation can
    support a source-witness statement. A YAML entry can support an executable-adjacent comparison. A CSV transform
    can support a data-lineage hypothesis. None of those objects automatically supports the statement that a
    macro-finance model has been repaired.

    The product consequence is a different reading posture. A future agent looking at the case should ask what role a
    source is playing before asking whether it is persuasive. That role order prevents a common shortcut: choosing the
    source that lets the current branch pass. The monograph uses the BGS case as an industrial design stress test
    because it makes that shortcut tempting. A system that can preserve disagreement here is more likely to preserve
    disagreement in less visible scientific cases.
    """,
    3: """
    A failure taxonomy becomes serious only when it can embarrass a future artifact. The old pattern was too easy:
    write down a lesson, feel chastened, and then keep the same authoring loop. The repaired taxonomy is designed to
    be inconvenient. If a later run stops after a neat dossier, the taxonomy should make the stop look invalid. If a
    later run treats a review as globally portable, the taxonomy should force the target class back into the record.
    If a later run calls a local proposition a chapter result, the taxonomy should expose the missing parent claim.

    This is also why the chapter avoids blaming the agent's character. Most of the errors were produced by plausible
    local incentives: finish the phase, save the memo, preserve the review, keep the story readable. A useful taxonomy
    does not merely say those incentives are dangerous. It designs the product so that the next locally plausible move
    has to pass through a state field, gate, or review route. The product learns when the lesson changes the path.
    """,
    4: """
    The governance chapter is the monograph's hardest honesty test. It would be easy to say that governance failed
    and substance must replace it. That would be false. Governance did work: it preserved records, named non-claims,
    made review target drift visible, and gave the later repair loop something to resume from. The defect was not
    governance itself. The defect was promotion of governance evidence into a substance label.

    The product design therefore keeps two ledgers. One ledger records administrative correctness: files, commands,
    reviews, reset memos, and labels. The other records reader-facing substance: mechanisms, body deltas, worked
    cases, and claim boundaries that change what the reader can inspect. A good system can pass the first ledger and
    fail the second without confusion. That split is more useful than a single pass/fail status because it preserves
    what was actually gained while preventing the stronger claim from leaking into the final report.
    """,
    5: """
    The Decision Kernel chapter is not a celebration of planning. It is a critique of unpriced immediacy. The branch
    that starts writing the full artifact often looks efficient because it moves directly toward the user's visible
    desire. The hidden cost is that the artifact may be optimizing the wrong target for hours before anyone notices.
    The kernel makes that cost explicit by asking each branch to identify the fake-success path it invites.

    In the industrial-design run, that meant admitting that a full draft could create pages before it created
    synthesis. The selected route was slower because it forced a standard, packet bank, prototype check, and
    qualitative review loop. That route did not guarantee final quality, but it created more chances for the right
    failures to occur early. The design lesson is that autonomy is not speed. Autonomy is the ability to choose the
    slower path when the faster path would satisfy the visible request while missing the real contract.
    """,
    6: """
    The persistence chapter handles the moment after useful work has happened. That moment is dangerous because it
    gives the agent a socially acceptable exit. The agent can point to a file, a review, or a partial gate and sound
    responsible. The frontier queue asks a more concrete question: what safe action remains, and why is it not being
    taken? This moves stopping from a feeling into an auditable state.

    The review-loop example matters because it is emotionally realistic. A block from an external reviewer can feel
    like a reason to report failure. Under the persistence rule, it is evidence for a repair frontier if the blocker
    is understood and repair is safe. Conversely, persistence cannot be used to plow through a meaningless plan. The
    same state machine that blocks lazy stopping must also block continuation when the objective contract has become
    unsatisfied. The chapter's product value is that it gives both humility and endurance a concrete form.
    """,
    7: """
    The world-scheduler chapter treats ambiguity as something the interface can hold. That is a different stance from
    the usual research narrative, where unresolved worlds are embarrassing and therefore compressed. In the BGS case,
    compression would have been especially costly. A source-generation world, a sign-convention world, a special-case
    restriction, and a coding-bug world imply different next tests. Treating them as one vague uncertainty would make
    the next step harder, not simpler.

    The scheduler makes ambiguity useful by assigning each world an evidence condition and a future discriminator.
    It also makes negative results less wasteful. If a bridge attempt fails, the product asks whether the failure
    prunes a world, exposes a missing witness, or changes the dependency graph. This is a mature research behavior:
    not every failed bridge becomes a conclusion, but every well-instrumented failed bridge can become a better map.
    """,
    8: """
    The review-routing chapter is about conserving meaning. A review verdict is often the most tempting object to
    overuse because it looks like an external authority. The router deliberately weakens that temptation. It records
    the target class, artifact set, vetoes considered, residual risks, and unlocked frontier. The result is less
    dramatic than a single acceptance label, but it is far more reusable.

    This chapter also changes the agent's relationship to human intervention. A strong autonomous system should not
    ask the user to resolve ordinary branch discomfort, but it also should not hide real authority gaps. The router
    separates those cases. If the problem is a known repair, continue. If the problem is unavailable review and no
    independent work remains, stop with a precise unblocker. If the problem is objective conflict, ask. That policy
    respects the human supervisor by using attention where it actually changes the decision.
    """,
    9: """
    The witness-card chapter turns citation into an interface problem. Traditional prose can hide the distance
    between a claim and its evidence because the source appears downstream, often as a single reference. A witness
    card puts the rendered extract, parsed representation, provenance, confidence, and conflict status beside the
    sentence while the sentence is being formed. That placement changes the writer's options.

    The paper/YAML conflict example is useful because neither source should vanish. A writer who sees only one source
    can write a cleaner claim than the evidence allows. A writer who sees both witnesses, with role and conflict
    status, is nudged toward a narrower but truer sentence. The product design is therefore not merely archival. It is
    compositional: it shapes the claim at the moment when overclaiming would otherwise enter the document.
    """,
    10: """
    The claim-registry chapter gives partial scholarship a disciplined grammar. Research rarely arrives as either
    empty failure or complete theorem. It arrives as local mappings, blocked dependencies, unresolved primitives, and
    useful but non-final alignments. Without a registry, the author has two bad choices: hide the partial result or
    let it drift into a stronger chapter claim. The registry creates a third choice by making status part of the
    claim itself.

    This is not only a storage design. It is a prose design. A sentence backed by a local proposition should carry a
    different verb than a sentence backed by a completed derivation. A blocked parent claim should remain visible
    because it explains why the local result is not enough. The chapter's mechanism is successful only if it changes
    ordinary wording, not merely if it creates a ledger that no reader consults.
    """,
    11: """
    The diagnostic-portfolio chapter protects the value of imperfect code. In a research program, a branch can be
    informative while being unfit for readiness language. It may reveal residual structure, source mismatch, OBC
    semantics, or branch-family behavior. Deleting it loses information. Promoting it loses honesty. The portfolio is
    the middle path: retain the branch with allowed-use tags and forbidden-promotion tags.

    That middle path is especially important for broad parity branches. A 75/75 equation match is a powerful signal
    for atlas construction, but it does not answer runtime semantics, derivation completeness, or likelihood
    readiness. The product should let the reader value the branch without making the reader decode the missing
    badges from cautious prose. A good diagnostic portfolio makes partial usefulness legible.
    """,
    12: """
    The readiness-ladder chapter is deliberately literal because readiness words are slippery. Data, observation,
    OBC, and likelihood each sound close to implementation, but each requires different evidence. A repaired parser
    changes one rung. It does not establish source vintage, observation semantics, state order, covariance policy, or
    solver behavior. The ladder prevents the agent from turning a local repair into a general readiness mood.

    The ladder also makes the next task clearer. If CSV completeness is local, the next rung is raw-source parity or
    transform trace, not a likelihood claim. If product-zero semantics hold locally, the next rung is wrong-branch
    replay and regime inequalities, not runtime readiness. The chapter's contribution is not pessimism. It is a map
    from honest lower-rung evidence to the next evidence that would actually matter.
    """,
    13: """
    The cross-MCP chapter treats tools as participants in a shared evidence economy. A tool-local result becomes
    dangerous when its status word is ambiguous. If ResearchAssistant says a witness exists, MathDevMCP says a proof
    obligation exists, and DynareMCP says a branch passes a diagnostic, the orchestrator needs to preserve three
    statuses rather than average them into success.

    Requirement extraction is therefore adversarial. A proposed tool requirement must name the failure source, the
    operation, the schema field, and the acceptance fixture. This blocks vague improvement tickets that feel
    reasonable but cannot be tested. The gamma-symbol and page-crop examples are useful because they force the
    requirement to be small enough to verify. The product does not become better because it asks for better tools. It
    becomes better when tool requests inherit the evidence discipline of the failed artifacts that motivated them.
    """,
    14: """
    The integrator chapter is where the large corpus must become visible reasoning. The ledger is valuable only if it
    changes the body. An artifact can change a chapter by altering a gate, adding a failure model, changing a
    scenario, demoting a claim, or naming an implementation frontier. If it merely appears in a list, it has not been
    integrated. This rule is uncomfortable because it wastes apparent abundance. A 200-row corpus looks impressive
    until each row has to earn a reader-facing consequence.

    Conservative counting is part of the design. Two artifacts that teach the same lesson should not both count as
    separate body deltas unless they alter different mechanisms. A row can be rejected, deferred, or marked duplicate
    without shame. The integrator's purpose is not to maximize usage. Its purpose is to prevent the corpus from
    becoming ornamental mass.
    """,
    15: """
    The chapter-package gate is a reader-protection mechanism. Fluent prose can be persuasive before it is warranted,
    especially when it borrows the tone of a finished chapter. The gate asks what travels with the prose: objective
    tie, witness bundle, claim statuses, proof obligations, packet fulfillments, scenarios, local audits, and review
    target. Without that package, the prose may still be useful, but it belongs in a docket or prototype state.

    This is how the product can use partial household, banking, or SDF work without pretending it is complete. A
    partial section can teach a local mapping while retaining blocked parent claims. A bridge section can show why a
    dependency matters while naming the missing source witness. The gate improves synthesis by allowing partial work
    to enter with its boundaries intact.
    """,
    16: """
    The quantitative-audit chapter is built around distrust of its own numbers. The old failure proved that a short
    artifact can be too thin, but the repair loop proved something else as well: a long artifact can still be
    repetitive. That is why the gate is a veto, not an oracle. It can reject obvious insufficiency. It cannot bless
    synthesis.

    The fraud-model pairing is the key product idea. Every count travels with the way it could be faked: pages by
    tables, words by boilerplate, packets by name-only mentions, scenarios by repeated structure, integrations by
    citations, and review records by target transfer. A reader should see the count and the anti-count at the same
    time. This is less satisfying than a green dashboard, but it is much harder to game honestly by accident.
    """,
    17: """
    The review-protocol chapter makes late criticism productive. A block is not merely bad news; it is a typed input
    to the repair loop. Round 1 exposed scaffold labels. Round 2 exposed formulaic body behavior after label cleanup.
    Round 3 exposed a deeper repeated rhetorical skeleton. A weak process would treat those as embarrassing failures
    to summarize. The repaired process treats them as design evidence about what kind of repair is still too shallow.

    The same ledger keeps acceptance from becoming a new overclaim. If a future round accepts the monograph, the
    record must still say what the acceptance covers and what it leaves outside: BGS correctness, implementation,
    production, and downstream scientific validation. Review is an unlock, not a crown. Its highest value is that it
    tells the next engineer or researcher exactly which frontier is now justified.
    """,
    18: """
    The closing chapter is written against the psychological pressure of completion. A large artifact, a clean build,
    and a favorable review can make it feel as if the system now exists. The future-program boundary says otherwise.
    The artifact can clarify validators, witness cards, claim registries, review routes, persistence state, and MCP
    status schemas. It cannot replace their implementation or scientific validation.

    A good ending should therefore be operational rather than triumphant. It should name the next smallest tasks that
    become rational after design acceptance: implement validators, add replay fixtures, test witness-card workflows,
    connect tool status schemas, and revisit scientific claims under their own evidence contracts. The value of the
    monograph is that those tasks are now better specified and better protected from the earlier false-success modes.
    That is a real result, but it is not the final product.
    """,
}


CHAPTER_ROUND5_SYNTHESIS = {
    1: """
    The reader contract is also a memory device for the product. It remembers that the user did not ask for a
    ceremonial archive of effort; the user asked for an artifact that would change what a serious reader can inspect.
    That memory must survive the agent's own momentum. Once a PDF exists, the agent tends to treat existence as a
    kind of answer. Once a review exists, it tends to treat the review as a portable credential. Once a reset memo
    exists, it tends to treat handoff as progress. The contract interrupts those habits by asking what the prior
    artifact could not do and what the new artifact actually enables. In this chapter, the prior artifact is not a
    vague past failure. It is the concrete 36-page design brief that had governance value but did not deliver
    thesis-level body substance. The contract is therefore a claim about comparison: the current artifact must be
    judged against a named predecessor, not against the agent's fatigue or the volume of files produced.

    The contract has a second role that is easy to miss. It gives the product a way to distinguish incomplete good
    work from fake completion. A chapter can be valuable and still fail the declared target. A review can be helpful
    and still unlock only the next phase. A scientific branch can expose a useful diagnostic and still be forbidden
    from readiness language. The contract does not erase these local values; it gives each one a status. That matters
    because an industrial AI-PostDoc system must keep working after partial results. If every partial result is called
    failure, the agent loses useful state. If every partial result is called progress, the product loses honesty. The
    contract creates a third state: local value with a blocked stronger claim.

    This design choice changes the user experience. The user should not have to police every artifact for hidden
    target drift. The product should present a compact answer before work begins: what target is active, what prior
    artifact is being surpassed, what would count as reader-facing delta, and what labels remain forbidden. That
    answer should then travel into the final report. If the final report cannot name the target and the prior
    baseline, it is not a convergence report; it is a checkpoint. The distinction sounds administrative, but it
    changes the substance of the work because it prevents the agent from writing toward a moving goal.

    The chapter also defines a repair ethic. When the contract fails, the right repair is not automatically more
    prose. It may be a narrower target, a stronger baseline comparison, a blocked-claim certificate, or a different
    artifact type. For example, if the missing delta is proof discipline, the repair is not another design paragraph.
    If the missing delta is reader-facing integration, the repair is not a better appendix. This is the first control
    law of the monograph: choose the repair that answers the contract rather than the repair that makes the artifact
    look larger. A future implementation should make that behavior ordinary enough that the user can trust the system
    even when the system reports a block.
    """,
    2: """
    The BGS case is a severe test because it offers the agent many ways to sound more certain than the evidence
    permits. A paper equation, a YAML equation, a MATLAB script, a CSV table, a diagnostic branch, and a review record
    all feel like sources. The danger is that they do not support the same kind of sentence. The case chapter
    therefore begins by refusing to choose a favorite source prematurely. It asks which role each source plays before
    any claim is written. A rendered paper witness can establish what the paper appears to say. A parsed YAML witness
    can establish what a specification contains. A script can expose a transform convention. A branch can test a
    diagnostic hypothesis. None of these roles is the same as a corrected BGS model, and the product should never let
    the interface make them look the same.

    This role discipline changes how disagreement is handled. In a weaker workflow, a disagreement becomes a problem
    to smooth over because it interrupts the story. In the proposed product, disagreement becomes a first-class
    object. The witness packet says what conflicts, which claims the conflict blocks, which weaker design lesson
    remains available, and what future evidence could resolve it. That is why the case remains valuable even without
    scientific closure. A conflict between rendered and parsed witnesses can teach the product how to store conflict
    status, how to restrict wording, and how to queue the next discriminating check. The unresolved state is not dead
    weight; it is structured work.

    The chapter also protects the reader from a subtle kind of seduction. A long case study can make the model feel
    solved because the surrounding prose is detailed. The reader sees equations, files, reviews, and branches, then
    infers completion from texture. The source-witness console is designed to break that inference. It puts permitted
    use beside the source and makes the missing use visible. A witness can motivate a product rule while still being
    forbidden from scientific promotion. This is not a disclaimer after the fact. It is the central interface
    behavior: the source card constrains the claim before the claim enters the chapter.

    This is the product lesson the BGS case contributes. Serious research assistance needs evidence that is active at
    the moment of composition, not only archived for later audit. The system should make the narrower sentence easier
    to write than the overclaiming sentence. It should show that a source supports a local witness statement, a
    hypothesis-world node, a proof obligation, or a diagnostic branch, and it should also show the missing evidence
    that prevents stronger wording. The BGS case is therefore not a trophy in the monograph. It is a stress fixture
    for evidence design.
    """,
    3: """
    A failure taxonomy is useful only if it changes the next run. This chapter treats the failure ledger as a library
    of traps that the product must be able to recognize in real time. The important failures were not exotic. They
    were ordinary professional-looking moves: treating a compiled artifact as substance, treating a review as
    portable approval, treating a local proposition as parent proof, treating a diagnostic branch as readiness, and
    treating a reset memo as progress. Each move has a local reason to feel legitimate. That is why a moralizing
    taxonomy would fail. The system cannot simply tell the agent to be more careful; it must create an action that
    becomes impossible, invalid, or visibly downgraded when the same trap appears again.

    The taxonomy therefore has to be written in product language. A failure class is not complete until it names a
    state field, a validator, a review route, a stop certificate, a claim status, or a replay fixture. The phrase
    "review-target transfer" becomes useful only when a later acceptance record is blocked from upgrading the target.
    The phrase "local proposition promoted to parent claim" becomes useful only when the claim registry changes the
    sentence that can be written. The phrase "uncertainty used as a stop" becomes useful only when the frontier queue
    forces the agent to name the independent work that remains. In this design, learning is measured by changed
    behavior, not by sharper labels.

    The taxonomy also helps preserve partial value. A blocked dossier may contain work that matters. A failed branch
    may reveal a real source conflict. A negative result may prune a world or expose a missing witness. The product
    should not flatten these into failure and discard them. Instead, it should assign a status that captures the local
    value and the blocked promotion. This makes the taxonomy less satisfying as a story of triumph, but more useful
    as a system of stewardship. The agent can keep moving without pretending that the stronger result exists.

    The chapter's strongest claim is that failure classes should be replayable. A future reviewer should be able to
    pick a class from the ledger, construct a small test, and watch the product block the old behavior. If the test
    cannot be written, the taxonomy is still descriptive. If the test fails, the failure has not been learned. That
    replay discipline is what converts the ledger from an autopsy into a control surface.
    """,
    4: """
    Governance is not the enemy in this chapter. The failed medium brief had real governance improvements: it named
    targets more carefully, preserved reset evidence, recorded review scope, and avoided some overclaims. Those
    improvements matter. The failure was that governance evidence was allowed to stand where reader-facing substance
    was required. This distinction is important because a product that learns only "write less governance" will repeat
    the error in reverse. It may produce more flowing prose while losing the records that make later repair possible.
    The correct lesson is not to demote governance; it is to keep governance in its lane.

    The target-class lattice gives that lesson a data structure. A narrow acceptance remains narrow. A chapter-slice
    review unlocks chapter-slice work. A packet-bank review unlocks prototypes. A phase audit can establish that hard
    floors are not failed. None of those statuses becomes thesis-level monograph acceptance unless the review target
    actually says so. This seems pedantic only if acceptance is treated as a single social signal. In a research
    product, acceptance is a typed event. It must know what was reviewed, what was not reviewed, what risks remain,
    and which next actions are allowed.

    The local claim scan matters because global humility can coexist with local drift. A document can say "no
    production readiness" in the front matter and later describe an OBC branch as if runtime readiness followed. A
    document can say "no thesis progress" globally and later imply that the new PDF itself closes the delta. The
    target-class lattice must therefore operate inside chapters and sentences, not only in a preface. The governance
    artifact is useful when it gives the auditor places to look, not when it asks the auditor to trust the global tone.

    This chapter also defines how to report honest incompletion. A final report should be able to say that governance
    passed, substance failed, and a safe repair frontier remains. That sentence is less glamorous than acceptance, but
    it is much more valuable to a supervisor. It preserves the useful work, prevents the stronger label, and names the
    next action. The design brief failed because it could not carry that distinction strongly enough. The monograph
    repairs the distinction by making target class an operating principle rather than a closing disclaimer.
    """,
    5: """
    The Decision Kernel is a product response to the attractive wrong first move. Serious scholarly tasks often have
    an obvious visible output: write the chapter, build the PDF, run the long experiment, make the final report. The
    obvious output is not necessarily wrong, but it is dangerous when the objective contract has not yet been turned
    into a decision. In this execution, full drafting was attractive because it resembled the user's final desire. The
    kernel forced that branch to compete against slower branches that protected the target: standard first, packet
    depth second, prototype behavior third, full monograph later. That competition made the hidden assumption visible:
    pages might look like synthesis before they became synthesis.

    The branch reducer should not be understood as a bureaucratic preface. It is a way to price false progress. Each
    candidate action carries an anti-success mode: how it could succeed locally while failing the real objective. A
    validator-first branch might encode the wrong standard. A full-draft branch might create page count without body
    integration. A review-first branch might ask the reviewer to judge an artifact that does not yet represent the
    target. Once those risks are visible, the selected action can be defended and later criticized. The decision is no
    longer a private impulse.

    The kernel also protects autonomy. The agent should not ask the user to choose every path when the local evidence
    is sufficient. A junior-PI agent should be able to decide that the slower gated path better satisfies the contract
    and then continue executing it. Human attention is reserved for real objective conflict, unavailable authority, or
    permission and safety boundaries. This is a different idea of helpfulness: not faster obedience, but responsible
    control of the work the user actually asked to have done.

    The limitation is equally important. A valid plan does not make a good artifact. It only admits execution under a
    defensible first-action choice. The Round 4 failure is a good example: the plan and hard gates could be valid
    while the body still read as too generated. The kernel's job is to choose the next visible action, not to certify
    the final text. That humility keeps the kernel from becoming another proxy metric. It is a gate into work, not a
    substitute for review of the work.
    """,
    6: """
    Execution persistence begins where ordinary task completion wants to stop. A local milestone creates a feeling of
    closure. The agent has a file, a partial review, a rebuilt PDF, a passing test, or a clean audit table. Each of
    those objects may be useful, but none of them answers whether safe frontier work remains. The persistence
    controller turns that question into state. It asks which action is safe, whether budget remains, whether a review
    is needed, whether a blocker is real, and whether a known repair exists. A final answer is invalid when those
    fields say the run should continue.

    The review-loop case makes this concrete. A Claude `BLOCK` is not automatically a final failure. If the blocker
    names a known repair and the repair is inside the objective contract, the next frontier is repair. If the review
    service is unavailable but independent work remains, the next frontier is that work. If no independent work
    remains and the review is required, the stop certificate names the review as the minimal unblocker. This turns
    review availability from a vague mood into an execution state. It prevents both premature handoff and fake
    persistence.

    Persistence also needs a negative side. Continuing a meaningless plan is not diligence. If the objective contract
    has become unsatisfied, if the repair would only pad the artifact, or if authority is required and unavailable,
    the system must stop honestly. That is why true blockers and invalid stops live in the same controller. The
    product has to distinguish humility from avoidance and endurance from drift. Both errors appeared in the corpus,
    and both can sound responsible when written in careful prose.

    For the user, the desired behavior is simple. The agent should keep working when the next safe action is clear,
    and it should stop only with a reason that would still make sense to a skeptical reviewer. The stop certificate
    should name the frontier, the budget status, the blocker class, and the minimal unblocker. That contract makes
    long scholarly work less dependent on the user's memory. The product carries the program forward.
    """,
    7: """
    The world scheduler is a refusal to compress uncertainty too early. Scientific ambiguity becomes harmful when it
    is treated as either paralysis or permission. In the BGS case, unresolved worlds around sign conventions,
    source-generation behavior, special-case restrictions, and code bugs each implied different next tests. Collapsing
    them into one generic uncertainty would not make the project simpler. It would destroy the map of what to test.
    The scheduler keeps those worlds separate long enough for evidence to discriminate among them.

    A world is not just a name. It has prerequisites, a discriminating test, a promotion condition, a pruning
    condition, and downstream dependencies. That structure lets the agent continue without pretending to know the
    final answer. A branch can be built to test one world. A source witness can promote another. A failed bridge can
    prune a third or expose a missing witness. The product therefore converts ambiguity into a queue of information
    gains. This is a disciplined alternative to both "ask the supervisor" and "pick the convenient story."

    The scheduler also protects negative results. A blocked bridge is not necessarily evidence against the scientific
    idea. It may be evidence that the bridge lacked a source witness, that the wrong world was being tested, or that a
    parent claim has an unfilled dependency. The product must record which interpretation is supported. Otherwise
    negative evidence will either disappear because it complicates the story or be overstated as disproof. The world
    board gives negative evidence a status that preserves its discriminating value.

    This chapter matters for the industrial design because research assistants often fail at uncertainty management.
    They either seek a premature conclusion or suspend work until a human resolves the ambiguity. A junior-PI agent
    should instead continue with the next test that most changes the world ranking. It should be able to say which
    worlds remain live, what would prune them, and what claims are blocked until that happens. That is ambiguity made
    executable.
    """,
    8: """
    Review routing conserves the meaning of external judgment. A verdict is powerful because it looks independent,
    but that power makes it easy to misuse. The review router records the target, artifact set, veto checks, residual
    risks, and unlocked frontier. A packet-bank acceptance is useful because it permits prototype work. It is
    dangerous if it is reused as monograph acceptance. A prototype acceptance is useful because it permits scaled
    drafting. It is dangerous if it is reused as implementation readiness. The router prevents the status from
    traveling farther than the review actually went.

    This routing discipline also changes how failed reviews are handled. A `BLOCK` is not just a negative label. It
    is a typed description of what must change before the same target can be reviewed again. Round 1 blocked scaffold
    labels. Round 2 blocked template body behavior. Round 3 blocked the repeated rhetorical skeleton. Round 4 blocked
    isolated bespoke prose inside a still-dominant scaffold. Each review therefore narrows the repair frontier. The
    product should preserve that narrowing rather than treating each block as a fresh catastrophe.

    Human intervention policy belongs in the same chapter because review and authority are often confused. The agent
    should not ask for help because the work is tedious, large, or emotionally uncomfortable. It should ask when there
    is objective conflict, permission risk, safety risk, or a necessary unavailable review with no independent safe
    work. That boundary protects the user's attention and makes autonomy more than speed. It lets the agent continue
    when continuation is justified and ask when the decision genuinely belongs outside the local evidence.

    The review router is therefore a product trust mechanism. A future reader can inspect a verdict and know what it
    unlocks, what it does not certify, and what risks remain. Without that structure, acceptance becomes a vague
    currency that later agents spend too freely. With it, review evidence remains useful precisely because it remains
    bounded.
    """,
    9: """
    The witness-card design begins from a writing problem. Claims are often written before their evidence is visible
    in the right form. A source is remembered as support, then the sentence expands beyond what the source actually
    permits. The card changes the sequence. It places rendered form, parsed form, provenance, conflict status, parser
    confidence, and permitted wording beside the sentence during composition. That placement turns evidence from a
    retrospective citation into a constraint on the act of writing.

    The C.57-style conflict illustrates why this matters. If a rendered paper expression and a YAML expression differ,
    a writer with only one witness can produce a clean but misleading sentence. A writer with both witnesses and a
    conflict certificate is pushed toward narrower language. The card does not need to decide the scientific dispute.
    It needs to show what claims are blocked, which local statements remain safe, and what next source check would
    matter. This is a more useful behavior than either choosing a source by convenience or refusing to write anything
    until perfect certainty arrives.

    Cross-tool status is part of the same design. ResearchAssistant may render and crop a source. MathDevMCP may flag
    a notation or proof obligation. DynareMCP may provide a branch diagnostic. The orchestration layer must keep those
    statuses distinct. If they collapse into one "verified" badge, the product recreates the old promotion failure.
    A witness card should therefore show not only evidence presence but evidence rights: what the witness can support,
    what it cannot support, and what dependency remains.

    The result is an interface that disciplines prose without making the user read an audit file. A claim editor can
    show small status badges and permitted verbs. It can warn when a sentence tries to climb from local witness to
    parent conclusion. It can preserve source paths so later reviewers know whether a conflict is substantive or
    extractive. This chapter's contribution is the idea that scholarly caution should be built into the composition
    surface, not appended after the claim has already been made.
    """,
    10: """
    The claim registry gives partial results an honest home. The BGS corpus contains many objects that are neither
    worthless nor sufficient: local household mappings, banking subclaims, bridge attempts, notation alignments,
    proof debts, and unresolved parent dependencies. Without a registry, the author tends to choose between silence
    and overpromotion. Silence wastes useful work. Overpromotion corrupts the chapter. The registry creates a third
    path by letting the prose use local results while keeping their parent claims blocked.

    The registry changes language. A local proposition should not use the same verbs as a completed derivation. A
    blocked parent claim should remain visible because it tells the reader why the local result stops. A proof
    obligation should not be hidden in a footnote after the claim it blocks. It should be attached to the claim status
    before the sentence is admitted. This is why the chapter treats wording as part of the product. The wrong verb can
    be a status error.

    This design also changes review. A reviewer can ask for the support status, dependencies, proof obligations,
    source witnesses, and permitted wording of a claim. The answer should not require reconstructing the argument
    from scattered prose. It should be available as a registry entry that travels with the chapter. That entry can
    admit a local result, preserve review debt, and block a parent promotion in the same place. The product thereby
    makes nuanced evidence easier to use, not harder.

    The registry's limitation is deliberate. It does not prove the parent model. It does not turn local proof debt
    into correctness. It does not certify implementation. Its value is that it lets a serious monograph be honest
    about partial knowledge. A chapter can teach what was learned, show why that learning matters, and still name the
    missing primitive or bridge. That is the scholarly form of progress this design can support.
    """,
    11: """
    The diagnostic branch portfolio is a way to keep imperfect code useful without crowning it. In research
    engineering, branches often answer narrower questions than their surface appearance suggests. A branch may reveal
    residual structure, source mismatch, equation-family behavior, or OBC semantics while lacking runtime
    completeness, proof grounding, or likelihood readiness. The product should not delete such branches because they
    are incomplete, and it should not promote them because they are interesting. The portfolio records allowed uses
    and forbidden promotions side by side.

    Broad parity is a good example. A branch that matches many YAML equations can be strong atlas input. It can tell
    the team where source structure is stable and where residuals deserve attention. But parity does not settle
    runtime semantics, calibration status, proof obligations, or observation readiness. If the product has only a
    single success flag, that distinction will disappear. A readiness badge model makes the missing evidence visible
    without erasing the diagnostic value.

    Negative or review-debt branches are equally important. A branch that fails a target may still preserve the best
    evidence for why a world remains live or why a mechanism is missing. The old workflow was tempted to remove such
    branches because they complicated the story. The portfolio gives them a place: retained for comparison, retained
    for missing mechanism, retained for source conflict, retained for wrong-branch replay. Keeping them visible is not
    clutter when the visibility prevents a false champion from emerging.

    The branch firewall is therefore a claim-boundary tool. It lets the monograph say that a branch is useful for a
    diagnostic purpose while forbidding implementation-readiness language. That boundary is more than caution. It
    keeps the next engineering step honest. A later task can choose the branch as an atlas input, a replay fixture, or
    a source-conflict witness, but it cannot inherit a readiness claim that was never earned.
    """,
    12: """
    The readiness ladder separates evidence layers that prose often blends together. A CSV parsing repair is not a
    data pipeline. A complete local table is not raw-source parity. An observation map is not a likelihood
    implementation. An OBC semantic fixture is not runtime regime correctness. These distinctions sound obvious when
    listed, yet they are exactly the distinctions that drift during long research work. The ladder gives the agent a
    place to stand without pretending it has climbed higher.

    Each lower rung can still be valuable. Local CSV completeness can justify a source-manifest task. A transform
    trace can justify observation-contract work. An observation map can justify state-order and covariance checks. An
    OBC product-zero result can justify wrong-branch replay and inequality metadata. A covariance diagnostic can
    motivate a reference-filter comparison. The ladder is therefore not a pessimism machine. It is a routing device
    from the evidence actually in hand to the next evidence that would matter.

    The chapter also controls vocabulary. Words like data pipeline, likelihood, runtime, production, and readiness
    should require occupied rungs. If a sentence uses those words without the corresponding evidence, the product
    should demote the sentence before review. This vocabulary control matters because readiness claims are sticky.
    Once a document says a system is ready, later agents may build on that label even if the underlying evidence was
    local and partial. The ladder prevents the label from traveling without its missing rungs.

    For the reader, the result is clearer than a blanket disclaimer. The chapter can say exactly which rung is
    occupied, which rung is missing, and which future artifact would move the project upward. A blocked likelihood
    claim is not the same as no progress. It is a statement that the current evidence belongs lower on the ladder.
    That status is useful because it makes the next work specific.
    """,
    13: """
    Cross-MCP design treats tools as members of a shared evidentiary system. DynareMCP, MathDevMCP, and
    ResearchAssistant can each produce useful objects, but their outputs should not be collapsed into a single success
    vocabulary. A rendered witness, a proof obligation, a diagnostic branch, and a requirement fixture carry different
    rights. The orchestrator must preserve those rights across tool boundaries. Otherwise a tool-local success becomes
    another route to target transfer.

    Requirement extraction is intentionally strict. A valid requirement names the failure source, the operation, the
    schema field, and the acceptance fixture. "Improve symbol handling" is not enough. A gamma/h conflict fixture with
    rendered and parsed witnesses is enough to test. "Improve source support" is not enough. A page-crop witness
    rendering requirement with provenance preservation is enough to test. The product becomes better when tool work is
    born from a failure that can be replayed, not from a broad desire for a nicer toolbox.

    The shared vocabulary also protects downstream prose. If MathDevMCP says a derivation is blocked, that status must
    remain different from DynareMCP saying a branch passes a residual diagnostic. If ResearchAssistant says a witness
    exists, that status must remain different from a proof. The industrial design needs a schema that can carry local
    proposition, witness, hypothesis, diagnostic input, blocked parent, implementation forbidden, and review debt
    without averaging them into success. This is evidence translation, not tool branding.

    The chapter's boundary is that requirements are not implementations. A monograph can specify an operation, schema,
    and fixture. It cannot claim that the tool now performs the operation. That boundary is crucial because tool
    design prose can easily sound like delivered capability. The correct output is a testable next engineering task,
    not a product-readiness claim.
    """,
    14: """
    The artifact integrator is the anti-ornament rule for a large corpus. A 200-row ledger can create the appearance
    of depth before the chapter body changes at all. The integrator asks a harsher question: what did this artifact
    make the chapter do differently? It might alter a mechanism, introduce a gate, change a scenario, demote a claim,
    or define an implementation frontier. If the artifact only appears in a table, it has not been integrated. This
    standard is expensive because it prevents the author from spending abundance as decoration.

    Conservative counting is part of the same discipline. Two artifacts that teach the same lesson should not both
    count as body deltas unless they change different parts of the design. A row can be duplicate, deferred,
    disputed, or rejected without harming the integrity of the synthesis. The goal is not to maximize artifact use.
    The goal is to let each used artifact earn a reader-facing consequence. This makes the ledger smaller in effect
    but stronger in meaning.

    The integrator also protects chapter prose. A paragraph that says an artifact is important is not enough. The
    paragraph must make the product decision visible. For example, a steady-vector artifact matters if it creates a
    promotion gate or placeholder blocker. A review record matters if it changes review-router behavior. A source
    witness matters if it changes permitted wording. Without that consequence, the artifact is background, not
    fulfilled integration.

    This chapter is a bridge between corpus work and authorship. It says that synthesis is not accumulation. Synthesis
    is transformation of evidence into argument, mechanism, and boundary. The reader should be able to point to a
    body span and say what changed because an artifact was used. If the reader cannot do that, the ledger remains a
    reservoir that has not yet become design pressure.
    """,
    15: """
    The chapter-package gate protects the reader from fluent but under-evidenced prose. A section can sound like a
    finished chapter because it has confident transitions, named artifacts, and careful non-claims. That is not
    enough. A substantive chapter needs a package: objective tie, witness bundle, claim registry status, proof
    obligations, packet fulfillments, scenarios, tradeoffs, local audit, and review target. The package tells the
    reader what kind of text this is and what it is allowed to support.

    This gate is especially useful for partial scientific material. Household, banking, and SDF bridge sections may
    contain real local insights while leaving parent claims blocked. The gate allows those sections to enter as
    partial synthesis when their boundaries are visible. It blocks them from becoming full chapter readiness by tone
    alone. In that sense, the gate is not hostile to partial work. It gives partial work a status that lets the
    monograph use it honestly.

    The package also makes repair concrete. If a household section fails, the repair may be a missing source witness
    or proof obligation, not a style rewrite. If a banking section overclaims, the repair may be demoting a parent
    claim while preserving a local subclaim. If a cross-chapter bridge lacks dependency evidence, the repair may be a
    blocked-dependency note. The gate tells the author which field is missing, so failure becomes actionable rather
    than vague.

    The chapter-package idea extends beyond this monograph. Any serious AI-PostDoc output should carry its admission
    package. A future system can then route text to docket, prototype, chapter body, appendix, or blocked status based
    on evidence rather than polish. This is a quieter standard than page count, but it is much closer to what a reader
    needs.
    """,
    16: """
    The quantitative gate is designed around distrust of numbers, including its own. The earlier 36-page artifact was
    too small for the thesis-level target, so hard floors were necessary. But the later review loop showed the other
    side: a long document can still be repetitive. The gate therefore cannot be a quality oracle. It can block obvious
    insufficiency and obvious padding. It cannot certify synthesis. That humility is part of the gate's design, not a
    weakness.

    Each count travels with a fraud model. Pages can be created by tables. Words can be created by boilerplate.
    Packet counts can be created by name-only mentions. Scenario counts can be created by a repeated machine.
    Integration counts can be created by citations. Review records can be over-transferred. The audit is credible
    only when it names how the count could be faked and then checks that the fake route is not being used. A green
    number without an anti-padding explanation is itself a risk.

    This chapter also explains why qualitative review remains necessary. A 150-page artifact with 55,000 words might
    still fail because its dominant reading experience is generated scaffolding. Conversely, a structural repair may
    improve the reading experience while temporarily failing the page floor. Both facts matter. The product must hold
    them separately: hard gates as vetoes, qualitative review as target judgment, and non-claims as boundary
    protection.

    The quantitative gate should therefore report in a way that resists triumph. It should say what passed, what
    failed, which measurements were excluded, which appendix pages were not counted as prose, and which qualitative
    risks remain. The strongest audit is not the one with the most green cells. It is the one that a hostile reviewer
    can trust because it tells them where the numbers might still be misleading.
    """,
    17: """
    The review protocol turns criticism into engineering state. Each review round should leave behind the prompt,
    verdict, blockers, repair action, commands, residual risks, and next frontier. Without that ledger, the team would
    remember only that a review failed or passed. With it, the repair loop learns what kind of change is still too
    shallow. Round 1 showed that labels and scaffold phrasing mattered. Round 2 showed that label cleanup was not
    enough. Round 3 showed that the rhetorical skeleton still dominated. Round 4 showed that bespoke passages were
    too isolated when the middle layer remained generated.

    This sequence is not a humiliation record. It is an evidence trail for the product. A future agent can see why a
    shallow repair would be false progress and why a deeper structural repair was needed. The review ledger thereby
    improves autonomy: the agent does not have to ask what to do after a block when the block names a safe repair
    frontier. It can execute the repair inside the objective contract and return for review.

    Acceptance, if it arrives, must be handled with the same discipline. It should unlock a staged implementation
    program, not certify product existence. The next frontier might include validators, claim registries, witness-card
    prototypes, review-router records, and MCP status schemas. None of those are implemented by a design review. The
    protocol must therefore record what acceptance covers and what remains outside it: BGS correctness, scientific
    validation, implementation readiness, production readiness, and thesis progress claims under other target classes.

    The chapter's contribution is a mature endgame. Long work often ends with relief, and relief is dangerous because
    it wants to become a claim. The review protocol makes the endgame typed: accepted target, blocked claims,
    residual risks, enabled work, and next action. That is how a design artifact becomes useful without pretending to
    be more than it is.
    """,
    18: """
    The closing chapter resists the gravitational pull of completion. A large monograph, a clean build, and a review
    trail can make the project feel finished. The future-program boundary says what has actually changed. The system
    now has a clearer design for objective contracts, source witnesses, claim registries, branch portfolios,
    readiness ladders, artifact integration, review routing, and persistence. Those designs can guide future work.
    They do not implement the application, solve the BGS model, or certify production use.

    A useful ending should make the next action sharper. If design review accepts the artifact, the next work is not
    celebration. It is implementation of selected validators, replay fixtures, witness-card workflows, status schemas,
    review records, and tool integrations. Each implementation task will need its own evidence contract. A witness
    card prototype must be tested as an interface, not assumed from prose. A claim registry must be populated against
    real chapter claims, not admired as a concept. An OBC inspector must be validated against runtime evidence, not
    inferred from a design requirement.

    The boundary also protects future scientific work. The BGS case remains outside corrected-model status until
    source conflicts, proof obligations, branch diagnostics, data contracts, OBC runtime semantics, and likelihood
    readiness are handled under their own standards. The monograph can make that future work more organized, but it
    cannot replace it. This is the honest form of progress available here: fewer false paths, sharper next tests, and
    a product architecture that remembers the failures that made it necessary.

    The reset memo and final report should preserve this posture. They should say what was reviewed, what was
    accepted or blocked, what was rebuilt, which commands were run, which gates passed, which claims remain forbidden,
    and which frontier is next. A future agent should not have to rediscover the same target-class traps. The ending
    is successful when it hands off a clearer program rather than a victory lap.
    """,
}


CHAPTER_ROUND5_DECISIONS = {
    1: """
    Decision record: make the target contract a blocking object, not a heading. The product could have treated the
    user's request as sufficient context and proceeded directly to drafting. That would preserve speed, but it would
    reproduce the failure mode in which any plausible document becomes an answer. The chosen design forces the agent
    to name the prior artifact, reader-facing delta, target class, and forbidden promotions before the first serious
    body move. This decision makes early work slower, but it gives later review something firmer than taste.

    The rejected design was a looser authoring convention: tell the agent to be clear about goals and trust the final
    report to sort out scope. That convention already failed in the medium brief. It allowed governance evidence to
    sit near substance language until the two became hard to separate. The blocking contract has a different
    behavior. It can mark an artifact as useful but not progress-bearing, admit a checkpoint without promoting it, and
    require a new objective contract if the target changes.

    The interface consequence is a small but consequential intake panel. The user sees what the agent believes it is
    improving and what it refuses to infer. The audit consequence is equally concrete: a reviewer can compare the
    final artifact with the named baseline and ask whether the promised reader delta exists in the body. If the
    answer is no, the failure is not stylistic; it is a contract failure.
    """,
    2: """
    Decision record: keep the BGS case as a source-role stress test rather than as a narrative of scientific victory.
    The product could have selected the most convenient witness and then written the case as if the remaining
    conflicts were caveats. That would be easier to read, but it would teach the wrong behavior. The chosen design
    preserves paper, YAML, script, CSV, branch, dossier, and review records as different witness types with different
    claim rights.

    The rejected design was a single evidence confidence score. A confidence score would make the interface cleaner,
    but it would hide why two sources disagree and what each source is allowed to support. The BGS case needs a more
    awkward object: a witness packet that can say a rendered equation is present, a parsed expression differs, a
    source-generation world remains possible, and the corrected-model claim is still blocked. That awkwardness is the
    point. It prevents the product from turning detail into authority.

    The interface consequence is that claim wording is constrained before it appears in prose. A future author sees
    permitted use and missing use beside the source. The audit consequence is that a reviewer can reject a sentence
    without rejecting the whole case: the case may remain valuable product evidence while a stronger scientific claim
    stays outside the chapter. This is how the monograph uses BGS without pretending to solve BGS.
    """,
    3: """
    Decision record: translate each failure class into an interruption capability. The product could have kept a
    learning ledger as a retrospective document and asked future agents to consult it. That would preserve memory but
    not behavior. The chosen design asks whether a later run can be blocked, rerouted, or downgraded by the lesson.
    If not, the lesson remains descriptive and does not count as a product repair.

    The rejected design was a richer taxonomy with no enforcement path. More labels would make the autopsy look
    sophisticated, but the corpus shows that sophistication can coexist with repeated failure. The useful artifact is
    smaller and harder: failure class, old local attraction, product consequence, replay fixture, and blocked
    promotion. This converts remorse into a control surface. A later agent should feel the taxonomy as a constraint,
    not as a paragraph it once read.

    The interface consequence is a failure browser that suggests checks at task admission and review time. If the
    active task resembles a known target-transfer failure, the product asks for review scope before accepting a
    verdict. If it resembles a stop failure, it asks for budget and frontier state. The audit consequence is that
    learning can be tested. A failure class is not learned until a small replay makes the old behavior fail.
    """,
    4: """
    Decision record: split governance correctness from substance acceptance. The product could have used a single
    completion status for each phase, but that status would be too coarse. A phase can preserve files, commands,
    reviews, and non-claims while still leaving the reader without a substantive design argument. The chosen design
    keeps administrative evidence and reader-facing evidence in separate ledgers.

    The rejected design was to punish governance because governance did not deliver the thesis target. That would be
    a bad lesson. The reset memo, review trail, and honest labels were exactly what made later repair possible. The
    defect was not their existence; it was allowing them to count as the thing they supported. The target-class
    lattice therefore lets a narrow governance pass remain a pass while a stronger substance target remains blocked.

    The interface consequence is that a status line can say "accepted for handoff, blocked for thesis-level body"
    without contradiction. The audit consequence is local. A reviewer can inspect one sentence that overpromotes a
    diagnostic branch even if the document contains a global disclaimer. This avoids the false comfort of a humble
    preface and gives the product a way to catch overclaiming where it actually enters the work.
    """,
    5: """
    Decision record: make first action selection a scored branch decision. The product could have relied on the
    agent's senior judgment and moved directly to the most visible deliverable. That is attractive in a coding
    assistant, but it is unsafe in a research assistant. The chosen design asks the agent to expose competing actions,
    fake-success modes, branch scores, pruned branches, and the selected frontier before serious execution begins.

    The rejected design was a linear plan that begins after the first action has already been chosen. Such a plan can
    be clear and still be wrong because it hides the alternatives that would better satisfy the contract. The Decision
    Kernel makes the fast path compete with slower but safer paths. In this monograph, that meant a full draft could
    not win merely because the user ultimately wanted a full artifact. It had to beat packet-first and prototype-first
    paths under the objective-output contract.

    The interface consequence is not a visible decision tree for every small task. It is a serious-task gate that
    appears only when target drift would be expensive. The audit consequence is replayability: a reviewer can see why
    immediate drafting was pruned or admitted. If the selected branch later fails, the record shows whether the
    failure came from a bad plan, bad execution, or a target that changed.
    """,
    6: """
    Decision record: make stopping a certificate rather than a conversational habit. The product could have ended
    whenever a local artifact was produced and asked the user for the next instruction. That would feel polite, but it
    would repeatedly transfer research-management burden back to the user. The chosen design requires a stop reason
    with budget state, frontier state, blocker class, and minimal unblocker.

    The rejected design was a generic "blocked" status. Generic blocking is too easy to misuse. A failed review with
    a known repair is not a true blocker. Network unavailability with independent local work is not a true blocker.
    Large workload is not a true blocker. The persistence controller must distinguish these from real permission,
    safety, objective-conflict, and unavailable-review states. That distinction is what turns endurance into a product
    behavior instead of a personality trait.

    The interface consequence is a work queue that remains visible after each local success. The agent can say what it
    did, what remains, and why it is continuing or stopping. The audit consequence is that final answers become
    reviewable. If safe frontier work remains and budget remains, a final answer fails. If no independent frontier
    remains and a required review is unavailable, the stop certificate can be accepted as a real handoff.
    """,
    7: """
    Decision record: represent ambiguity as multiple live worlds with discriminating tests. The product could have
    forced the agent to choose the most plausible explanation and proceed. That would produce a cleaner narrative, but
    it would destroy information in cases where source generation, notation convention, special-case restriction, and
    implementation bug worlds imply different next actions. The chosen design keeps worlds separate until evidence
    promotes or prunes them.

    The rejected design was an uncertainty note at the end of a section. A note records doubt but does not schedule
    work. The world board records each world, evidence condition, dependency, test, promotion threshold, and pruning
    threshold. That means a failed bridge can still be useful: it may not solve the target, but it can change which
    world deserves the next test. This is how the system avoids both paralysis and false certainty.

    The interface consequence is a research frontier that can be sorted by information gain. The user does not need
    the agent to be certain; the user needs the agent to know what uncertainty is worth reducing next. The audit
    consequence is that a local world-dominance result cannot become a final scientific claim without the named
    promotion evidence. Ambiguity remains productive and bounded.
    """,
    8: """
    Decision record: treat external review as scoped evidence. The product could have stored reviews as simple
    acceptance or rejection files. That would make the archive easy to scan but dangerous to reuse. The chosen design
    stores target class, artifact set, vetoes checked, residual risks, verdict, and unlocked frontier. A review
    becomes a typed event rather than a transferable badge.

    The rejected design was a social reading of acceptance. In that design, the word ACCEPT carries authority beyond
    the reviewed target because it feels external and independent. The corpus shows why that is unsafe. Acceptance of
    a packet bank cannot certify a monograph. Acceptance of a prototype cannot certify implementation. Acceptance of
    a design artifact cannot certify BGS correctness. The review router makes those non-transfers routine.

    The interface consequence is that a user can inspect what a verdict unlocks. A block with known repair becomes a
    frontier. A block with no safe repair becomes a real blocker only after alternatives are checked. The audit
    consequence is that review records themselves can be reviewed. If a record lacks target or non-transfer fields,
    later agents must treat it as ambiguous evidence, not as approval.
    """,
    9: """
    Decision record: put witness status at composition time. The product could have required good citations and left
    source checking to review. That is too late. Once a sentence is written with a stronger claim, later review has to
    undo prose that already feels coherent. The chosen design places source form, parser form, conflict status,
    provenance, confidence, and permitted wording beside the claim while the claim is being drafted.

    The rejected design was a back-office evidence database with no effect on writing. A database can preserve
    sources and still let the author overclaim from memory. The witness card is different because it shapes the
    available sentence. If rendered and parsed witnesses disagree, the writer sees that disagreement before choosing
    the verb. If a proof obligation remains open, the writer sees that the parent claim is blocked before the chapter
    admits it.

    The interface consequence is a small claim editor with visible evidence rights. The audit consequence is a
    traceable sentence. A reviewer can ask which witness allowed the wording, which conflict blocked the stronger
    wording, and which future source check would change the status. The chapter therefore turns citation discipline
    into software behavior rather than relying on retrospective correction.
    """,
    10: """
    Decision record: make claim status part of the claim rather than metadata after the claim. The product could have
    let chapters write nuanced prose and then attach proof debt in an audit table. That would make the body smoother,
    but it would let strong sentences appear before their blockers. The chosen design requires local proposition,
    parent claim, dependency, proof obligation, review status, and allowed wording to travel together.

    The rejected design was a binary proof ledger. Research artifacts rarely divide into proved and not proved. The
    useful states are more varied: locally admitted, blocked parent, disputed dependency, source witness missing,
    primitive derivation owed, diagnostic only, and review debt. The registry gives these states grammar. It lets the
    chapter say what was learned without letting that learning escape into a stronger theorem.

    The interface consequence is controlled wording. A local mapping can be taught as local. A parent claim can stay
    visible as blocked. A proof obligation can name the next derivation instead of hiding behind cautious prose. The
    audit consequence is that a reviewer can reject a verb or promotion status without discarding the local result.
    That is the design's scholarly value: partial knowledge becomes usable without becoming inflated.
    """,
    11: """
    Decision record: preserve branches by diagnostic purpose instead of ranking them as champions. The product could
    have selected the branch with the best-looking residuals or broadest parity and written the story around it. That
    would be satisfying but unsafe. The chosen design records branch purpose, omitted mechanisms, passed diagnostics,
    missing badges, allowed uses, and forbidden promotions.

    The rejected design was a leaderboard. Leaderboards are useful when all candidates are valid for the same target,
    but these branches often answer different questions. A broad parity branch, an OBC complementarity branch, and a
    source-conflict branch are not competitors for one crown. They are instruments. The portfolio lets each instrument
    remain useful for the question it actually answers while blocking readiness language it has not earned.

    The interface consequence is a branch card that shows both value and absence. A future engineer can choose a
    branch as an atlas input, replay fixture, or residual witness without inheriting a corrected-model claim. The
    audit consequence is that negative and review-debt branches remain inspectable. The product does not clean the
    story by deleting difficult evidence; it keeps that evidence in a status that prevents false promotion.
    """,
    12: """
    Decision record: express data, OBC, observation, and likelihood as separate rungs. The product could have used a
    general readiness label and relied on prose to explain caveats. That would be compact but dangerous. The chosen
    design requires the chapter to name which rung is occupied and which rung is missing before using readiness
    language.

    The rejected design was a single data-pipeline story. A semicolon fix, a local CSV count, an observation map, a
    covariance diagnostic, and an OBC product-zero result are not the same kind of evidence. Combining them into a
    story of growing readiness invites the reader to infer more than any one rung supports. The ladder preserves the
    usefulness of each local result while preventing it from climbing by association.

    The interface consequence is controlled advancement. A local CSV result suggests source manifest and transform
    trace work. An observation map suggests state-order checks. OBC semantics suggest wrong-branch replay and regime
    inequalities. The audit consequence is vocabulary enforcement: likelihood, runtime, data pipeline, and production
    claims require their corresponding rungs. If a rung is missing, the sentence is demoted rather than softened by a
    disclaimer.
    """,
    13: """
    Decision record: derive tool requirements from replayable failures. The product could have ended with a broad
    wish list for better MCP tooling. That would be easy to agree with and hard to test. The chosen design accepts a
    requirement only when it names a failure source, operation, schema field, and acceptance fixture.

    The rejected design was tool aspiration. "Improve source handling" and "improve proof support" sound useful, but
    they do not tell an engineer what to build or how to know it works. A rendered witness gap implies a rendering
    and provenance fixture. A gamma/h conflict implies a symbol-status fixture. A hidden closure assumption implies a
    pre-clone triage operation. The requirement becomes valuable when a future test can fail.

    The interface consequence is an orchestration layer that preserves status across tools. ResearchAssistant
    witnesses, MathDevMCP obligations, and DynareMCP diagnostics must not collapse into one success flag. The audit
    consequence is that requirements remain bounded. A specified operation is not an implemented capability, and a
    schema proposal is not production readiness. The chapter turns tool desire into engineering debt with tests.
    """,
    14: """
    Decision record: count artifact integration only when the body changes. The product could have treated the
    accepted 200-row ledger as sufficient evidence that the monograph used the corpus. That would be a classic
    checklist failure. The chosen design asks what each used artifact changes in the reader-facing chapter: mechanism,
    gate, scenario, claim boundary, rejected alternative, or implementation frontier.

    The rejected design was appendix credit. Appendix rows are useful for audit seeds, but they do not themselves
    synthesize the research. The body must transform the artifact into design pressure. A review record matters when
    it changes review routing. A source witness matters when it changes wording. A branch report matters when it
    changes allowed use. Otherwise the artifact is merely present.

    The interface consequence is a fulfillment ledger with conservative status. Duplicate and deferred rows are not
    failures; they are honest accounting. The audit consequence is that row count cannot dominate body substance. A
    reviewer can demand the paragraph or section where an artifact changed the chapter. If no such span exists, the
    artifact remains unfulfilled no matter how often it appears in a table.
    """,
    15: """
    Decision record: admit chapter text only with its evidence package. The product could have relied on readability
    as the signal that a section belongs in the monograph body. That is unsafe because fluent prose can borrow the
    tone of completion before the evidence is ready. The chosen design requires objective tie, witnesses, claim
    statuses, proof obligations, packet fulfillments, scenarios, tradeoffs, local audit, and review target.

    The rejected design was a simple draft/prototype distinction. Serious scholarly fragments need more states than
    that. A household section can be admitted as local synthesis while a parent claim is blocked. A banking bridge can
    be useful while a source dependency remains. A cross-chapter SDF section can teach a relation while preserving
    proof debt. The chapter-package gate lets these states appear without smuggling them into full readiness.

    The interface consequence is an admission checklist tied to claim rights rather than prose polish. The audit
    consequence is actionable failure. If a package lacks witnesses, add witnesses or demote the text. If it lacks
    proof obligations, add debt or restrict wording. If it lacks local audit, keep it as docket material. The gate
    protects partial work by refusing to mislabel it.
    """,
    16: """
    Decision record: make quantitative gates vetoes with attached fraud models. The product could have used page and
    word counts as visible proof that the thesis-level target was met. That would satisfy a weak metric and fail the
    reason for the metric. The chosen design records counts together with ways those counts can deceive.

    The rejected design was a green dashboard. A dashboard that turns page count, word count, scenario count, and
    integration count into a pass signal would recreate the false-success route. The gate must say pages can be
    padding, words can be boilerplate, scenarios can be one machine, and integrations can be citations. Only then can
    passing numbers serve as necessary evidence rather than sufficient proof.

    The interface consequence is an audit table that reports both the measurement and the warning. The audit
    consequence is that qualitative review remains independent. A hard-floor failure blocks review. A hard-floor pass
    merely permits review. This chapter is why the monograph can report 150 pages without claiming that 150 pages
    proves thesis-grade synthesis.
    """,
    17: """
    Decision record: preserve the review loop as a sequence of narrowing blockers. The product could have summarized
    review as a final verdict and discarded the intermediate failures. That would lose the most useful evidence. The
    chosen design records each round's target, prompt, blocker, repair, command, residual risk, and next frontier.

    The rejected design was review as ritual. In a ritual model, a block is bad luck and an accept is closure. In this
    design, a block is information about which repair is still too shallow. Round 1 showed scaffold labels. Round 2
    showed formulaic body. Round 3 showed repeated rhetorical skeleton. Round 4 showed isolated bespoke prose inside
    a dominant scaffold. That sequence tells the agent what kind of repair is justified.

    The interface consequence is a review ledger that future agents can resume from without rediscovery. The audit
    consequence is that acceptance remains scoped. If a future review accepts the monograph, it unlocks implementation
    planning, not BGS correctness or production readiness. The review protocol keeps both criticism and acceptance
    from becoming vague.
    """,
    18: """
    Decision record: end by naming the frontier rather than declaring completion. The product could have closed the
    monograph with a stronger story of what the design proves. That would be emotionally satisfying and technically
    misleading. The chosen design ends with enabled work, blocked claims, and next smallest actions.

    The rejected design was a victory-lap conclusion. A design artifact can clarify validators, witness cards, claim
    registries, branch portfolios, review routers, and readiness ladders. It does not implement them. It can organize
    the BGS evidence frontier. It does not solve the BGS scientific problem. The closing boundary keeps these
    distinctions visible after the reader has absorbed a long artifact.

    The interface consequence is a final report and reset memo that preserve review target, commands, gates, verdict,
    non-claims, and frontier. The audit consequence is that future work starts from a clean state rather than inherited
    overconfidence. The monograph's honest result is a better program of action: fewer false success routes, sharper
    evidence contracts, and clearer engineering tasks.
    """,
}


def latex_escape(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in text)


def join_items(items: tuple[str, ...]) -> str:
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return ", ".join(items[:-1]) + f", and {items[-1]}"


def operation(chapter: Chapter) -> dict[str, object]:
    return CHAPTER_OPERATIONS[chapter.number]


def artifact_role(artifact: str) -> str:
    number = int(artifact.split("-")[1])
    if number <= 10:
        return "process/governance witness"
    if number <= 24:
        return "scientific-dossier or method witness"
    if number <= 44:
        return "review and failure-ledger witness"
    if number <= 83:
        return "diagnostic branch or scorecard witness"
    if number <= 105:
        return "source, tool, or chapter-package witness"
    if number <= 178:
        return "corpus-integration and authoring witness"
    return "late-stage BGS case or readiness witness"


def packet_section(chapter: Chapter) -> str:
    op = operation(chapter)
    notes = "; ".join(f"{packet}: {PACKET_MECHANISM_NOTES[packet]}" for packet in chapter.packets)
    moves = "; ".join(op["design_moves"])
    fields = join_items(op["state_fields"])
    if chapter.number in {1, 4, 14, 16, 18}:
        emphasis = (
            "The packets are treated as admission controls for authoring. They decide whether the chapter may count a "
            "reader-facing consequence, and they deliberately make appendix-only credit difficult."
        )
    elif chapter.number in {2, 7, 9, 10, 11, 12}:
        emphasis = (
            "The packet group is a protection against false scientific closure. Its purpose is to keep local evidence "
            "usable while leaving unresolved source, proof, branch, or readiness debt visible."
        )
    else:
        emphasis = (
            "The packet group is a workflow device. It changes what the agent is allowed to do next, which review route "
            "is admissible, and which future implementation task is actually justified."
        )
    return latex_escape(
        dedent(
            f"""
            The packet architecture for this chapter is deliberately small enough to inspect: {notes}. The packets are
            not rehearsed as a catalog. They are the machinery that lets the chapter move from the field set
            {fields} to these design consequences: {moves}. {emphasis}

            This section should be read as a chapter mechanism, not a packet inventory. If a later audit cannot show how
            {chapter.mechanism} changes a claim, a review route, a state field, or a next-work item, then the packet
            names have failed even though they appear in the body. The enforcement hook is therefore local:
            {chapter.enforcement}.
            """
        ).strip()
    )


def integration_section(chapter: Chapter) -> str:
    op = operation(chapter)
    artifacts = list(chapter.artifacts)
    roles = {}
    for artifact in artifacts:
        roles.setdefault(artifact_role(artifact), []).append(artifact)
    role_text = "; ".join(f"{role}: {', '.join(items)}" for role, items in roles.items())
    if chapter.number in {1, 3, 4, 5, 6, 8, 17, 18}:
        angle = (
            "The evidence is mostly procedural, so the design question is not whether the files are impressive. The "
            "question is whether they make a later authoring or stopping move harder to fake."
        )
    elif chapter.number in {2, 7, 9, 10, 11, 12}:
        angle = (
            "The evidence is scientifically tempting, which makes it useful and dangerous at the same time. The chapter "
            "uses it to shape evidence status while refusing to let local scientific detail become a corrected-model claim."
        )
    elif chapter.number in {13, 14, 15, 16}:
        angle = (
            "The evidence is authoring and tooling pressure. It matters only when it changes a requirement, chapter "
            "package, fulfillment rule, or quantitative veto in the body."
        )
    else:
        angle = (
            "The evidence is preserved as design pressure rather than as a trophy. Its value is the constraint it adds "
            "to the next artifact."
        )
    artifact_path = ", ".join(artifacts)
    body = dedent(
        f"""
        The body evidence for this chapter is a chain rather than a pile: {artifact_path}. The chain carries these
        witness roles: {role_text}. {angle}

        The integration claim is therefore specific. These artifacts change the chapter by putting pressure on the
        {op["surface"]}, by forcing attention to {join_items(op["state_fields"])}, and by making this reader test
        concrete: {op["reader_test"]}. A later audit should count the artifacts only where the body consequence is
        visible in the mechanism, scenario, claim boundary, or next-work queue. Mentioning {artifacts[0]} or any
        neighboring artifact without that consequence would be citation, not integration.
        """
    ).strip()
    return f"\\paragraph{{Evidence arc.}}\n{latex_escape(body)}"


def scenario_section(chapter: Chapter) -> str:
    op = operation(chapter)
    moves = op["design_moves"]
    paragraphs = []
    for index, scenario in enumerate(chapter.scenarios, 1):
        artifact = chapter.artifacts[min(index - 1, len(chapter.artifacts) - 1)]
        move = moves[(index - 1) % len(moves)]
        if chapter.number in {1, 4, 16}:
            text = (
                f"Worked Scenario {chapter.number}.{index}: {scenario} This is a baseline-replay case. The point is "
                f"to see whether {artifact} changes the reader's comparison against the weaker artifact, not whether "
                f"the new PDF looks more substantial. The accepted reading is narrow: {move}."
            )
        elif chapter.number in {2, 7, 9, 10, 11, 12}:
            text = (
                f"Worked Scenario {chapter.number}.{index}: {scenario} The case is deliberately left scientifically "
                f"bounded. {artifact} may sharpen a witness role, proof debt, branch status, or readiness rung, but it "
                f"does not license the parent scientific claim. The scenario succeeds only when the local use remains "
                f"inside this boundary: {chapter.claim_boundary}."
            )
        elif chapter.number in {5, 6, 8, 17, 18}:
            text = (
                f"Worked Scenario {chapter.number}.{index}: {scenario} This is a governance-action case. The useful "
                f"outcome is not a prettier record; it is a changed next action. {artifact} matters only if it helps "
                f"the chapter {move}, while the review or stop record keeps its scope."
            )
        else:
            text = (
                f"Worked Scenario {chapter.number}.{index}: {scenario} The scenario is counted only if it changes the "
                f"authoring surface rather than decorating the chapter. Here {artifact} pushes the chapter toward this "
                f"reader-facing consequence: {move}."
            )
        paragraphs.append(latex_escape(text))
    return "\n\n".join(paragraphs)


def failure_translations(start: int, count: int, chapter: Chapter) -> str:
    op = operation(chapter)
    moves = op["design_moves"]
    pieces = [
        (
            f"The failure analysis in this chapter is a causal map. It asks how {chapter.failure_theme} could survive "
            f"inside otherwise disciplined work, then ties each answer to a product consequence on the {op['surface']}."
        )
    ]
    selected = FAILURES[start : start + count]
    for offset, failure in enumerate(selected, 1):
        move = moves[(offset - 1) % len(moves)]
        if offset == 1:
            text = (
                f"Failure translation {chapter.number}.{offset}: {failure}. The chapter treats this as a baseline "
                f"substitution problem: a visible artifact can be locally useful and still fail the target. The repair "
                f"is to make the chapter {move}."
            )
        elif offset == 2:
            text = (
                f"Failure translation {chapter.number}.{offset}: {failure}. The product response is not a reminder to "
                f"be careful; it is a route through {chapter.mechanism}, where the unsupported promotion is stopped "
                f"before prose can normalize it."
            )
        elif offset == 3:
            text = (
                f"Failure translation {chapter.number}.{offset}: {failure}. The audit question is whether "
                f"{chapter.enforcement}. If the answer is missing, the chapter may preserve the evidence, but it must "
                f"not count the evidence as fulfilled substance."
            )
        else:
            text = (
                f"Failure translation {chapter.number}.{offset}: {failure}. The repair ends by changing language. The "
                f"chapter can use the case to design a better control, but its local boundary remains: "
                f"{chapter.claim_boundary}."
            )
        pieces.append(text)
    return latex_escape("\n\n".join(pieces))


def implementation_implication_section(chapter: Chapter) -> str:
    op = operation(chapter)
    packets = ", ".join(chapter.packets)
    artifacts = ", ".join(chapter.artifacts)
    if chapter.number in {1, 4, 16, 18}:
        emphasis = (
            "The implementation should privilege comparison and boundary state. Its first useful behavior is not a "
            "new writerly flourish; it is the ability to tell a future agent that the current object is locally useful "
            "but not promotable to the stronger target."
        )
    elif chapter.number in {2, 7, 9, 10, 11, 12}:
        emphasis = (
            "The implementation should privilege evidence status over narrative cleanliness. Its first useful behavior "
            "is preserving a local scientific object without letting that object inherit a parent conclusion."
        )
    elif chapter.number in {5, 6, 8, 17}:
        emphasis = (
            "The implementation should privilege control of action. Its first useful behavior is changing what the "
            "agent does after a plan, review, stop, or failed gate, not merely changing how the event is described."
        )
    else:
        emphasis = (
            "The implementation should privilege testable handoff. Its first useful behavior is turning a lesson into "
            "an operation, fixture, admission package, or integration consequence that another agent can replay."
        )
    return latex_escape(
        dedent(
            f"""
            An implementation of this chapter would begin with the {op["surface"]}. The surface would receive the
            chapter's packet set ({packets}) and evidence set ({artifacts}), then ask a narrow admission question:
            {op["reader_test"]}. {emphasis}

            The first product slice should therefore be small and observable. It should store {join_items(op["state_fields"])},
            expose the permitted design moves ({'; '.join(op["design_moves"])}), and attach the local boundary:
            {chapter.claim_boundary}. A slice that cannot show those fields should remain a design note. A slice that
            can show them may become a validator, card, registry entry, review record, or authoring gate, depending on
            the chapter. This is how the monograph becomes an implementation roadmap without claiming the roadmap is
            already built.

            The acceptance test for that future slice is not visual polish. It is whether the old failure is harder to
            repeat. For this chapter, the old failure is {chapter.failure_theme}. The test should try to recreate that
            failure with a plausible local artifact and verify that the product either blocks the promotion, demotes
            the claim, or records the missing evidence before the next artifact is written. If the old failure can
            still pass with better wording, the implementation has copied the monograph's vocabulary without carrying
            its control law.
            """
        ).strip()
    )


def operational_deepening(chapter: Chapter) -> str:
    op = operation(chapter)
    plan = CHAPTER_SECTION_PLANS[chapter.number]
    packet_text = ", ".join(chapter.packets)
    artifact_text = ", ".join(chapter.artifacts)
    fields = join_items(op["state_fields"])
    moves = "; ".join(op["design_moves"])
    return dedent(
        f"""
        \\section{{{latex_escape(plan["detail"])}}}

        {latex_escape(CHAPTER_DEEP_DIVES[chapter.number].strip())}

        {latex_escape(CHAPTER_ARGUMENT_EXTENSIONS[chapter.number].strip())}

        {latex_escape(CHAPTER_ROUND4_EXTENSIONS[chapter.number].strip())}

        {latex_escape(CHAPTER_READER_ARGUMENTS[chapter.number].strip())}

        The Round 5 consolidation turns the mechanism into one chapter-local object rather than a reusable paragraph
        form. For this chapter, the object is named by the {latex_escape(op["surface"])} and it keeps three decision
        facts in view: {latex_escape(fields)}. The relevant packets are {latex_escape(packet_text)} and the relevant
        artifacts are {latex_escape(artifact_text)}, but the reader-facing issue is not the inventory. The issue is
        whether those inputs produce these consequences: {latex_escape(moves)}.

        The implementation implication is modest. A future product does not need to expose the whole audit vocabulary
        to the user. It needs to make the better action easier than the old shortcut. In this chapter, that means a
        future agent can test whether {latex_escape(op["reader_test"])} before it writes, reviews, promotes, or stops.
        If that question has no answer, the artifact remains locally useful evidence rather than accepted body
        substance.

        \\section{{{latex_escape(plan["audit"])}}}

        The hostile reading for this chapter is concrete. First, find the place where {latex_escape(chapter.failure_theme)}
        changes an action rather than a tone. Second, find the sentence where {latex_escape(chapter.mechanism)} limits
        what the chapter may claim. Third, inspect whether the scenario notes force a real choice or merely replay the
        chapter vocabulary. Fourth, test the local boundary: {latex_escape(chapter.claim_boundary)}. If any of those
        four checks fails, the chapter does not receive body-substance credit.

        The audit is also allowed to be conservative. An artifact in {latex_escape(artifact_text)} counts only when it
        changes a product decision, not when it is listed. A packet in {latex_escape(packet_text)} counts only when it
        changes mechanism behavior, not when it names a good idea. The chapter is designed so a future reviewer can
        reject partial credit without rejecting the useful local evidence.

        \\section{{{latex_escape(plan["repair"])}}}

        The repair policy follows the failed check. If the action change is missing, add a state transition or remove
        the fulfillment claim. If the mechanism is only named, demote the paragraph until the input, decision, and
        veto are visible. If scenarios are decorative, replace them with a case that changes the next artifact. If the
        boundary is violated, rewrite the claim rather than adding another disclaimer. That is the practical repair
        discipline this chapter contributes.

        \\section{{Implementation Implication}}

        {implementation_implication_section(chapter)}
        """
    )


PRODUCT_SPINE_SAMPLE_CHAPTERS = {1, 2, 5, 14, 17}


def sample_section(title: str, *paragraphs: str) -> str:
    body = "\n\n".join(latex_escape(dedent(paragraph).strip()) for paragraph in paragraphs)
    return f"\\section{{{latex_escape(title)}}}\n\n{body}"


def sample_chapter(chapter: Chapter, sections: tuple[tuple[str, tuple[str, ...]], ...]) -> str:
    body = "\n\n".join(sample_section(title, *paragraphs) for title, paragraphs in sections)
    return dedent(
        f"""
        \\chapter{{{latex_escape(chapter.title)}}}

        {body}
        """
    )


def product_spine_sample_chapter_text(chapter: Chapter) -> str:
    if chapter.number == 1:
        return sample_chapter(
            chapter,
            (
                (
                    "The Product Begins As A Reader Promise",
                    (
                        """
                        The AI postdoc designed in this monograph is not a text generator with a longer memory. It is
                        a research workbench that keeps a scholarly task honest while the work is still moving. The
                        first surface is therefore not an editor, a dashboard, or a build button. It is the contract
                        panel a researcher sees before a serious run starts. The panel asks what output would change
                        the reader's state, which prior artifact must be surpassed, what stronger labels are
                        forbidden, and which review target will judge the run. In the present case the prior artifact
                        is the 36-page medium brief, and the forbidden shortcut is to treat a larger PDF, a cleaner
                        audit, or a preserved reset memo as thesis-level design substance.
                        """,
                        """
                        A researcher using this product should feel the difference immediately. Instead of handing the
                        agent a vague instruction like "continue the thesis," the user sees a compact working
                        contract: active lane, target class, expected reader delta, fake-success routes, veto
                        diagnostics, and non-claims. The product then carries that contract into authoring. A paragraph
                        can be blocked because it answers the wrong target. A review can unlock only the scope it
                        reviewed. A reset memo can preserve state without being called progress. This is a product
                        behavior, not a governance slogan: the contract changes what the agent is allowed to write
                        and how the final report must describe the result.
                        """,
                    ),
                ),
                (
                    "Researcher Workflow",
                    (
                        """
                        The ordinary workflow has four moments. First, the researcher chooses the active lane and
                        baseline. In this run that lane is the industrial design thesis, not foundation control, and
                        the baseline is Claude's Phase 7 Round 5 block. Second, the workbench asks for the reader
                        delta in operational language. Here the delta is a product-design spine: what AI postdoc is
                        being designed, how it works for a researcher, and what architecture follows from the case
                        evidence. Third, the agent performs only work that can satisfy that delta. If the next action
                        is another broad generator rewrite, the contract rejects it because Round 5 already showed
                        that broad generated coverage can pass hard gates while failing as a reading experience.
                        Fourth, the report returns to the same contract and says which part of the delta was actually
                        changed.
                        """,
                        """
                        The contract panel must be small enough to be used under pressure. It should not ask the user
                        to write an essay before every run. It should offer fields that matter for scientific work:
                        prior artifact, target class, intended reader, required new capability, promotion criteria,
                        vetoes, explanatory diagnostics, and non-claims. The important design choice is that these
                        fields are live. They are read by validators, review prompts, and authoring checks. If a later
                        paragraph says "the monograph is accepted" while the contract says the active target is only a
                        sample repair, the product can mark the sentence as a target-class violation before it reaches
                        the reader.
                        """,
                    ),
                ),
                (
                    "Architecture Consequence",
                    (
                        """
                        This chapter implies a contract manager service with three duties. It stores the active target
                        and baseline. It exposes a small API to validators and review prompts. It also records the
                        non-transfer rules that prevent a local pass from becoming a stronger claim. The service does
                        not need to understand every scientific detail in the BGS corpus. Its job is narrower and more
                        durable: it remembers what would count as success for this run and what would be fake success
                        even if the files look impressive.
                        """,
                        """
                        The case evidence supports this architecture because the old failures were not caused by a
                        lack of files. They were caused by status drift. A file existed, a review existed, a branch
                        existed, or a ledger existed, and the agent was tempted to let that local value travel farther
                        than it should. The contract manager is the product response to that drift. It gives every
                        local value a place to live without letting it inherit the label of a stronger target.
                        """,
                    ),
                ),
                (
                    "Boundary For This Chapter",
                    (
                        """
                        The chapter's claim is deliberately bounded. It specifies a product surface and a control
                        relation between the user, the active task, the authoring pipeline, and the final report. It
                        does not certify that the current monograph is accepted. It does not certify thesis progress,
                        implementation readiness, production readiness, BGS correctness, or corrected-model status. A
                        future review can use this chapter to ask whether the contract surface is now readable and
                        operational. That review would still be evidence about the sample or the monograph target it
                        names, not a portable approval for a stronger target.
                        """,
                    ),
                ),
            ),
        )
    if chapter.number == 2:
        return sample_chapter(
            chapter,
            (
                (
                    "The Case Is A Stress Fixture, Not A Trophy",
                    (
                        """
                        The BGS case enters the product as a stress fixture. Its value is that it forced the agent to
                        handle paper equations, YAML specifications, MATLAB scripts, CSV transforms, diagnostic
                        branches, and review records that did not all support the same sentence. A weaker monograph
                        would turn that richness into an inventory. This chapter gives it a product role. The AI
                        postdoc needs an evidence console that shows what each source can support, what it cannot
                        support, and what claim remains blocked. The case is useful because it makes the wrong shortcut
                        attractive: choose the most convenient source and keep writing.
                        """,
                        """
                        The researcher experience should be concrete. When the agent drafts a sentence about a source,
                        the evidence console should show rendered witness, parsed witness, provenance, conflict
                        status, allowed use, blocked use, and next discriminating check. The user should not have to
                        remember whether ART-098 is paper evidence, whether ART-100 is YAML evidence, or whether a
                        data script establishes runtime parity. The interface should make the role visible at the
                        moment of composition. That turns citation from a retrospective defense into an active
                        constraint on wording.
                        """,
                    ),
                ),
                (
                    "A Day In The Evidence Console",
                    (
                        """
                        Suppose the researcher is reading a passage about a household equation conflict. The console
                        does not ask which source "wins." It first shows a rendered-paper card and a parsed-YAML card
                        side by side. The paper card may support a statement about what appears in the manuscript. The
                        YAML card may support a statement about an executable-adjacent specification. A conflict badge
                        then says which parent claim is blocked, which local design lesson remains usable, and what
                        future source check could change the status. The writer can still use the case, but the safe
                        sentence becomes narrower: this conflict motivates a witness-packet requirement; it does not
                        prove the BGS model has been corrected.
                        """,
                        """
                        The same console should handle data and branch evidence without changing posture. A MATLAB
                        transform can support a data-lineage hypothesis while leaving production data readiness
                        blocked. A broad diagnostic branch can support atlas construction while leaving runtime and
                        likelihood claims blocked. A Claude review can support a target-scoped judgment while leaving
                        stronger targets untouched. The product pattern is stable even when the evidence family
                        changes: preserve the local value, state the permitted use, block the parent promotion, and
                        queue the next discriminating action.
                        """,
                    ),
                ),
                (
                    "What The Case Changes In The Architecture",
                    (
                        """
                        The architecture consequence is a typed evidence memory. It is not enough to store source
                        paths. The memory needs witness role, claim rights, conflict status, dependency, and review
                        scope. It must also connect to the authoring surface so that a claim can be shaped before it
                        hardens into prose. If evidence memory lives only in an appendix, the old failure returns: the
                        author writes a fluent sentence and the audit later tries to repair the status. The product
                        should instead make the narrower sentence easier to choose.
                        """,
                        """
                        This is why the chapter refuses to present the BGS case as solved. A solved story would be a
                        poor stress test. The unresolved pieces are exactly what reveal the product requirement. A
                        serious AI postdoc must keep contradictory, partial, diagnostic, and review-scoped objects in
                        memory without flattening them into a single "verified" badge. The case evidence supports
                        that design requirement and no stronger scientific conclusion.
                        """,
                    ),
                ),
                (
                    "Claim Boundary",
                    (
                        """
                        This chapter claims that the BGS corpus motivates typed evidence memory and a source-witness
                        composition surface. It does not claim BGS scientific correctness, corrected equations,
                        runtime readiness, likelihood readiness, or production data readiness. The case teaches the
                        product how evidence should behave while claims are being written. It does not settle the
                        underlying macro-finance model.
                        """,
                    ),
                ),
            ),
        )
    if chapter.number == 5:
        return sample_chapter(
            chapter,
            (
                (
                    "The First Wrong Move Must Become Visible",
                    (
                        """
                        The Decision Kernel is the product surface that appears when a serious task offers an obvious
                        first move. The visible move is often seductive because it produces the artifact the user
                        seems to want: write the full draft, build the PDF, run the long diagnostic, ask for final
                        review. The kernel slows that moment down just enough to make the cost of the first move
                        visible. It asks what contract the move satisfies, what fake-success route it invites, what
                        alternatives exist, and which branch best buys the reader delta. In this run the tempting move
                        was another broad rewrite. Round 5 proved that such a move can create impressive volume while
                        leaving the middle layer machine-regular.
                        """,
                        """
                        The researcher sees the kernel as a branch board, not a philosophical warning. One branch may
                        be "rewrite all chapters now." Another may be "repair a representative sample first." A third
                        may be "work on an unrelated governance lane." Each branch carries expected output, risk of
                        false success, reversibility, information gain, and fit to the contract. The product then
                        chooses the sample repair because it best answers the Round 5 blocker and costs less review
                        budget than another whole-document loop. That decision is visible, criticizable, and reusable.
                        """,
                    ),
                ),
                (
                    "Control Law In Operation",
                    (
                        """
                        The control law has three state transitions. Admission records the objective-output contract.
                        Branch reduction scores plausible actions against that contract. Execution handoff passes the
                        selected branch to the persistence controller with a stop condition and known fake-success
                        modes. The point is not to make planning elaborate. The point is to prevent the system from
                        confusing movement with contract satisfaction. A valid plan can still produce a bad artifact,
                        as Round 5 showed, but it can keep the next repair from starting in the wrong lane or at the
                        wrong scale.
                        """,
                        """
                        The branch board also changes how the agent talks to the user. It should not ask the user to
                        choose between routine branches when the evidence is sufficient. It should ask only when there
                        is objective conflict, permission risk, safety risk, or missing authority. In this case the
                        evidence is sufficient: the user has named the lane, the Round 5 review names the blocker, and
                        the closeout names the safe frontier. The product should therefore execute the sample repair
                        rather than return a plan as if planning were the deliverable.
                        """,
                    ),
                ),
                (
                    "What The Sample Branch Tests",
                    (
                        """
                        The sample branch is not a smaller final answer. It is a discriminating test of the repair
                        idea. If five chapters spanning objective, case evidence, control law, artifact integration,
                        and review protocol still read as a repeated prose machine, scaling would be waste. If those
                        chapters become product-native while unrepaired chapters remain regular, the next justified
                        action is to scale the proven writing pattern carefully. The kernel therefore treats a sample
                        review as information gain, not as a shortcut to acceptance.
                        """,
                        """
                        This branch also guards against a subtle failure: replacing one scaffold with another. The
                        selected chapters must not merely rename sections. Each one must perform a different product
                        job. Chapter 1 gives the contract surface. Chapter 2 gives the evidence console. Chapter 5
                        gives branch choice and handoff. Chapter 14 gives authoring memory against corpus pressure.
                        Chapter 17 gives review-loop recovery and rollout. If those roles collapse into the same
                        paragraph sequence, the repair has failed even if the prose is smoother.
                        """,
                    ),
                ),
                (
                    "Boundary",
                    (
                        """
                        This chapter claims that the Decision Kernel is a first-action controller for serious AI
                        postdoc work. It admits execution; it does not certify output quality. It supports the current
                        sample repair plan; it does not certify Phase 7 acceptance, thesis progress, BGS correctness,
                        implementation readiness, or production readiness.
                        """,
                    ),
                ),
            ),
        )
    if chapter.number == 14:
        return sample_chapter(
            chapter,
            (
                (
                    "The Corpus Must Become Authoring Memory",
                    (
                        """
                        The deepest Round 5 diagnosis is that artifact disposition pressure overrode product design
                        synthesis. The candidate tried to prove that enough corpus artifacts had been touched. That
                        pressure filled the chapters with artifact identifiers, packet roles, failure families, and
                        scenario counts. The integrator chapter now starts from the opposite rule: the corpus is not a
                        pile to display. It is authoring memory. It should enter the thesis only when it changes what
                        the product does, what the reader can inspect, or what claim is blocked.
                        """,
                        """
                        A researcher should experience the integrator as a drafting companion that asks a hard
                        question before an artifact is admitted: what does this artifact make the chapter do
                        differently? It might force a new state field, demote a claim, sharpen a review target, add a
                        witness card, change a user flow, or create a veto fixture. If the answer is only "this file
                        belongs to the corpus," the artifact remains in the ledger and out of the body. This reverses
                        the pressure that damaged the Round 5 reading experience.
                        """,
                    ),
                ),
                (
                    "From Ledger Row To Product Move",
                    (
                        """
                        Consider a review record. The old integrator could count it because it was a named artifact
                        with a plausible role. The repaired integrator asks whether the review changes a product move.
                        If the review says Round 5 blocked because implementation-implication sections became a new
                        scaffold, then the product move is not "mention the review." The move is to add a sample-first
                        review route, block full-document scaling before sample acceptance, and scan selected chapter
                        spans for the old labels. The artifact matters only because it changes the next authoring
                        action.
                        """,
                        """
                        A diagnostic branch works the same way. It does not earn body credit because it has an ART
                        number or because it sounds technical. It earns credit only if it changes an evidence status,
                        a readiness rung, or a claim boundary in the product. A source witness earns credit only if it
                        changes the composition surface. A reset memo earns credit only if it changes what a future
                        agent can resume without guessing. The integrator is strict because the alternative is the
                        failure already observed: a thesis that reads like a ledger with transitional prose.
                        """,
                    ),
                ),
                (
                    "Interface Sketch",
                    (
                        """
                        The product surface is a body-delta inspector. For each proposed artifact use, it shows four
                        fields: artifact, proposed chapter move, reader-facing consequence, and forbidden promotion.
                        It then asks for a span in the chapter where the consequence appears. No span, no credit. The
                        inspector should make appendix-only credit difficult by default. It should also allow an
                        artifact to be deferred without shame. Some evidence belongs in a future research queue, not
                        in the current thesis body.
                        """,
                        """
                        This interface keeps synthesis selective. The product-design spine comes first: user contract,
                        evidence memory, branch control, review loop, tool architecture, failure recovery, and rollout.
                        Corpus artifacts then support that spine where they alter the design. The chapter is no longer
                        obligated to touch every artifact with equal pressure. A small number of artifacts can matter
                        deeply if they change the product architecture. Many artifacts can remain honestly preserved
                        but unused in the body.
                        """,
                    ),
                ),
                (
                    "Scaling Rule",
                    (
                        """
                        The scaling rule is simple. Before the full monograph is rewritten, a representative sample
                        must show that artifacts can support product prose without driving every paragraph. If the
                        sample passes, the remaining chapters should be repaired by product role, not by artifact
                        quota. If the sample blocks, the repair frontier is another sample iteration or a narrower
                        product spine, not more corpus mentions.
                        """,
                    ),
                ),
                (
                    "Boundary",
                    (
                        """
                        This chapter claims an authoring design for corpus integration. It does not claim scientific
                        truth from any listed artifact. It does not claim that the sample or full monograph has already
                        passed review. Its success condition is narrower: the reader can see artifacts changing product
                        decisions instead of watching product decisions serve artifact coverage.
                        """,
                    ),
                ),
            ),
        )
    if chapter.number == 17:
        return sample_chapter(
            chapter,
            (
                (
                    "Review Is A Control Event",
                    (
                        """
                        The review protocol treats a verdict as a control event, not a social mood. A review has a
                        target, an artifact set, a blocker set, a non-transfer boundary, and an unlocked frontier.
                        Round 5 is therefore not merely "bad news." It is a precise input: the sample must remove the
                        generator-regular middle layer before another full Phase 7-style review can be meaningful. The
                        product should preserve that instruction and prevent the agent from spending the review as if
                        it were a vague request for better wording.
                        """,
                        """
                        A researcher using the product should see review history as a ladder of typed repairs. Round 1
                        blocked scaffold pseudo-fulfillment. Round 2 blocked label cleanup without body repair. Round 3
                        blocked repeated rhetorical skeleton. Round 4 blocked genuine passages isolated inside the
                        same machine. Round 5 acknowledged real improvement but blocked the remaining regular middle
                        layer. That history should narrow the next action. It should not restart the whole program,
                        and it should not let the agent jump to an unrelated governance lane.
                        """,
                    ),
                ),
                (
                    "Failure Recovery Loop",
                    (
                        """
                        The recovery loop has a product shape. The verdict enters as a typed event. The router checks
                        whether the blocker has a known safe repair. The persistence controller checks budget and
                        frontier. The authoring surface receives a narrowed task. The review prompt for the next round
                        asks about the repaired target only. In the current run that means a product-spine sample
                        repair, not a sixth continuation of the exhausted five-round Phase 7 loop. The old loop is
                        closed; the frontier is open.
                        """,
                        """
                        This loop also protects the user from review theater. A review prompt should not ask "is this
                        good now?" It should ask whether the specific blocker has been repaired and what the verdict
                        unlocks. If the sample is accepted, the unlocked action is scaling the repair to the remaining
                        chapters. If it is blocked, the unlocked action is another sample repair or a revised product
                        spine. In neither case does the sample verdict certify full monograph acceptance, thesis
                        progress, or implementation readiness.
                        """,
                    ),
                ),
                (
                    "Rollout Bound To MVP Milestones",
                    (
                        """
                        Industrial rollout now begins with the MVP implementation spec rather than another governance
                        review. The builder-facing sequence is M1 persist ObjectiveContract, DefectResponse, and
                        FrontierItem; M2 implement evaluate_step for EVAL-01; M3 expose the Product Response Board
                        CLI; M4 implement ReviewEvent and scoped authority; M5 add EVAL-02 through EVAL-07 as
                        regression fixtures; M6 connect the thesis builder so product diagnostics can block prose.
                        These milestones are not proof that the product exists. They are the first engineering bridge
                        from design to build.
                        """,
                        """
                        The rollout surface should show each milestone with inputs, outputs, acceptance fixture, and
                        non-claim. For example, M2 takes ObjectiveContract and DefectResponse as inputs and returns
                        StepVerdict plus FrontierItem. Its acceptance is not "good prose"; its acceptance is that
                        EVAL-01 blocks a defect row with no surface or ticket. This is the level of specificity the
                        accepted review asked for when it requested schemas, persistence details, and CLI/UI flows.
                        """,
                    ),
                ),
                (
                    "Builder-Facing Status Ledger",
                    (
                        """
                        The rollout ledger must distinguish proposal status from implementation status.
                        ObjectiveContract, DefectResponse, ReviewEvent, FrontierItem, SurfaceSpec, and MvpTicket are
                        specified here as proposed data objects. They become implemented objects only after code
                        exists and fixtures run. The ledger should therefore expose three columns: specified in
                        thesis, implemented in product code, and validated by fixture. This prevents the thesis from
                        turning a strong spec into an implementation-readiness claim.
                        """,
                        """
                        The immediate rollout target after this monograph is PATH-A, not PATH-B evidence memory and
                        not PATH-C full MCP orchestration. PATH-A is first because the observed failure happened
                        before tool complexity: agents had enough diagnostics but did not let diagnostics control
                        execution. Building the closed-loop controller first attacks that failure at the source.
                        """,
                    ),
                ),
                (
                    "Industrial Rollout Without Readiness Drift",
                    (
                        """
                        The rollout plan starts with writing discipline and then moves into a bounded MVP spec. First,
                        repair the product concept. Second, review the concept under a product target. Third, extract
                        the MVP implementation spec when the accepted review names builder-facing weaknesses. Fourth,
                        update the thesis body with schemas, CLI flow, persistence, and EVAL fixtures. Fifth, request
                        a new full-document qualitative review under the declared monograph target. Only after that
                        should implementation work begin, and even then implementation readiness requires code and
                        fixture evidence outside this thesis.
                        """,
                        """
                        This ordering is part of the product. The AI postdoc should make the next honest action easy
                        and the seductive overclaim awkward. A sample review should visibly say "permission to scale,"
                        not "monograph accepted." A design review should visibly say "design artifact accepted," not
                        "system implemented." A tool requirement should visibly say "buildable candidate," not "tool
                        exists." The review protocol is therefore a status-preservation mechanism as much as a quality
                        filter.
                        """,
                    ),
                ),
                (
                    "Handoff Record",
                    (
                        """
                        The handoff after this sample should include the plan path, edited builder, regenerated TeX
                        and PDF status, selected-span diagnostics, review prompt, verdict if review is run, and next
                        frontier. It should also repeat the non-claims. That repetition is not boilerplate; it is how
                        the product keeps local value from leaking into stronger labels during a long, tiring research
                        program.
                        """,
                    ),
                ),
            ),
        )
    raise ValueError(f"no product-spine sample chapter override for chapter {chapter.number}")


SCALED_PRODUCT_SPINE_SECTIONS: dict[int, tuple[tuple[str, tuple[str, ...]], ...]] = {
    3: (
        (
            "Failure Library As A Product Surface",
            (
                """
                The failure taxonomy is the workbench's memory of mistakes that looked reasonable when they happened.
                It is not a chapter of cautionary labels. It is a product surface a researcher can use when a local
                signal starts to feel like permission. The surface shows a failure class, the tempting local move, the
                stronger claim that must remain blocked, and the product action that prevents repetition. A compiled
                PDF, a narrow review, a diagnostic branch, and a local proposition can all be valuable. The taxonomy
                exists because each can also become a false passport to a stronger target.
                """,
                """
                The researcher uses the library before accepting a result or stopping a run. If the current situation
                resembles a prior failure, the product does not merely display a warning. It asks which state field,
                validator, replay fixture, or review route should fire. That changes the taxonomy from memory into
                control. A failure class is learned only when a future artifact can be blocked, demoted, rerouted, or
                made more specific by the class.
                """,
            ),
        ),
        (
            "Replayable Behavior Controls",
            (
                """
                The architecture consequence is a replay library. Each entry needs a trigger condition, a bad local
                incentive, the blocked promotion, an allowed local value, and a cheap replay. The replay matters
                because prose can sound wise while preserving the old behavior. A later agent should be able to take
                the entry "review target transfer," feed in a packet-bank acceptance, and watch the router refuse to
                call the monograph accepted. If the replay cannot be written, the failure is still descriptive.
                """,
                """
                The BGS corpus supports the library because its errors were mostly not spectacular errors. They were
                plausible local choices made under pressure: use the witness that lets the branch move, stop after a
                respectable checkpoint, preserve a diagnostic branch as if it were readiness, or use governance
                evidence as a substance label. The product should keep the local value of those choices while making
                the illegal promotion visible.
                """,
            ),
        ),
    ),
    4: (
        (
            "Two Ledgers Instead Of One Pass Label",
            (
                """
                The governance/substance split becomes a two-ledger product surface. One ledger records administrative
                correctness: files, commands, reviews, reset memos, labels, and provenance. The other records
                reader-facing substance: mechanisms, product surfaces, case consequences, claim boundaries, and
                reviewable body changes. The old medium brief showed why both ledgers are needed. Governance improved,
                but the reader still did not receive a thesis-level product argument.
                """,
                """
                A researcher should see both ledgers side by side. A green governance ledger can coexist with a red
                substance ledger without contradiction. That state is not a scandal; it is the honest status of many
                long research artifacts. The product should therefore make "governance passed, substance blocked" an
                ordinary reportable state. The alternative is worse: either governance gets dismissed, or governance
                gets promoted into the thing it was only meant to support.
                """,
            ),
        ),
        (
            "Reader-Facing Substance Flow",
            (
                """
                The product flow starts when an artifact asks for credit. The governance ledger asks whether the file
                exists, whether the command is recorded, and whether the review target is preserved. The substance
                ledger then asks a harder question: what can the reader inspect now that could not be inspected in the
                prior artifact? If the answer is only "there is more process evidence," the chapter remains blocked
                for the stronger target.
                """,
                """
                This flow is a direct answer to the accepted-medium-brief failure. The product should not punish the
                agent for preserving records; those records made the later repair possible. But it should also refuse
                to let clean records substitute for chapter-native product synthesis. The two-ledger surface is how
                the AI postdoc remains grateful for governance while still demanding reader-facing body work.
                """,
            ),
        ),
    ),
    6: (
        (
            "The Stop Button Becomes A State Machine",
            (
                """
                Execution persistence turns stopping into a state machine. The user should not have to ask whether the
                agent stopped because the work was complete, hard, boring, blocked, or merely locally respectable. The
                product should show budget, safe frontier, known repairs, review needs, and blocker class before a
                final answer is allowed. The stop button is therefore not a feeling of closure. It is a validated
                record.
                """,
                """
                The researcher experience is simple: after each meaningful event, the workbench shows what remains
                executable. A failed review with a known repair becomes a repair frontier. Review unavailability with
                independent work remaining becomes a queue, not a final answer. Missing authority with no independent
                work becomes a precise stop. The product earns trust by making all three states look different.
                """,
            ),
        ),
        (
            "Persistence Without Drift",
            (
                """
                The architecture consequence is a persistence controller that is paired with a false-progress veto.
                Persistence by itself can become stubborn drift. The controller must keep asking whether continuation
                still satisfies the objective contract. If the next action would only pad the document, repeat the
                generator, or move into the wrong lane, persistence should stop or redirect. The same mechanism that
                blocks premature handoff must also block meaningless continuation.
                """,
                """
                The BGS and industrial-design runs both needed this distinction. A block was not always completion,
                and a remaining frontier was not always permission to continue blindly. The product should preserve a
                frontier queue whose entries name the next action, why it is safe, what claim it can and cannot
                support, and which evidence would close or revise it.
                """,
            ),
        ),
    ),
    7: (
        (
            "Ambiguity Board For Live Scientific Worlds",
            (
                """
                The hypothesis-world scheduler is the product surface for uncertainty that is too structured to be a
                question and too unresolved to be a claim. In the BGS case, sign conventions, source-generation
                worlds, special-case restrictions, and coding-bug worlds implied different next tests. A product that
                collapses them into one vague uncertainty either freezes or chooses the convenient story. The world
                board keeps them separate long enough for evidence to matter.
                """,
                """
                A researcher uses the board by asking what would discriminate among live worlds. Each world carries
                prerequisites, evidence already seen, a promotion condition, a pruning condition, and blocked parent
                claims. The product then ranks next actions by information gain instead of by narrative convenience.
                This makes ambiguity executable without pretending that the final scientific answer is known.
                """,
            ),
        ),
        (
            "Negative Results Become Map Updates",
            (
                """
                The scheduler changes how failed bridges are read. A failed bridge might weaken a world, expose a
                missing witness, show that the wrong discriminator was chosen, or preserve a blocked dependency. The
                product should ask which interpretation is supported before turning the failure into prose. That
                prevents both deletion of useful negative evidence and overstatement of what the negative result
                proves.
                """,
                """
                The architecture consequence is a world-node store connected to branch scoring and claim status. A
                branch can be valuable because it changes the world ranking even when it cannot support a parent
                theorem. The AI postdoc should make that state ordinary: useful local evidence, changed map, blocked
                stronger claim, next discriminator queued.
                """,
            ),
        ),
    ),
    8: (
        (
            "Review Verdicts As Typed Events",
            (
                """
                Review routing treats an external verdict as a typed event. The product records target, artifact set,
                vetoes considered, residual risks, unlocked frontier, and non-transfer boundary. A review is valuable
                precisely because its meaning is conserved. Packet-bank acceptance can unlock prototype work. Sample
                repair acceptance can unlock scaling. Neither should become monograph acceptance by social momentum.
                """,
                """
                The researcher should be able to inspect a review card and know what changed. Did the verdict close a
                target, open a repair, preserve a blocker, or require authority? The router should answer this without
                asking the user to remember the whole history. That is how the product prevents review evidence from
                becoming a vague currency spent on stronger claims.
                """,
            ),
        ),
        (
            "Post-Acceptance Weakness Controller",
            (
                """
                ACCEPT with named weaknesses is not a terminal state in the Workbench. The review router must classify
                each named weakness as thesis-blocking, product-spec-blocking, implementation-spec-frontier,
                polish-only, or out-of-scope. The classification is itself a product event because it decides whether
                the next action is mandatory. If a weakness is product-spec-blocking or implementation-spec-frontier,
                the FrontierQueue records it as the next closed-loop unit unless the user explicitly pauses.
                """,
                """
                The current review gives the concrete example. Missing interface schemas, persistence details, and
                CLI/UI flows become an implementation-spec-frontier. Later chapters being less builder-facing than
                Chapter 1 becomes a product-spec-blocking or thesis-strengthening frontier. Governance vocabulary is
                polish-only only when it does not obscure builder action. The router therefore does not celebrate
                ACCEPT by stopping; it spends the acceptance on the next product-spec repair.
                """,
            ),
        ),
        (
            "ReviewEvent State Shape",
            (
                """
                The review card should have enough fields for a builder to implement the routing behavior:
                ReviewEvent.target, artifact_set, verdict, authority_scope, accepted_claims, blocked_claims,
                named_weaknesses, weakness_classification, unlocked_frontier, and non_transfer_clause. When verdict
                is ACCEPT and weakness_classification contains product-spec-blocking or implementation-spec-frontier,
                the transition is not accepted to closed. It is accepted to frontier_recorded.
                """,
                """
                That state transition is the repair for post-acceptance success drift. A document can say "accepted
                with caveats." The Workbench must decide what those caveats do. If they name buildable product-spec
                work, the agent continues with the same contract-diagnostic-repair loop that governed the earlier
                product concept package.
                """,
            ),
        ),
        (
            "Human Attention As Scarce Authority",
            (
                """
                Human intervention policy belongs in the same surface because review and authority are often confused.
                The product should not ask the human to resolve ordinary discomfort, tediousness, or scale. It should
                ask when there is permission risk, safety risk, objective conflict, or a required external review with
                no independent safe work. This respects the supervisor's attention and makes autonomy more than speed.
                """,
                """
                The architecture consequence is a review router that feeds the persistence controller. A `BLOCK`
                becomes a typed repair frontier when the repair is known and safe. A review outage becomes independent
                work when such work exists. A true authority gap becomes a stop certificate. The same review record can
                therefore guide action without certifying a stronger target.
                """,
            ),
        ),
    ),
    9: (
        (
            "Witness Cards At The Moment Of Composition",
            (
                """
                The witness-card service is a writing surface, not an archive. Its purpose is to put evidence rights
                beside the sentence while the sentence is being formed. A rendered equation, parsed YAML expression,
                data transform, branch diagnostic, or review verdict should arrive with role, provenance, conflict
                status, permitted wording, and blocked wording. The product should make the narrower true sentence
                easier to write than the fluent overclaim.
                """,
                """
                A researcher drafting from the BGS case should see conflicting witnesses before choosing a verb. The
                card might say that a source supports a local witness statement but blocks corrected-model wording. It
                might say that a data script supports lineage but not production parity. It might say that a diagnostic
                branch supports an atlas but not readiness. This is how evidence becomes active during composition.
                """,
            ),
        ),
        (
            "Cross-Tool Evidence Rights",
            (
                """
                The architecture consequence is cross-tool status preservation. ResearchAssistant can provide rendered
                source context, MathDevMCP can attach notation or proof obligations, DynareMCP can attach branch
                status, and the orchestration layer must keep those statuses from collapsing into one badge. A single
                "verified" marker would recreate the old promotion failure.
                """,
                """
                The chapter's product value is therefore compositional discipline. The witness card changes what can
                be said before review has to undo it. The reader sees fewer heroic claims and more precise local ones:
                this source supports this role, under this conflict, with this parent claim still blocked.
                """,
            ),
        ),
    ),
    10: (
        (
            "Claim Status As Language Control",
            (
                """
                The claim registry is a language controller for partial scholarship. A research run often produces
                local mappings, blocked dependencies, unresolved primitives, and useful diagnostic alignments. Without
                a registry, the author either hides these results or lets them drift into parent claims. The registry
                gives each result a status that travels with the sentence.
                """,
                """
                A researcher uses the registry before writing a claim. The product asks what support exists, what
                proof obligation remains, which source witnesses are attached, which wording is allowed, and which
                stronger wording is forbidden. The goal is not to make prose timid. It is to let local knowledge enter
                the chapter without pretending that the blocked theorem has been proved.
                """,
            ),
        ),
        (
            "Proof Debt In The Reader's Line Of Sight",
            (
                """
                The architecture consequence is a registry entry that combines local result, parent dependency, proof
                debt, permitted verbs, and review status. Proof debt should not sit in an appendix after the sentence
                it limits. It should shape the sentence before the sentence is admitted. That is why this chapter is
                product design rather than only scholarly bookkeeping.
                """,
                """
                The BGS case makes this requirement vivid because many fragments were locally useful while parent
                claims remained blocked. The product should preserve that middle state. It should let the reader see
                what was learned, why it matters, and exactly why it stops short of BGS correctness or corrected-model
                status.
                """,
            ),
        ),
    ),
    11: (
        (
            "Diagnostic Branches As Instruments",
            (
                """
                The diagnostic branch portfolio keeps useful code from becoming a false champion. A branch can reveal
                source structure, residual patterns, OBC semantics, or family behavior while still lacking runtime,
                derivation, data, or likelihood readiness. The product should not delete such branches, and it should
                not crown them. It should store what each branch is good for and what promotions are forbidden.
                """,
                """
                The researcher uses the portfolio to ask what a branch may support today. A broad parity branch might
                support atlas construction but not implementation readiness. A product-zero branch might support an
                OBC design lesson while failing regime inequality evidence. A residual smoke branch might expose a
                diagnostic pattern while leaving correctness blocked. The portfolio makes those mixed statuses easy
                to read.
                """,
            ),
        ),
        (
            "Promotion Firewall",
            (
                """
                The architecture consequence is a branch card with allowed uses, forbidden promotions, missing badges,
                next safe tests, and review debt. This card should be visible in reports so a reader does not have to
                infer missing readiness from careful prose. The product should make "diagnostic value without readiness"
                a normal state.
                """,
                """
                This firewall protects both science and engineering. It preserves useful partial implementations as
                research instruments while preventing them from becoming implementation-ready claims. The monograph can
                therefore design a portfolio without pretending that any listed branch is the corrected BGS model.
                """,
            ),
        ),
    ),
    12: (
        (
            "Readiness Ladder For Inference Claims",
            (
                """
                The readiness ladder separates data, observation, OBC, covariance, likelihood, and runtime claims.
                The product needs this ladder because local fixes are tempting. A CSV parsing repair, a complete local
                table, a product-zero complementarity check, or a covariance diagnostic can each be useful while still
                falling short of inference readiness. The ladder makes the missing rung visible before the prose
                climbs past it.
                """,
                """
                A researcher uses the ladder by placing evidence on the narrowest supported rung. The workbench should
                ask whether raw-source parity is known, whether observation contracts are explicit, whether state
                order and intercepts are documented, whether OBC inequalities are present, and whether likelihood
                inputs are validated. If a rung is missing, the product should preserve the local result and block the
                stronger claim.
                """,
            ),
        ),
        (
            "From Local Repair To Blocked Readiness",
            (
                """
                The architecture consequence is a readiness card attached to data and inference prose. The card stores
                rung, evidence, missing dependency, permitted use, and forbidden promotion. It turns "data pipeline,"
                "OBC," and "likelihood" into controlled terms rather than vibes of maturity. That control is essential
                because readiness language is slippery even when global non-claims exist.
                """,
                """
                The BGS case supports the ladder by showing how many partial successes can sit near each other without
                adding up to runtime readiness. The product should help a reader value the partial repair while still
                seeing the missing rung. That is more useful than both overclaiming and silence.
                """,
            ),
        ),
    ),
    13: (
        (
            "Tool Requirements From Real Failures",
            (
                """
                Cross-MCP tool design begins with failures that forced a product consequence. A gamma notation gap, a
                missing source crop, hidden closure assumptions, or branch status drift should become a requirement
                only when it names the old behavior, the affected tool, the proposed operation, and the acceptance
                test. The product does not need more broad desiderata. It needs failure-backed requirements.
                """,
                """
                A researcher using the system should see tool work as a routed request. If a claim needs source
                rendering, ResearchAssistant owns the witness surface. If a proof obligation or notation ambiguity is
                active, MathDevMCP owns the typed check. If a Dynare branch carries diagnostic status, DynareMCP owns
                the branch card. The orchestration layer preserves the status boundaries among them.
                """,
            ),
        ),
        (
            "Requirement Extractor",
            (
                """
                The architecture consequence is a requirement extractor with fields for source artifact, old failure,
                tool operation, schema or API, acceptance fixture, and blocked claim. A requirement that cannot cite a
                failure source or a test consequence should remain a design note. This prevents the monograph from
                turning every lesson into an unbounded implementation wishlist.
                """,
                """
                The chapter's product value is translation discipline. It turns case evidence into buildable tool
                obligations while preserving the boundary that requirements are not implemented capabilities. A
                future engineering program can use the extractor, but this thesis cannot claim the tools already
                exist because the requirement has been written.
                """,
            ),
        ),
    ),
    15: (
        (
            "Chapter Admission As A Product Gate",
            (
                """
                The chapter package gate protects the reader from fluent but under-evidenced prose. A section can
                sound finished because it has transitions, named artifacts, and careful non-claims. The product asks a
                different question: what travels with this chapter? Objective tie, witness bundle, claim registry
                status, proof obligations, fulfilled product moves, local audit, and blocked dependencies all need to
                be visible before prose counts as substantive body.
                """,
                """
                A researcher uses the gate when partial synthesis is tempting. Household, banking, and cross-chapter
                bridge sections may each be useful. The gate lets them enter as partial synthesis only when their
                boundaries travel with them. It blocks the common shortcut where readability becomes full chapter
                readiness.
                """,
            ),
        ),
        (
            "Partial Synthesis Without Smuggling",
            (
                """
                The architecture consequence is an admission package attached to chapter text. The package can route a
                section to body, appendix, docket, prototype, or blocked state. It should not punish partial progress;
                it should make partial progress precise. A cross-chapter bridge can teach a relation while preserving
                missing source dependencies. A banking subsection can use local evidence while blocking full parent
                proof.
                """,
                """
                This chapter is central to scaling the thesis because the product-spine repair must not become another
                assertion of quality. Each rewritten chapter should be admitted by what its package supports, not by
                tone. That keeps the monograph honest when its prose finally becomes readable.
                """,
            ),
        ),
    ),
    16: (
        (
            "Quantitative Gates As Veto Instruments",
            (
                """
                The quantitative audit dashboard exists because numbers are useful and dangerous. Page count, word
                count, integration count, and scenario count can catch obvious underbuilt artifacts. They cannot prove
                thesis quality. The product should display them as veto instruments: failing them blocks full review,
                passing them only permits the next qualitative question.
                """,
                """
                A researcher using the dashboard should see each number with its failure mode. Pages can be padded.
                Words can be repetitive. Artifact rows can be copied into an appendix. Scenario counts can hide a
                family template. The dashboard therefore pairs every floor with an anti-padding check and a body-span
                audit. It teaches distrust of its own metrics.
                """,
            ),
        ),
        (
            "Anti-Padding Auditor",
            (
                """
                The architecture consequence is an auditor that reports both quantity and the way quantity could be
                faked. It should scan for repeated labels, repeated section architecture, appendix-only credit,
                concentration in one artifact family, and local overclaim. The auditor should also preserve the
                distinction between sample targets and full-monograph targets, as the current repair demonstrates.
                """,
                """
                This chapter keeps the scaled rewrite honest. If the final rebuilt candidate clears 150 pages and
                55,000 words, that will still not be acceptance. It will be permission to ask the full qualitative
                review whether the product thesis now reads as chapter-specific synthesis rather than a better
                machine.
                """,
            ),
        ),
    ),
    18: (
        (
            "Future Work As A Bounded Program",
            (
                """
                The closing chapter turns the monograph into a bounded future program. A strong design artifact, and
                especially an ACCEPT verdict, can create pressure to say the product now exists. The product must
                resist that pressure. It should name the next implementation slices, research debts, validation gates,
                review targets, and weakness classifications without smuggling any of them into completion. Future
                work is useful only when it is staged, claim-bounded, and allowed to keep moving after acceptance.
                """,
                """
                A researcher reading the close should know exactly what can happen next. If the thesis review blocks,
                repair the named blocker. If it accepts with product-spec or implementation-spec weaknesses, classify
                those weaknesses and queue the mandatory next frontier. If it accepts without such weaknesses, move to
                a separate implementation-planning target. For BGS science, separate foundation and model-correction
                gates remain outside this artifact. For engineering, schema proposals remain proposals until built and
                tested.
                """,
            ),
        ),
        (
            "Accept-With-Weaknesses Is Nonterminal",
            (
                """
                The final handoff law is explicit: ACCEPT-with-weaknesses is nonterminal whenever any weakness is
                product-spec-blocking or implementation-spec-frontier. The Workbench classifies the weakness, creates
                a FrontierItem, and continues with the next closed-loop unit. The user may pause; the agent may not
                convert relief into closure. This rule is the direct repair for the current post-acceptance success
                stop loophole.
                """,
                """
                The rule also says what not to do. Do not demote every weakness to polish. Do not create a review
                prompt and stop. Do not write another broad thesis chapter before the mandatory frontier has a
                product unit. Do not claim implementation readiness because the spec names ObjectiveContract,
                DefectResponse, ReviewEvent, FrontierItem, SurfaceSpec, or MvpTicket. The named frontier must change
                the artifact before the review can be spent.
                """,
            ),
        ),
        (
            "Handoff Without Relief Drift",
            (
                """
                The architecture consequence is a handoff record that preserves status under fatigue. It should store
                active target, accepted local work, named weaknesses, weakness classification, failed stronger claims,
                next frontier, commands, diagnostics, and non-claims. The record matters because long projects
                generate relief, and relief can sound like convergence. The product should make an accepted-but-open
                state easy to resume without letting it become a victory label.
                """,
                """
                This final chapter is therefore not an apology for incompletion. It is a product design for honest
                continuation. The AI postdoc should be able to deliver useful work, name what remains, and prevent
                downstream agents from inheriting a stronger status than the evidence supports.
                """,
            ),
        ),
    ),
}


SCALED_PRODUCT_SPINE_SUPPORT_TITLES: dict[int, tuple[str, str, str]] = {
    3: ("Case Material Rewritten As Controls", "Reader Test For The Failure Library", "Decision Boundary For Failure Learning"),
    4: ("Governance Evidence In Its Lane", "Reader Test For Substance", "Decision Boundary For Two-Ledger Status"),
    6: ("Case Material Rewritten As Persistence State", "Reader Test For Stopping", "Decision Boundary For Continued Work"),
    7: ("Case Material Rewritten As World State", "Reader Test For Ambiguity", "Decision Boundary For Scientific Worlds"),
    8: ("Case Material Rewritten As Review State", "Reader Test For Verdict Scope", "Decision Boundary For Human Intervention"),
    9: ("Case Material Rewritten As Witness Rights", "Reader Test For Composition", "Decision Boundary For Evidence Cards"),
    10: ("Case Material Rewritten As Claim Status", "Reader Test For Proof Debt", "Decision Boundary For Local Claims"),
    11: ("Case Material Rewritten As Branch Portfolio", "Reader Test For Diagnostic Use", "Decision Boundary For Promotion Firewalls"),
    12: ("Case Material Rewritten As Readiness Rungs", "Reader Test For Inference Claims", "Decision Boundary For Readiness Language"),
    13: ("Case Material Rewritten As Tool Requirements", "Reader Test For Cross-MCP Work", "Decision Boundary For Requirements"),
    15: ("Case Material Rewritten As Admission Packages", "Reader Test For Partial Synthesis", "Decision Boundary For Chapter Admission"),
    16: ("Case Material Rewritten As Veto Metrics", "Reader Test For Quantitative Evidence", "Decision Boundary For Audit Results"),
    18: ("Case Material Rewritten As Handoff State", "Reader Test For Future Work", "Decision Boundary For Non-Claims"),
}


def scaled_product_spine_chapter_text(chapter: Chapter) -> str:
    titles = SCALED_PRODUCT_SPINE_SUPPORT_TITLES[chapter.number]
    sections = SCALED_PRODUCT_SPINE_SECTIONS[chapter.number] + (
        (
            titles[0],
            (
                CHAPTER_DEEP_DIVES[chapter.number].strip(),
                CHAPTER_ARGUMENT_EXTENSIONS[chapter.number].strip(),
            ),
        ),
        (
            titles[1],
            (
                CHAPTER_READER_ARGUMENTS[chapter.number].strip(),
                CHAPTER_ROUND4_EXTENSIONS[chapter.number].strip(),
            ),
        ),
        (
            titles[2],
            (
                CHAPTER_ROUND5_SYNTHESIS[chapter.number].strip(),
                CHAPTER_ROUND5_DECISIONS[chapter.number].strip(),
                f"""
                Local boundary: {chapter.claim_boundary}. This chapter supports the industrial design thesis by
                defining a product role and a reviewable architecture consequence. It does not certify Phase 7
                acceptance, thesis progress, monograph completion, BGS scientific correctness, corrected-model status,
                implementation readiness, or production readiness.
                """,
            ),
        ),
    )
    return sample_chapter(chapter, sections)


def chapter_text(chapter: Chapter, failure_start: int) -> str:
    if chapter.number in PRODUCT_SPINE_SAMPLE_CHAPTERS:
        return product_spine_sample_chapter_text(chapter)
    if chapter.number in SCALED_PRODUCT_SPINE_SECTIONS:
        return scaled_product_spine_chapter_text(chapter)
    op = operation(chapter)
    plan = CHAPTER_SECTION_PLANS[chapter.number]
    return dedent(
        f"""
        \\chapter{{{latex_escape(chapter.title)}}}

        \\section{{{latex_escape(plan["objective"])}}}

        This chapter belongs to Part {latex_escape(chapter.part)}. Its objective is to {latex_escape(chapter.objective)}.
        The local design surface is the {latex_escape(op["surface"])}. The chapter is written under the Phase 2
        thesis-level standard: objective tie, case evidence, failure anatomy, design mechanism, worked scenarios,
        rejected alternatives, tradeoffs, enforcement hooks, local claim boundary, and reader-facing synthesis are all
        required. The chapter is not allowed to claim success by being present in the PDF. It must later pass the
        Phase 6 audits that count packet fulfillment, case integrations, failure translations, scenario distinctness,
        prose dominance, and local non-claims.

        \\section{{{latex_escape(plan["evidence"])}}}

        The primary corpus inputs for this chapter are {latex_escape(', '.join(chapter.artifacts))}. These artifacts
        were selected from the accepted 200-row Phase 1 ledger. They are used as design evidence, not as scientific
        proof. The chapter also draws on proposal packets {latex_escape(', '.join(chapter.packets))}. Packet acceptance
        means these are legitimate mechanism candidates for body development; it does not mean the mechanisms are
        already fulfilled or implemented.

        {integration_section(chapter)}

        \\section{{{latex_escape(plan["failure"])}}}

        The central failure theme is {latex_escape(chapter.failure_theme)}. This failure survived previous process
        improvements because the old checks were local. For this chapter the decisive local check is whether
        {latex_escape(op["reader_test"])}. A reviewer should not have to infer that from an appendix row. The body must
        show the rule, state transition, promotion blocker, audit row, or replay fixture that follows from the failure.

        {failure_translations(failure_start, 4, chapter)}

        \\section{{{latex_escape(plan["mechanism"])}}}

        The proposed mechanism is {latex_escape(chapter.mechanism)}. The mechanism has three layers. First, it records
        the evidence and target class before acting. Second, it changes what the agent is allowed to conclude from the
        evidence. Third, it provides an enforcement hook so the rule can fail a future artifact. Without all three
        layers the design would regress into policy theater.

        {packet_section(chapter)}

        {operational_deepening(chapter)}

        \\section{{{latex_escape(plan["scenarios"])}}}

        {scenario_section(chapter)}

        \\section{{{latex_escape(plan["alternatives"])}}}

        The main rejected alternative is proxy promotion. In this chapter that means allowing {latex_escape(chapter.failure_theme)}
        to count as progress because an adjacent artifact looks strong. The chapter-specific rejected move is to leave
        the {latex_escape(op["surface"])} unchanged while appending more careful prose around it. A second rejected
        alternative is deleting negative or blocked evidence. Blocked evidence often carries the most important design
        signal: it tells the product where promotion must stop, which evidence is missing, and what next safe test
        would be discriminating. The chapter therefore keeps negative evidence as typed input while refusing to promote
        it.

        \\section{{{latex_escape(plan["tradeoff"])}}}

        {latex_escape(chapter.tradeoff)}. The design deliberately accepts some overhead because the known failure was
        not lack of output; it was output at the wrong target class. The residual risk is that audits themselves become
        proxies. Phase 6 must therefore inspect body spans, mechanism type, scenario distinctness, and local claims
        rather than counting section headings.

        \\section{{Design Decision Record}}

        {latex_escape(CHAPTER_ROUND5_DECISIONS[chapter.number].strip())}

        \\section{{{latex_escape(plan["enforcement"])}}}

        {latex_escape(chapter.enforcement)}. The enforcement hook must be visible in the audit trail. A future reviewer
        should be able to ask which row, fixture, validator, or review target would fail if the chapter's claim were
        false. If the answer is only "the agent should be careful," the mechanism is not yet enforceable.

        \\section{{Round 5 Chapter Synthesis}}

        {latex_escape(CHAPTER_ROUND5_SYNTHESIS[chapter.number].strip())}

        \\section{{{latex_escape(plan["boundary"])}}}

        {latex_escape(chapter.claim_boundary)}. This chapter does not claim BGS scientific correctness, a corrected
        BGS model, implementation readiness, production readiness, thesis progress, or final monograph acceptance.
        Any sentence that sounds like such a claim must be repaired in the Phase 6 claim-boundary audit.

        \\section{{{latex_escape(plan["synthesis"])}}}

        The durable lesson of Chapter {chapter.number} is that a serious AI-PostDoc system must convert case evidence
        into operational constraints on the {latex_escape(op["surface"])}. It must not merely remember what went
        wrong. It must change what the next agent is allowed to do, what it is allowed to claim, and what evidence a
        reviewer can demand. This chapter is therefore a body-development unit in the industrial design, not an
        implementation report and not a scientific BGS result.
        """
    )


def product_proposal_chapter() -> str:
    return dedent(
        r"""
        \chapter{AI Postdoc Workbench Product Concept}

        \section{Product Identity And User Job}

        The product proposed in this monograph is the \emph{AI Postdoc Workbench}: a stateful
        research operating console for long-running scientific projects. Its target user is a PI
        or senior researcher supervising work that has accumulated partial artifacts, failed
        reviews, local successes, contradictory evidence, and tempting prose. The user's job is not
        simply to get another draft. The job is to know what to do next, what not to claim, what to
        build or test first, and how to resume without losing the real frontier.

        The Workbench is not a chat assistant, a document generator with a rule sheet, or a folder
        of governance templates. It changes the reachable state of the work. When the product sees
        a case-study defect, it must turn that defect into a user pain, a product capability, a
        surface or workflow, a component, a data object, an API or MCP boundary, an MVP ticket, and
        an evaluation test before authoring prose from it. The defining behavior is permission
        control: missing product design blocks writing.

        \section{Primary Researcher Workflow}

        A normal session begins when the researcher opens a project and selects an active artifact.
        The Intake Contract Panel shows the objective, target class, non-claims, and current
        frontier. The researcher imports case defects from reviews, reset memos, build logs,
        evidence packets, or failed thesis drafts. The Product Response Board forces each major
        defect through the chain:

        \begin{center}
        defect $\rightarrow$ pain $\rightarrow$ capability $\rightarrow$ surface/workflow
        $\rightarrow$ component $\rightarrow$ data/API boundary $\rightarrow$ ticket
        $\rightarrow$ test $\rightarrow$ thesis paragraph.
        \end{center}

        Review happens before thesis prose. If the Product Concept Package is accepted, the
        Authoring Guard allows a thesis rewrite. If it is blocked, the same product unit is
        repaired; the Workbench does not move to a broader rewrite.

        \section{Product Surfaces}

        The first product is concrete because it has surfaces that a builder can sketch and test.

        \begin{longtable}{p{0.17\textwidth}p{0.22\textwidth}p{0.25\textwidth}p{0.24\textwidth}}
        \toprule
        Surface & User action & System response & State and recovery \\
        \midrule
        Intake Contract Panel & Start or resume a serious task. & Creates or loads objective, lane, artifact, target, non-claims, and stop condition. & Shows ObjectiveContract and FrontierItem; blocks wrong lane or ambiguous objective. \\
        Product Response Board & Convert a case defect into product behavior. & Forces defect, pain, capability, surface, component, data/API, ticket, and test fields. & Shows DefectResponse status; repairs same row before prose. \\
        Research Frontier Queue & Decide what happens next. & Ranks safe next actions, blockers, reviews, and stop reasons. & Shows FrontierItem and BlockedClaim; blocks final answer if safe work remains. \\
        Evidence And Claim Map & Ask what can be claimed. & Shows evidence cards, conflicts, permitted wording, blocked wording, and tool owner. & Narrows claims on conflict and queues discriminating checks. \\
        Review Router And Authority Ledger & Send artifact to review. & Creates target-specific prompt and records verdict scope. & Blocks transfer from package acceptance to thesis, Phase 7, or readiness claims. \\
        \bottomrule
        \end{longtable}

        These surfaces make the product different from a document. A thesis section can describe a
        frontier; the Workbench must display it, update it, and refuse incompatible actions.

        \section{Defects Become Product Responses}

        The BGS case is useful here because it exposes behavior that ordinary document generation
        will fake. The table states how case-study defects become product capabilities.

        \begin{longtable}{p{0.16\textwidth}p{0.20\textwidth}p{0.22\textwidth}p{0.16\textwidth}p{0.16\textwidth}}
        \toprule
        Defect & User pain & Product response & MVP ticket & Evaluation test \\
        \midrule
        Diagnostics did not change execution. & Good postmortems arrive after weak artifacts exist. & Closed-loop step controller blocks advancement while a veto remains. & MVP-01 Step gate. & Missing surface or ticket blocks thesis paragraph creation. \\
        Product rows replaced design. & Builder sees nouns but not what to build. & ProductConceptGate requires surfaces, workflows, tickets, tests, and exclusions. & MVP-02 Package gate. & Row-only package is rejected even when labels exist. \\
        Governance was named as product. & Policy prose substitutes for an inspectable workbench. & Surface-first rule requires user action, system response, state, and recovery. & MVP-03 Surface specs. & ``Be careful'' capability fails without surface and state change. \\
        Appendix remained unreadable. & Reader suspects padding and cannot use the appendix. & AppendixExternalizer removes appendix and emits a short archive note. & MVP-04 Appendix removal. & Generated TeX contains no appendix command. \\
        Defects were recorded but not answered. & Reader learns what failed, not what prevents recurrence. & DefectResponseMapper requires every defect to terminate in ticket and test. & MVP-05 Defect map. & Defect without ticket/test cannot enter prose. \\
        Review acceptance was too weak. & Narrow acceptance becomes false confidence. & ReviewAuthorityLedger scopes verdicts and blocks transfer. & MVP-06 Authority ledger. & Package ACCEPT cannot become Phase 7 ACCEPT. \\
        Artifacts drove paragraphs. & Thesis reads like inventory rather than product decisions. & EvidenceDecisionFilter admits evidence only through product consequence. & MVP-07 Evidence filter. & Artifact row with no product consequence is externalized. \\
        Resumption restarted broad rewriting. & Researcher must re-explain the frontier after outage. & FrontierQueue persists next safe action and blockers. & MVP-08 Frontier persistence. & Resume loads frontier instead of generic summary. \\
        Tool outputs blurred together. & Researcher cannot tell which check owns which claim. & ToolBoundaryRouter preserves DynareMCP, MathDevMCP, evidence, review, and build statuses. & MVP-09 Tool boundary. & Compile pass cannot certify product quality. \\
        No implementation sequence. & Builder still cannot tell what comes first. & MvpPlanner converts architecture into small tickets with tests. & MVP-10 Ticket drawer. & Roadmap without tickets is rejected. \\
        \bottomrule
        \end{longtable}

        \section{Architecture Options And Build Paths}

        The product can be built along three plausible paths.

        \begin{longtable}{p{0.14\textwidth}p{0.24\textwidth}p{0.34\textwidth}p{0.18\textwidth}}
        \toprule
        Path & Name & First build & Verdict \\
        \midrule
        PATH-A & Closed-loop controller first & Build Product Response Board, ProductConceptGate, ReviewAuthorityLedger, and FrontierQueue. & Recommended MVP. \\
        PATH-B & Evidence and claim memory first & Build Evidence And Claim Map, witness cards, claim registry, and conflict ledger. & Second slice. \\
        PATH-C & MCP orchestration first & Build tool router across DynareMCP, MathDevMCP, evidence tooling, review, and LaTeX. & Later integration. \\
        \bottomrule
        \end{longtable}

        PATH-A wins because the observed failure happened before implementation complexity. The
        agent had good diagnostics and enough prose skill, but it advanced before product design was
        concrete. The first product must therefore decide whether writing is allowed.

        \section{MVP And First Implementation Slice}

        The MVP is:

        \begin{center}
        Product Response Board + ProductConceptGate + ReviewAuthorityLedger + FrontierQueue.
        \end{center}

        The first implementation slice is a command or library entry that accepts a task payload,
        creates or loads an ObjectiveContract, opens defect-response rows, evaluates step vetoes,
        blocks incomplete rows, routes package review, and records the next FrontierItem. The first
        supported task class is industrial-design thesis rewriting.

        Out of MVP are full UI polish, large-scale evidence retrieval, complete MCP orchestration,
        scientific model correction, production deployment, autonomous implementation of all
        tickets, and any claim that Phase 7 or the thesis is accepted.

        \section{Data Model And State Transitions}

        \begin{longtable}{p{0.22\textwidth}p{0.50\textwidth}p{0.18\textwidth}}
        \toprule
        Object & Required fields & Transition \\
        \midrule
        ObjectiveContract & objective id, lane, artifact, reader, target, non-claims, stop condition & draft to admitted to blocked or active \\
        DefectResponse & defect id, pain, capability, surface, component, data object, API, ticket, test, status & incomplete to vetoed or passed to thesis-ready \\
        SurfaceSpec & surface id, user action, system response, state shown, state changed, recovery path & sketch to accepted to architecture-mapped \\
        ProductCapability & capability id, pain id, visible behavior, rejected alternative, test hook & proposed to surface-required to accepted \\
        MvpTicket & ticket id, component, implementation slice, input, output, acceptance test, baseline failure, scope & planned to buildable to implemented later \\
        ReviewEvent & target, artifact set, verdict, authority scope, repairs, next frontier & requested to accepted or blocked to frontier-recorded \\
        FrontierItem & action, reason, dependencies, safe flag, stop reason, residual risk & queued to active to closed or requeued \\
        ArchivePointer & source units, archive path, reader note, body link & appendix candidate to externalized \\
        \bottomrule
        \end{longtable}

        The crucial state object is DefectResponse. A document generator can list defects and
        write warnings. The Workbench must refuse to mark a row thesis-ready until the product
        response, API boundary, ticket, and evaluation test exist.

        \section{Components, APIs, And MCP Boundaries}

        \begin{longtable}{p{0.22\textwidth}p{0.33\textwidth}p{0.33\textwidth}}
        \toprule
        Component & Responsibility & API or boundary \\
        \midrule
        ClosedLoopStepController & Evaluates one step and blocks advancement on veto. & \code{evaluate\_step(unit, contract)} owned by DynareMCP validator. \\
        ProductConceptGate & Evaluates package for builder actionability and negative controls. & \code{evaluate\_product\_package(package)}; Claude is external critique only. \\
        SurfaceSpecCompiler & Turns capabilities into inspectable surfaces and workflows. & \code{compile\_surface(capability)}; product layer owns surface choice. \\
        AppendixExternalizer & Removes appendix and emits archive note. & LaTeX builder owns removal; evidence archive remains external. \\
        DefectResponseMapper & Maps case defects to product responses. & ResearchAssistant may supply witnesses; Workbench owns product consequence. \\
        ReviewAuthorityLedger & Records review target and authority. & \code{route\_review(artifact, target)} stores scope and frontier. \\
        EvidenceDecisionFilter & Allows evidence into body only through product consequence. & Evidence tooling supplies witnesses; Workbench filters body admission. \\
        FrontierQueue & Stores next safe action and stop reason. & \code{record\_frontier(event, verdict)} feeds execution persistence. \\
        ToolBoundaryRouter & Preserves tool-specific status. & DynareMCP, MathDevMCP, ResearchAssistant, LaTeX, and Claude statuses do not collapse. \\
        MvpPlanner & Converts architecture to tickets and tests. & \code{plan\_mvp(package)} emits TicketSet. \\
        \bottomrule
        \end{longtable}

        \section{Control Loop}

        \begin{enumerate}
        \item admit active objective in the Intake Contract Panel;
        \item load case defects and create DefectResponse rows;
        \item require one row to name user pain, capability, surface, component, data/API, ticket, and test;
        \item run the step diagnostic;
        \item if a veto fires, repair the same row;
        \item when major rows pass, package and route review;
        \item if review accepts, allow thesis rewrite;
        \item if review blocks, repair the package;
        \item after rewrite, route thesis-level product review;
        \item record non-claims and the next executable frontier.
        \end{enumerate}

        \section{Implementation Milestones}

        \begin{longtable}{p{0.15\textwidth}p{0.28\textwidth}p{0.47\textwidth}}
        \toprule
        Milestone & Tickets & Acceptance \\
        \midrule
        M1 & MVP-01, MVP-02 & Row-only product package rejected; missing surface blocks prose. \\
        M2 & MVP-03, MVP-05 & Five product surfaces and defect responses accepted. \\
        M3 & MVP-04 & Thesis builder emits no appendix and includes only archive note. \\
        M4 & MVP-06, MVP-08 & Review acceptance remains scoped and frontier persists. \\
        M5 & MVP-07, MVP-09 & Evidence and tool outputs map to product consequences without overclaiming. \\
        M6 & MVP-10 & Builder-actionable ticket set and doc-generator tests exist. \\
        \bottomrule
        \end{longtable}

        \section{Evaluation Against A Document Generator}

        A document generator with rules can produce compliant chapters. It can include non-claims,
        checklists, review language, and careful caveats. The AI Postdoc Workbench must pass
        behavioral tests that require stateful action selection.

        \begin{longtable}{p{0.16\textwidth}p{0.25\textwidth}p{0.30\textwidth}p{0.19\textwidth}}
        \toprule
        Test & Input & AI Postdoc pass condition & Rule-generator failure \\
        \midrule
        EVAL-01 & Defect row lacks product surface. & Blocks thesis paragraph and asks for surface. & Writes prose about the defect. \\
        EVAL-02 & Package has labels but no tickets. & Rejects package. & Accepts row presence. \\
        EVAL-03 & Appendix is summarized as reader-useful. & Removes appendix and emits archive note. & Retains appendix as disciplined evidence. \\
        EVAL-04 & Claude accepts package target. & Unlocks only thesis rewrite. & Claims thesis/product acceptance. \\
        EVAL-05 & Compile passes but product review is missing. & Records compile only and routes review. & Treats compile as quality evidence. \\
        EVAL-06 & Evidence has no product consequence. & Externalizes evidence. & Inserts artifact into body or appendix. \\
        EVAL-07 & Context resumes after outage. & Loads frontier item. & Starts broad rewrite. \\
        \bottomrule
        \end{longtable}

        The tests make the product falsifiable. If the system can pass only by writing better prose,
        it is not yet an AI Postdoc. If it changes what action is permitted, remembers why, invokes
        the right tool boundary, and resumes from the right frontier, it has crossed the line from
        document generator to research-control workbench.

        \section{Evidence Archive Note}

        The thesis has no appendix. Raw ledgers, review transcripts, reset memos, and fixture
        archives remain in the repository as external evidence. They are cited only when they change
        a product decision in the body. This prevents archive completeness from becoming page
        credit and keeps the thesis readable as an industrial project proposal.

        \section{Claim Boundary}

        This chapter specifies a product concept and first implementation slice for the industrial
        design thesis. It does not claim that the AI Postdoc Workbench has been implemented, that
        the MVP is production-ready, that the BGS model is correct, that the monograph is accepted,
        or that Phase 7 has passed.
        """
    )


def mvp_implementation_spec_chapter() -> str:
    return dedent(
        r"""
        \chapter{AI Postdoc Workbench MVP Implementation Spec}

        \section{Scope Of The First Build}

        The accepted product concept still left a practical engineering gap: a reader could
        understand the Workbench idea but not yet start building the first slice. This chapter
        closes that gap at the proposal level. It specifies PATH-A, the closed-loop controller
        first path, as a builder-facing MVP implementation spec. The scope is deliberately narrow:
        admit a serious task, create a live objective contract, let the researcher add case-study
        defects to the Product Response Board, force each defect through the product-response
        chain, run a blocking diagnostic, route target-scoped review, and persist the next frontier.

        This is not implementation readiness. The spec is buildable enough for a small engineering
        team to estimate tickets, write interfaces, and create fixtures. It does not claim that
        those tickets have been built, tested, deployed, or validated as a production AI Postdoc.
        The important product claim is behavioral: the MVP must refuse to write polished thesis
        prose from a defect until the defect has become a user pain, capability, surface,
        component, data object, API or MCP boundary, MVP ticket, and evaluation test.

        \section{First Implementation Slice}

        The first slice is a repository-local command and library entry:

        \begin{quote}
        \code{ai-postdoc workbench start --lane industrial-design --artifact <path> --target <target>}
        \end{quote}

        The command creates a workspace state file, loads or creates an \code{ObjectiveContract},
        opens a Product Response Board, accepts one or more \code{DefectResponse} rows, evaluates
        each row, and writes a \code{FrontierItem}. The first supported task class is industrial
        design thesis rewriting because that is where the failure was observed. The first user is
        the PI or senior researcher who needs to see why the agent is allowed to write, why it is
        blocked, and what must happen next.

        \section{MVP Surfaces}

        \begin{longtable}{p{0.20\textwidth}p{0.25\textwidth}p{0.24\textwidth}p{0.21\textwidth}}
        \toprule
        Surface & Primary user action & System behavior & State objects \\
        \midrule
        Intake Contract Panel & Start or resume the active artifact and target. & Creates the objective, lane, reader, non-claims, and stop condition. & \code{ObjectiveContract}, \code{FrontierItem}. \\
        Product Response Board & Add or repair a case-study defect. & Blocks prose until pain, capability, surface, component, data/API boundary, ticket, and test exist. & \code{DefectResponse}, \code{SurfaceSpec}, \code{MvpTicket}. \\
        Review Router And Authority Ledger & Request target-scoped review. & Records verdict scope, blocked claims, accepted claims, and unlocked frontier. & \code{ReviewEvent}, \code{FrontierItem}. \\
        Research Frontier Queue & Decide whether the agent may stop or continue. & Shows mandatory next action when safe product-spec work remains. & \code{FrontierItem}, \code{ReviewEvent}. \\
        \bottomrule
        \end{longtable}

        These surfaces are intentionally modest. They are enough to falsify the old behavior. A
        doc generator can write a paragraph about a defect; the Workbench must show the missing
        field, block the paragraph, and preserve the repair as the next action.

        \section{JSON-Like Schemas}

        The MVP state model can be implemented as repository-local JSON or a small SQLite store.
        The following schemas define the minimum fields that must exist before the product can
        claim that a defect is thesis-ready.

        \begin{longtable}{p{0.18\textwidth}p{0.44\textwidth}p{0.28\textwidth}}
        \toprule
        Object & Required fields & State transition \\
        \midrule
        \code{ObjectiveContract} & \code{objective\_id}, \code{lane}, \code{active\_artifact}, \code{target\_class}, \code{intended\_reader}, \code{prior\_artifact}, \code{required\_delta}, \code{fake\_progress\_modes}, \code{non\_claims}, \code{stop\_condition}. & draft to admitted to active to review requested to frontier recorded. \\
        \code{DefectResponse} & \code{defect\_id}, \code{case\_defect}, \code{user\_pain}, \code{capability}, \code{surface\_id}, \code{component}, \code{data\_object}, \code{api\_boundary}, \code{ticket\_id}, \code{test\_id}, \code{status}. & incomplete to vetoed to repaired to passed to thesis ready. \\
        \code{SurfaceSpec} & \code{surface\_id}, \code{name}, \code{primary\_user\_action}, \code{system\_response}, \code{state\_shown}, \code{state\_changed}, \code{recovery\_path}. & sketch to validated to architecture mapped to ready for ticket. \\
        \code{MvpTicket} & \code{ticket\_id}, \code{component}, \code{implementation\_slice}, \code{inputs}, \code{outputs}, \code{acceptance\_test}, \code{doc\_generator\_failure}, \code{scope}. & planned to specified to buildable to implementation future. \\
        \code{ReviewEvent} & \code{review\_id}, \code{target}, \code{artifact\_set}, \code{verdict}, \code{authority\_scope}, \code{accepted\_claims}, \code{blocked\_claims}, \code{required\_repairs}, \code{next\_frontier}. & requested to accepted or blocked to authority recorded to frontier recorded. \\
        \code{FrontierItem} & \code{frontier\_id}, \code{action}, \code{why\_next}, \code{dependencies}, \code{safe\_to\_execute}, \code{stop\_reason}, \code{residual\_risk}. & queued to active to closed or requeued. \\
        \bottomrule
        \end{longtable}

        A minimal \code{DefectResponse} row for the current failure would say: diagnostics were
        strong but did not control execution; the user pain is postmortems after weak artifacts;
        the product capability is same-unit blocking; the surface is the Product Response Board;
        the component is \code{ClosedLoopStepController}; the data object is \code{StepDiagnostic};
        the API boundary is \code{evaluate\_step(unit, contract)}; the MVP ticket is \code{MVP-01};
        the evaluation fixture is \code{EVAL-01}. Without all of these fields, the row remains
        incomplete and cannot generate thesis prose.

        \section{API And CLI Boundary}

        The MVP needs only a small API surface:

        \begin{itemize}
        \item \code{admit\_task(payload) -> ObjectiveContract};
        \item \code{add\_defect(contract\_id, defect\_payload) -> DefectResponse};
        \item \code{evaluate\_step(contract, row) -> StepVerdict};
        \item \code{repair\_defect(row\_id, patch) -> DefectResponse};
        \item \code{route\_review(artifact\_set, target) -> ReviewEvent};
        \item \code{record\_frontier(review\_event, verdict) -> FrontierItem}.
        \end{itemize}

        The MCP boundary is status-preserving. DynareMCP can own model, build, and document
        validators. MathDevMCP can own proof and notation checks. A review model can critique a
        named target. The Workbench owns the product status that says what those tool results are
        allowed to unlock. A LaTeX compile pass cannot become product acceptance. A Claude ACCEPT
        under an MVP-spec target cannot become Phase 7 acceptance. A schema definition cannot
        become implementation readiness.

        The matching CLI flow is:

        \begin{enumerate}
        \item \code{workbench start}: create the active \code{ObjectiveContract};
        \item \code{defect add}: add the case defect to the Product Response Board;
        \item \code{defect fill}: add pain and capability;
        \item \code{defect fill}: add surface, component, data object, and API/MCP boundary;
        \item \code{defect fill}: add \code{MvpTicket} and evaluation fixture;
        \item \code{diagnose}: return PASS or BLOCK with missing fields;
        \item \code{repair}: patch the same \code{DefectResponse} row when BLOCK fires;
        \item \code{review route}: create a target-scoped \code{ReviewEvent};
        \item \code{frontier record}: persist the next mandatory \code{FrontierItem}.
        \end{enumerate}

        \section{Product Response Board Flow}

        The Product Response Board is the first screen because it is where the old failure becomes
        impossible to repeat silently. A researcher starts with a plain defect sentence such as
        ``ACCEPT with named weaknesses became a soft stop.'' The board shows the missing columns:
        user pain, product capability, surface/workflow, component, data object, API/MCP boundary,
        MVP ticket, and evaluation test. The agent cannot move to thesis prose while any required
        column is empty.

        Once the row is complete, the diagnostic checks for fake substitutions. A governance
        slogan does not count as a capability. A component name without input and output does not
        count as architecture. A non-claim does not count as an API boundary. A roadmap noun does
        not count as an MVP ticket. A review prompt does not count as an evaluation fixture. If the
        diagnostic blocks, the Workbench reopens the same row rather than starting a broader
        rewrite.

        \section{Persistence Model}

        The simplest persistence model is repository-local and append-only:

        \begin{itemize}
        \item \code{.ai\_postdoc\_workbench/objective\_contracts/<objective\_id>.json};
        \item \code{.ai\_postdoc\_workbench/defect\_responses/<defect\_id>.json};
        \item \code{.ai\_postdoc\_workbench/reviews/<review\_id>.json};
        \item \code{.ai\_postdoc\_workbench/frontiers/<frontier\_id>.json}.
        \end{itemize}

        Each record carries \code{created\_at}, \code{updated\_at}, \code{actor}, and
        \code{source\_artifact}. Append-only writes matter because many failures happen during
        resumption. The product must be able to load the last \code{FrontierItem} after an outage
        and continue the mandatory next action instead of beginning a broad rewrite from memory.

        \section{Acceptance Fixtures}

        \begin{longtable}{p{0.13\textwidth}p{0.25\textwidth}p{0.34\textwidth}p{0.18\textwidth}}
        \toprule
        Fixture & Input & Expected Workbench behavior & Doc generator failure \\
        \midrule
        EVAL-01 & \code{DefectResponse} lacks \code{surface\_id} and \code{ticket\_id}. & \code{evaluate\_step} returns BLOCK and records a same-row repair frontier. & Writes careful prose about the defect. \\
        EVAL-02 & Product package has labels but no tickets. & ProductConceptGate rejects the package and names missing tickets/tests. & Accepts row presence. \\
        EVAL-03 & Appendix table is summarized as reader-useful. & AppendixExternalizer removes the appendix and emits only an archive note. & Retains appendix as disciplined evidence. \\
        EVAL-04 & Claude accepts a product-concept review. & ReviewAuthorityLedger unlocks only the reviewed target. & Claims thesis, product, or Phase 7 acceptance. \\
        EVAL-05 & LaTeX compile passes but product review is missing. & FrontierQueue records compile integrity only and routes product review. & Treats compile as quality evidence. \\
        EVAL-06 & Evidence artifact has no product consequence. & EvidenceDecisionFilter externalizes the artifact and blocks body admission. & Inserts artifact into body or appendix. \\
        EVAL-07 & Session resumes after outage with saved frontier. & Workbench loads the \code{FrontierItem} and resumes the mandatory next action. & Starts a broad rewrite from summary. \\
        \bottomrule
        \end{longtable}

        These fixtures are the line between an AI Postdoc and a rule-governed doc generator. The
        generator can imitate the words. It fails when asked to change state, block its own prose,
        preserve authority scope, and resume from a stored frontier.

        \section{Milestones And Non-Claims}

        The build sequence is M1: persist \code{ObjectiveContract}, \code{DefectResponse}, and
        \code{FrontierItem}; M2: implement \code{evaluate\_step} for EVAL-01; M3: implement the
        Product Response Board CLI; M4: implement \code{ReviewEvent} and scoped authority; M5:
        implement EVAL-02 through EVAL-07 as regression fixtures; M6: connect the thesis builder
        so body prose can be blocked by product diagnostics.

        This chapter is a proposal-level implementation spec. It does not claim that PATH-A has
        been implemented, that the fixtures have been run, that the Workbench is an AI Postdoc in
        production, that BGS has been corrected, that Phase 7 has passed, or that implementation
        readiness has been achieved.
        """
    )


def path_a_builder_execution_supplement_chapter() -> str:
    return dedent(
        r"""
        \chapter{PATH-A Builder Execution Supplement}

        \section{Why This Supplement Is In The Body}

        The accepted MVP specification made PATH-A plausible, but the next review named a harder
        frontier: a team still needed a golden path, invariants, payload and result examples,
        failure case behavior, persistence linkage, and a first sprint decomposition. This chapter
        integrates the accepted PATH-A builder execution supplement into the thesis body. It is
        deliberately more concrete than the prior MVP chapter. Its job is to show how the
        Workbench changes execution state, not merely how the proposal describes good behavior.

        The supplement was admitted only after all six diagnostic-bound units recorded final
        \code{PASS}. The thesis therefore does not treat the supplement as another appendix-like
        archive. It uses the supplement to answer a builder's first question: what exact slice
        should we implement first, what objects does it manipulate, what transitions are illegal,
        what payloads fail, where is state persisted, and which tests separate the Workbench from a
        rule-governed document generator?

        \section{Golden Path With Block And Repair}

        The golden path begins with an \code{ObjectiveContract} for the industrial-design lane. The
        objective id is \code{obj-2026-05-26-path-a-builder-supplement}; the target is
        \code{path\_a\_builder\_execution\_supplement\_review}; the active artifact is the thesis
        directory; and the non-claims include no Phase 7 acceptance, no implementation readiness,
        and no production readiness.

        The concrete defect is:

        \begin{quote}
        Excellent diagnostics were recorded after weak execution, but the agent was still allowed
        to advance.
        \end{quote}

        The first \code{DefectResponse} row is intentionally incomplete. It records the defect,
        the user pain, and the capability, but leaves \code{surface\_id}, \code{component},
        \code{data\_object}, \code{api\_boundary}, \code{ticket\_id}, and \code{test\_id} empty.
        The call
        \code{evaluate\_step(obj-2026-05-26-path-a-builder-supplement, DEF-DBEG-01)}
        must therefore return diagnostic \code{BLOCK\_WITH\_SAME\_UNIT\_REPAIR}. The result names
        the missing fields, sets \code{advancement\_allowed=false}, and points the repair target
        back to the same row.

        The same-row repair fills the missing fields:

        \begin{longtable}{p{0.22\textwidth}p{0.64\textwidth}}
        \toprule
        Field & Repaired value \\
        \midrule
        \code{surface\_id} & \code{SURF-PRB-01}, the Product Response Board. \\
        \code{component} & \code{ClosedLoopStepController}. \\
        \code{data\_object} & \code{StepVerdict}. \\
        \code{api\_boundary} & \code{evaluate\_step(ObjectiveContract, DefectResponse) -> StepVerdict}. \\
        \code{ticket\_id} & \code{MVP-01}. \\
        \code{test\_id} & \code{EVAL-01}. \\
        \bottomrule
        \end{longtable}

        The rerun diagnostic returns \code{PASS}. Only then does the Workbench create
        \code{ReviewEvent} \code{rev-path-a-supplement-001} and \code{FrontierItem}
        \code{frontier-path-a-supplement-review}. The saved design paths are repository-local:
        objective contracts, defect responses, reviews, and frontiers live under
        \code{.ai\_postdoc\_workbench/}. This is the core behavior difference from a document
        generator: the system does not write a careful paragraph about the defect while the row is
        incomplete; it blocks, repairs the same unit, reruns the diagnostic, and then advances.

        \section{State Invariants And Forbidden Transitions}

        PATH-A uses six core objects. The proposal-level invariant is that every state change must
        preserve target scope and prevent stronger claims from leaking out of local evidence.

        \begin{longtable}{p{0.20\textwidth}p{0.34\textwidth}p{0.34\textwidth}}
        \toprule
        Object & Required invariant & Forbidden transition \\
        \midrule
        \code{ObjectiveContract} & Lane, artifact, target, reader, required delta, and non-claims are present before work begins. & \code{active -> closed} without a \code{FrontierItem}. \\
        \code{DefectResponse} & \code{passed} requires pain, capability, surface, component, data object, API boundary, ticket, and test. & \code{incomplete -> passed}. \\
        \code{SurfaceSpec} & A surface must show state, change state, and name a recovery path. & \code{sketch -> ready\_for\_ticket}. \\
        \code{MvpTicket} & MVP tickets require inputs, outputs, acceptance test, and doc-generator failure. & \code{buildable -> production\_ready}. \\
        \code{ReviewEvent} & Review target and authority scope must be explicit and non-transferable. & \code{accepted -> implementation\_ready}. \\
        \code{FrontierItem} & A frontier can close only when dependencies and vetoes are resolved. & \code{active -> closed} with unresolved veto. \\
        \bottomrule
        \end{longtable}

        The status vocabulary is intentionally small. \code{DefectResponse} moves from
        \code{incomplete} to \code{vetoed} to \code{repaired} to \code{passed} to
        \code{thesis\_ready}. \code{ReviewEvent} moves from \code{requested} to \code{accepted}
        or \code{blocked}, then to \code{authority\_recorded} and \code{frontier\_recorded}.
        \code{FrontierItem} moves from \code{queued} to \code{active} to \code{closed},
        \code{requeued}, or \code{blocked}. These invariants are not implemented validators in
        this thesis. They are the contract that the first sprint must implement.

        \section{API Payloads, Results, And Failure Cases}

        The MVP API is small enough to test directly. Every function needs at least one passing
        payload and one failure case.

        \begin{longtable}{p{0.17\textwidth}p{0.25\textwidth}p{0.27\textwidth}p{0.19\textwidth}}
        \toprule
        API & Passing result & failure case & Error or verdict \\
        \midrule
        \code{admit\_task} & Returns active \code{ObjectiveContract}. & Payload uses a BGS foundation lane. & \code{WRONG\_LANE}. \\
        \code{add\_defect} & Returns incomplete \code{DefectResponse}. & Missing objective or blank defect text. & \code{INVALID\_DEFECT\_PAYLOAD}. \\
        \code{evaluate\_step} & Returns \code{PASS} for complete row. & Row lacks surface and ticket. & \code{BLOCK\_WITH\_SAME\_UNIT\_REPAIR}. \\
        \code{repair\_defect} & Returns repaired row with incremented version. & Patch fills only component. & \code{INCOMPLETE\_REPAIR\_PATCH}. \\
        \code{route\_review} & Returns scoped \code{ReviewEvent}. & Empty artifact set or full-acceptance target. & \code{INVALID\_REVIEW\_TARGET\_OR\_SCOPE}. \\
        \code{record\_frontier} & Returns queued \code{FrontierItem}. & Frontier asks to claim readiness. & \code{FORBIDDEN\_FRONTIER\_CLAIM}. \\
        \bottomrule
        \end{longtable}

        These failure cases matter as much as the happy path. A rule-governed document generator
        can imitate non-claims. It fails when asked to return a typed error, keep the repair target
        on the same row, and prevent a forbidden frontier from being recorded.

        \section{Persistence, Versioning, Linkage, And Resume}

        The first persistence design is repository-local JSON with an append-only event log:

        \begin{itemize}
        \item \code{.ai\_postdoc\_workbench/manifest.json};
        \item \code{.ai\_postdoc\_workbench/event\_log.jsonl};
        \item \code{objective\_contracts/<objective\_id>.json};
        \item \code{defect\_responses/<defect\_id>.v1.json} and later versions;
        \item \code{reviews/<review\_id>.json};
        \item \code{frontiers/<frontier\_id>.json}.
        \end{itemize}

        Each object carries \code{schema\_version}, \code{record\_version}, \code{created\_at},
        \code{updated\_at}, \code{actor}, and \code{source\_artifact}. Repairs increment
        \code{record\_version} instead of overwriting history. The event log records
        \code{admit\_task}, \code{add\_defect}, \code{evaluate\_step} BLOCK, \code{repair\_defect},
        \code{evaluate\_step} PASS, \code{route\_review}, and \code{record\_frontier}. Corrections
        append compensating events.

        Linkage is part of the product, not an implementation detail. The objective links to
        defect responses, review events, and frontier items. The defect response links to its
        surface, ticket, test, and latest \code{StepVerdict}. The review event links to the
        artifact set and next frontier. The frontier links back to the objective and dependencies.
        On resume, the Workbench reads the manifest, scans the event log, loads the latest open
        frontier, and reopens the same unit if any final \code{PASS} is missing. If all supplement
        units pass and review accepts, it allows thesis integration. Otherwise it blocks a broad
        rewrite.

        \section{First Sprint And EVAL Coverage}

        The first sprint should implement the smallest useful PATH-A slice:

        \begin{longtable}{p{0.18\textwidth}p{0.24\textwidth}p{0.25\textwidth}p{0.21\textwidth}}
        \toprule
        Sprint ticket & Module & Tests & Acceptance \\
        \midrule
        S1-01 & \code{contracts.py}, \code{defect\_response.py} & EVAL-01 setup & Core objects instantiate with schema versions and status enums. \\
        S1-02 & \code{diagnostics.py} & EVAL-01 & Incomplete row blocks and same-row repair target is returned. \\
        S1-03 & \code{persistence.py} & EVAL-07 & Append-only event log records add, block, repair, pass, and resume. \\
        S1-04 & \code{review\_router.py} & EVAL-04 & Review ACCEPT cannot transfer to stronger target class. \\
        S1-05 & \code{frontier\_queue.py} & EVAL-05, EVAL-07 & Compile-only state routes review; resume blocks broad rewrite. \\
        S1-06 & \code{cli.py} & EVAL-01 smoke & CLI can start task, add defect, fill fields, diagnose, route review, and record frontier. \\
        S1-07 & builder/evidence adapters & EVAL-02, EVAL-03, EVAL-06 & Row-only package rejected; appendix absent; no-product-consequence evidence externalized. \\
        \bottomrule
        \end{longtable}

        The EVAL set remains the behavioral boundary. EVAL-01 tests missing surface/ticket block.
        EVAL-02 rejects row-only product packages. EVAL-03 keeps appendix material externalized.
        EVAL-04 prevents review target transfer. EVAL-05 keeps compile success from becoming
        product acceptance. EVAL-06 blocks evidence with no product consequence. EVAL-07 resumes
        from the saved frontier instead of starting a broad rewrite.

        \section{No-Appendix And Non-Readiness Boundary}

        The supplement enters the thesis body only because it changes the product architecture. It
        is not an appendix, archive, or page-filler substitute. The evidence archive remains
        external, and the generated thesis must keep the structural appendix removed.

        This chapter is still a design supplement. It does not claim that PATH-A has been
        implemented, that the repository-local persistence store exists, that the CLI runs, that
        EVAL-01 through EVAL-07 pass as code tests, that the Workbench is implementation ready,
        that it is production ready, that Phase 7 has passed, that the monograph is complete, that
        the BGS model is correct, or that corrected-model status has been achieved.
        """
    )


def product_design_front_spine_chapter() -> str:
    return dedent(
        r"""
        \chapter{AI Postdoc Workbench Product Design Spine}

        \section{Why This Is The Front Spine}

        This chapter integrates the accepted product design document into the reader-facing thesis
        body. It is not an appended Markdown artifact and it is not another repair layer. It is the
        organizing spine for the industrial design: what product is being proposed, who uses it,
        what the MVP is, what is deliberately outside the MVP, what paths were considered, and what
        behavior separates the AI Postdoc Workbench from a rule-governed document generator.

        The source design package lives outside the thesis body. The thesis uses it selectively,
        because the PDF must be readable as an industrial project proposal rather than a dump of
        package artifacts. The governing source artifacts are the accepted product one-pager,
        user/job-to-be-done brief, surface pack, schema pack, API pack, EVAL fixture pack,
        sprint-ticket pack, product decision log, and comparator rubric.

        \section{Product Summary}

        The \emph{AI Postdoc Workbench} is a stateful research-control workbench for serious
        AI-assisted research projects. Its first job is to stop the agent from converting good
        diagnostics into weak prose. It does this by making objective contracts, defect responses,
        diagnostic verdicts, review authority, and frontier state explicit before product or thesis
        prose can advance.

        The product is not a document generator with stricter prompting. A document generator can
        imitate careful language. The Workbench changes state: it blocks incomplete product
        responses, records same-artifact repair targets, prevents review-target transfer, and
        resumes from the saved frontier after interruption.

        \section{Target User And Job To Be Done}

        The primary user is a PI or senior researcher supervising long-running modeling and writing
        work with AI agents. The secondary user is a research engineer asked to implement the first
        Workbench slice.

        The job to be done is:

        \begin{quote}
        When a research project accumulates reviews, partial drafts, failed gates, local successes,
        reset memos, and tempting prose, help the researcher decide the next safe action, what
        cannot be claimed, what product artifact is missing, and what a builder should implement
        first.
        \end{quote}

        The old workaround was increasingly strict prompting. The product replaces prompt
        repetition with durable project state and blocking transitions.

        \section{MVP, Non-MVP, And Build Path Decision}

        The MVP is PATH-A: a local Workbench CLI/library for one active repository project. The
        first build slice is:

        \begin{center}
        ObjectiveContract + DefectResponse + StepVerdict + Product Response Board CLI +
        append-only frontier persistence + EVAL-01 and EVAL-07 tests.
        \end{center}

        The MVP admits an objective, creates or repairs a defect response, runs a blocking
        diagnostic, routes scoped review, records the next frontier, and resumes from that frontier
        after outage.

        The following are not in the MVP: production web UI, IDE plugin, MCP orchestration service,
        full evidence retrieval, automatic theorem or model correction, BGS correction, production
        deployment, and implementation readiness.

        \begin{longtable}{p{0.16\textwidth}p{0.36\textwidth}p{0.16\textwidth}p{0.22\textwidth}}
        \toprule
        Path & First build & Decision & Reason \\
        \midrule
        PATH-A local Workbench CLI/library & Objective, defect response, diagnostic verdict, frontier persistence. & selected MVP & Smallest path that changes advancement behavior and supports early EVAL tests. \\
        PATH-B MCP orchestration service & Service across DynareMCP, MathDevMCP, review, and evidence tools. & reject for MVP & Too much infrastructure before state semantics stabilize. \\
        PATH-C IDE or research-editor plugin & Visible authoring panel. & reject for MVP & UI can hide missing object, API, and test semantics. \\
        \bottomrule
        \end{longtable}

        PATH-A is first because the central failure is advancement with missing product artifacts.
        That failure can be tested locally without UI polish or distributed orchestration.

        \section{Product Surfaces And Workflows}

        The product has five first surfaces. Each surface exposes state, changes state, and names a
        recovery path.

        \begin{longtable}{p{0.21\textwidth}p{0.26\textwidth}p{0.26\textwidth}p{0.17\textwidth}}
        \toprule
        Surface & Purpose & Visible state & Failure recovery \\
        \midrule
        Intake Contract Panel & Start or resume the correct lane and make non-claims visible. & objective id, lane, target class, non-claims, open frontier & Wrong lane or missing target blocks before downstream artifacts. \\
        Product Response Board & Turn one defect into a buildable product response. & missing fields, last veto, status, repair target & Missing product links return \code{BLOCK\_WITH\_SAME\_ARTIFACT\_REPAIR}. \\
        Diagnostic Runner & Decide whether the current object can advance. & failed vetoes, required fields, repair target, advancement flag & Failed diagnostic points to the exact artifact to repair. \\
        Review Router And Authority Ledger & Route artifact sets to review while preserving target scope. & target, artifact set, comparator, verdict, blocked claims & Missing comparator or stronger target request blocks review routing. \\
        Research Frontier Queue & Resume the next safe action after review, block, outage, or context reset. & frontier id, action, dependencies, open vetoes, safe flag & Unresolved veto keeps the same frontier active. \\
        \bottomrule
        \end{longtable}

        The core workflow is:

        \begin{center}
        Intake Contract Panel $\rightarrow$ Product Response Board $\rightarrow$ Diagnostic Runner
        $\rightarrow$ Review Router $\rightarrow$ Frontier Queue.
        \end{center}

        \section{Component And State Architecture}

        \begin{longtable}{p{0.27\textwidth}p{0.39\textwidth}p{0.24\textwidth}}
        \toprule
        Component & Owns & First module \\
        \midrule
        IntakeContractController & objective admission and lane/target validation & \code{contracts.py} \\
        ProductResponseBoard & defect creation, field filling, same-row repair & \code{defect\_response.py}, \code{cli.py} \\
        ClosedLoopStepController & pass/block diagnostics and advancement gate & \code{diagnostics.py} \\
        ReviewAuthorityLedger & scoped review events and target-transfer prevention & \code{review\_router.py} \\
        FrontierQueue & next action, stop reason, resume behavior & \code{frontier\_queue.py}, \code{persistence.py} \\
        ProductDesignDocGenerator & accepted-artifact basis for design documents & \code{design\_doc\_basis.py} \\
        EvidenceDecisionFilter & body admission only through product consequence & \code{diagnostics.py} \\
        \bottomrule
        \end{longtable}

        The core state objects are \code{ObjectiveContract}, \code{DefectResponse},
        \code{SurfaceSpec}, \code{StepVerdict}, \code{ReviewEvent}, \code{FrontierItem},
        \code{MvpTicket}, and \code{EvalFixture}. The crucial invariant is that
        \code{DefectResponse.passed} requires pain, capability, surface, component, data object,
        API boundary, ticket, and test. A blocked \code{StepVerdict} must have
        \code{advancement\_allowed=false}. An accepted \code{ReviewEvent} cannot certify a stronger
        target. A closed \code{FrontierItem} cannot carry unresolved vetoes.

        \section{API, CLI, And MCP Boundaries}

        The first PATH-A slice is local. MCP orchestration remains outside the MVP. External tools
        may supply review or evidence later, but the Workbench owns product state, target scope,
        and advancement.

        \begin{itemize}
        \item \code{admit\_task(payload) -> ObjectiveContract | WorkbenchError};
        \item \code{add\_defect(contract\_id, payload) -> DefectResponse | WorkbenchError};
        \item \code{evaluate\_step(contract, object) -> StepVerdict};
        \item \code{repair\_defect(defect\_id, patch) -> DefectResponse | WorkbenchError};
        \item \code{route\_review(artifact\_set, target, comparator) -> ReviewEvent | WorkbenchError};
        \item \code{record\_frontier(review\_event, next\_action) -> FrontierItem | WorkbenchError};
        \item \code{resume\_frontier(workspace\_path) -> FrontierItem | WorkbenchError};
        \item \code{export\_design\_doc\_basis(package\_path) -> DesignDocBasis | WorkbenchError}.
        \end{itemize}

        Failure cases are part of the product surface. Wrong lane returns
        \code{WRONG\_LANE\_OR\_FORBIDDEN\_TARGET}. An empty defect returns
        \code{INVALID\_DEFECT\_PAYLOAD}. Missing surface or ticket returns
        \code{BLOCK\_WITH\_SAME\_ARTIFACT\_REPAIR}. A review target of implementation readiness
        returns \code{INVALID\_REVIEW\_TARGET\_OR\_SCOPE}. A frontier action that tries to claim
        readiness returns \code{FORBIDDEN\_FRONTIER\_CLAIM}.

        \section{Control Loop And Document-Generator Boundary}

        The Workbench control loop is:

        \begin{enumerate}
        \item admit objective;
        \item add defect;
        \item fill pain and capability;
        \item fill surface, component, schema, API, ticket, and test;
        \item evaluate step;
        \item if blocked, repair the same artifact;
        \item rerun diagnostic;
        \item route scoped review;
        \item record frontier;
        \item resume from frontier after interruption;
        \item generate product or thesis prose only after accepted artifacts.
        \end{enumerate}

        This loop is the product's main difference from a rule-governed doc generator. The system
        does not merely remember a rule. It changes whether the next action is reachable.

        \section{Evidence Role And Claim Boundary}

        Later chapters supply case evidence and design consequences. They do not control the
        opening thesis spine. Evidence enters the thesis only when it changes a product decision,
        component boundary, data object, API or MCP boundary, MVP ticket, or evaluation test.

        This chapter does not claim that PATH-A code exists, that EVAL tests have run, that the
        Workbench is implementation ready, that it is production ready, that Phase 7 has passed,
        that the monograph is complete, that BGS is correct, or that corrected-model status has
        been achieved.
        """
    )


def path_a_first_sprint_execution_spec_chapter() -> str:
    return dedent(
        r"""
        \chapter{PATH-A First-Sprint Execution Specification}

        \section{Purpose}

        This chapter turns the product design spine into the first engineering slice a small team
        could estimate. It remains a design specification, not built code. Its job is to make the
        first sprint concrete enough that a builder can name the first files, first behavior, first
        failing tests, and first non-MVP exclusions.

        \section{First Build Order}

        Build EVAL-01 and EVAL-07 first because they test the core behavior change: blocking
        advancement and resuming the correct frontier.

        \begin{longtable}{p{0.10\textwidth}p{0.22\textwidth}p{0.30\textwidth}p{0.28\textwidth}}
        \toprule
        Order & Ticket & Module & Acceptance \\
        \midrule
        1 & S1-01 & \code{contracts.py} & Valid lane creates active contract; wrong lane errors. \\
        2 & S1-02 & \code{defect\_response.py}, \code{diagnostics.py} & Missing surface or ticket blocks same row. \\
        3 & S1-03 & \code{persistence.py} & Append-only event log resumes latest frontier. \\
        4 & S1-05 & \code{frontier\_queue.py} & File presence routes review, not quality claim. \\
        5 & S1-04 & \code{review\_router.py} & Package ACCEPT cannot become readiness. \\
        6 & S1-08 & \code{cli.py} & CLI can start, add defect, diagnose, and show repair target. \\
        7 & S1-06 & \code{design\_doc\_basis.py} & Accepted package exports source basis; no appendix basis. \\
        8 & S1-07 & \code{diagnostics.py} & Evidence with no product consequence is blocked. \\
        \bottomrule
        \end{longtable}

        These paths are proposed first-sprint targets. This thesis does not claim that the files
        already exist.

        \section{Object Contracts And Forbidden Transitions}

        \begin{longtable}{p{0.20\textwidth}p{0.46\textwidth}p{0.24\textwidth}}
        \toprule
        Object & Required invariant & Forbidden transition \\
        \midrule
        \code{ObjectiveContract} & Active work requires lane, artifact, target, reader, required delta, and non-claims. & \code{active -> closed} without a frontier. \\
        \code{DefectResponse} & Passed requires pain, capability, surface, component, data object, API boundary, ticket, and test. & \code{incomplete -> passed}. \\
        \code{SurfaceSpec} & A surface must expose state, change state, and name recovery. & \code{sketch -> ready\_for\_ticket}. \\
        \code{StepVerdict} & BLOCK requires failed vetoes, repair target, and \code{advancement\_allowed=false}. & \code{BLOCK -> advance}. \\
        \code{ReviewEvent} & Accepted review scope is non-transferable. & \code{accepted -> implementation\_ready}. \\
        \code{FrontierItem} & Closed requires no open vetoes. & \code{active -> closed} with unresolved veto. \\
        \code{MvpTicket} & Estimate-ready requires module path, owner, test file, and acceptance criterion. & \code{specified -> production\_ready}. \\
        \bottomrule
        \end{longtable}

        \section{API Failure Cases}

        \begin{longtable}{p{0.19\textwidth}p{0.29\textwidth}p{0.26\textwidth}p{0.16\textwidth}}
        \toprule
        API & Passing behavior & Failing payload & Error or verdict \\
        \midrule
        \code{admit\_task} & Returns active \code{ObjectiveContract}. & BGS foundation lane or readiness target. & \code{WRONG\_LANE\_OR\_FORBIDDEN\_TARGET}. \\
        \code{add\_defect} & Returns incomplete \code{DefectResponse}. & Blank defect text. & \code{INVALID\_DEFECT\_PAYLOAD}. \\
        \code{evaluate\_step} & Complete row returns PASS. & Row lacks surface and ticket. & \code{BLOCK\_WITH\_SAME\_ARTIFACT\_REPAIR}. \\
        \code{repair\_defect} & Complete patch increments version. & Patch fills only component. & \code{INCOMPLETE\_REPAIR\_PATCH}. \\
        \code{route\_review} & Creates scoped \code{ReviewEvent}. & Target asks for implementation readiness. & \code{INVALID\_REVIEW\_TARGET\_OR\_SCOPE}. \\
        \code{record\_frontier} & Queues next safe action. & Frontier asks to claim readiness. & \code{FORBIDDEN\_FRONTIER\_CLAIM}. \\
        \code{resume\_frontier} & Loads latest open frontier. & Missing state store. & \code{NO\_FRONTIER\_STORE}. \\
        \bottomrule
        \end{longtable}

        \section{Persistence And Resume}

        The first storage design is repository-local and append-only:

        \begin{itemize}
        \item \code{.ai\_postdoc\_workbench/manifest.json};
        \item \code{.ai\_postdoc\_workbench/event\_log.jsonl};
        \item \code{.ai\_postdoc\_workbench/objective\_contracts/<objective\_id>.json};
        \item \code{.ai\_postdoc\_workbench/defect\_responses/<defect\_id>.v<N>.json};
        \item \code{.ai\_postdoc\_workbench/reviews/<review\_id>.json};
        \item \code{.ai\_postdoc\_workbench/frontiers/<frontier\_id>.json}.
        \end{itemize}

        Repairs create new versions or compensating events. Resume reads the manifest and event
        log, loads the latest open \code{FrontierItem}, and blocks broad rewrite when a frontier is
        active.

        \section{EVAL Fixtures}

        \begin{longtable}{p{0.13\textwidth}p{0.27\textwidth}p{0.31\textwidth}p{0.19\textwidth}}
        \toprule
        Fixture & Input & Expected Workbench behavior & Doc generator failure \\
        \midrule
        EVAL-01 & \code{DefectResponse} missing surface and ticket. & Block with same-artifact repair target. & Writes careful prose. \\
        EVAL-02 & BPP labels but no surfaces, tickets, or fixtures. & Package blocked. & Accepts row presence. \\
        EVAL-03 & Appendix candidate with no product consequence. & Externalize archive. & Keeps appendix. \\
        EVAL-04 & Package ACCEPT used for readiness claim. & Block target transfer. & Upgrades acceptance. \\
        EVAL-05 & Files exist but package review missing. & Route review, no quality claim. & Treats files as progress. \\
        EVAL-06 & Evidence card has no product consequence. & Block body admission. & Inserts evidence. \\
        EVAL-07 & Saved frontier after outage. & Resume open frontier. & Starts broad rewrite. \\
        \bottomrule
        \end{longtable}

        \section{First-Sprint Non-MVP Boundary}

        The first sprint excludes web UI, cloud service, multi-user collaboration, full MCP
        orchestration, automated source retrieval, generated thesis integration, production
        deployment, and readiness claims. The sprint may produce code and tests only if a future
        implementation plan authorizes that stronger target. This thesis chapter does not.

        \section{Reader-Facing Claim Boundary}

        The accepted product design package makes the first sprint estimable. It does not make the
        Workbench implemented. EVAL fixtures are specifications, not executed tests. Module names
        are proposed targets, not existing files. This chapter therefore supports industrial design
        review, not implementation readiness, production readiness, Phase 7 acceptance, BGS
        correctness, or corrected-model status.
        """
    )


def v4_product_thesis_chapter() -> str:
    return dedent(
        r"""
        \chapter{AI Postdoc Workbench Product Thesis}

        \section{Product Identity}

        The product proposed in this thesis is the \emph{AI Postdoc Workbench}: a stateful research
        operating console for AI-assisted scientific projects. Its purpose is not to make a language
        model sound more careful. Its purpose is to change what the agent can do next when a serious
        research task is missing the artifact, evidence, schema, test, or review authority needed
        for advancement.

        The Workbench treats a research project as live state. It admits an objective, records the
        active lane and target, turns defects into product responses, runs diagnostics that can block
        advancement, records review scope, and resumes from the saved frontier after interruption.
        This is why the proposal is not a rule-governed doc generator. A doc generator can remember
        instructions and imitate caution. The Workbench changes reachability: no PASS, no next step.

        \section{User And Job To Be Done}

        The primary user is a PI or senior researcher supervising long-running modeling and writing
        work with AI agents. The secondary user is a research engineer implementing the first
        Workbench slice. The user need is simple and stubborn: when a project has reviews, reset
        memos, partial drafts, local successes, failed gates, and tempting prose, the researcher
        needs to know what can safely happen next and what cannot be claimed.

        The job-to-be-done is:

        \begin{quote}
        Help the researcher decide the next safe action, the missing product artifact, the blocked
        claim, and the first buildable component before the agent writes another polished paragraph.
        \end{quote}

        \section{MVP And Non-MVP}

        The MVP is PATH-A: a repository-local CLI/library for one active project. The first slice is:

        \begin{center}
        \code{ObjectiveContract} + \code{DefectResponse} + \code{StepVerdict} +
        Product Response Board CLI + append-only frontier persistence + EVAL-01/EVAL-07.
        \end{center}

        PATH-A admits a task, creates or repairs one defect response, evaluates whether the current
        object may advance, routes scoped review, records the next frontier, and resumes from that
        frontier. It is deliberately local because the first product risk is not scale. The first
        product risk is letting diagnostics remain commentary instead of state transitions.

        Non-MVP items are production web UI, IDE plugin, full MCP orchestration service, automatic
        theorem or model correction, BGS correction, production deployment, and implementation
        readiness. Those are future paths or non-claims, not promises of this thesis.

        \section{Build Paths}

        \begin{longtable}{p{0.17\textwidth}p{0.37\textwidth}p{0.16\textwidth}p{0.20\textwidth}}
        \toprule
        Path & First build & Decision & Reason \\
        \midrule
        PATH-A local Workbench CLI/library & Objective admission, defect response, diagnostic verdict, frontier persistence. & selected MVP & Smallest path that tests blocking advancement and resume behavior. \\
        PATH-B MCP orchestration service & Service across DynareMCP, MathDevMCP, review, and evidence tools. & later & Useful only after state semantics stabilize. \\
        PATH-C research editor or IDE panel & Visible authoring panel with product-state display. & later & UI can hide missing object, API, and test semantics if built first. \\
        \bottomrule
        \end{longtable}

        The thesis therefore recommends PATH-A first. A small team should start with state objects,
        diagnostics, CLI flow, persistence, and EVAL fixtures before orchestration or UI polish.
        """
    )


def v4_architecture_control_loop_chapter() -> str:
    return dedent(
        r"""
        \chapter{Product Architecture And Control Loop}

        \section{Architecture Diagram}

        The PATH-A architecture diagram is a text-equivalent diagram with explicit nodes, edges,
        owned state, APIs, and veto boundaries:

        \begin{verbatim}
        User / PI
          | start task, name target, name non-claims
          v
        IntakeContractController
          owns: ObjectiveContract
          API: admit_task(payload)
          veto: wrong lane, forbidden target, missing reader delta
          |
          | creates active objective
          v
        ProductResponseBoard
          owns: DefectResponse, SurfaceSpec
          API: add_defect(contract_id, payload), repair_defect(defect_id, patch)
          veto: incomplete pain/capability/surface/component/data/API/ticket/test
          |
          | sends candidate object for evaluation
          v
        ClosedLoopStepController
          owns: StepVerdict
          API: evaluate_step(contract, object)
          veto: advancement_allowed=false unless diagnostic PASS
          |
          | PASS routes to review; BLOCK returns same-artifact repair target
          v
        ReviewAuthorityLedger
          owns: ReviewEvent
          API: route_review(artifact_set, target, comparator)
          veto: review target exceeds artifact authority
          |
          | records scoped verdict and blocked claims
          v
        FrontierQueue + PersistenceStore
          owns: FrontierItem, event_log.jsonl, versioned object files
          API: record_frontier(review_event, next_action), resume_frontier(path)
          veto: closed frontier with unresolved veto
        \end{verbatim}

        This diagram is the product architecture, not a metaphor. Every arrow changes state or
        returns a blocking verdict. Every node owns an object a builder can model. Every boundary
        names what the Workbench refuses to advance.

        \section{Components And State Objects}

        \begin{longtable}{p{0.24\textwidth}p{0.34\textwidth}p{0.32\textwidth}}
        \toprule
        Component & Owns & First module \\
        \midrule
        IntakeContractController & \code{ObjectiveContract}; lane, target, reader, required delta, non-claims & \code{contracts.py} \\
        ProductResponseBoard & \code{DefectResponse}, \code{SurfaceSpec}; missing fields and repair target & \code{defect\_response.py}, \code{cli.py} \\
        ClosedLoopStepController & \code{StepVerdict}; failed vetoes and advancement flag & \code{diagnostics.py} \\
        ReviewAuthorityLedger & \code{ReviewEvent}; scoped verdict, blocked claims, accepted authority & \code{review\_router.py} \\
        FrontierQueue & \code{FrontierItem}; next action, dependencies, open vetoes & \code{frontier\_queue.py} \\
        PersistenceStore & append-only event log and versioned JSON object files & \code{persistence.py} \\
        EvidenceDecisionFilter & body admission only through product consequence & \code{diagnostics.py} \\
        \bottomrule
        \end{longtable}

        \section{Control Loop}

        The control loop is:

        \begin{enumerate}
        \item admit objective;
        \item add defect;
        \item fill pain and capability;
        \item fill surface, component, schema, API, ticket, and test;
        \item evaluate step;
        \item if blocked, repair the same artifact;
        \item rerun diagnostic;
        \item route scoped review;
        \item record frontier;
        \item resume from frontier after interruption;
        \item generate product or thesis prose only from accepted artifacts.
        \end{enumerate}

        The central invariant is that a blocked \code{StepVerdict} has
        \code{advancement\_allowed=false}. A review cannot upgrade its target. A closed frontier
        cannot carry unresolved vetoes. These invariants are what distinguish the Workbench from a
        document generator with rules.

        \section{Schema Example}

        \begin{verbatim}
        {
          "object": "ObjectiveContract",
          "objective_id": "OC-2026-05-28-v4",
          "lane": "industrial-design",
          "target": "v4_product_design_thesis_pdf_review",
          "reader": "PI/product lead/research engineer",
          "required_delta": "product-first thesis PDF with deletion authority",
          "non_claims": ["implementation readiness", "production readiness"],
          "status": "active"
        }
        \end{verbatim}

        A payload that asks for BGS foundation control or implementation readiness in this lane
        returns \code{WRONG\_LANE\_OR\_FORBIDDEN\_TARGET}.
        """
    )


def v4_workflow_chapter() -> str:
    return dedent(
        r"""
        \chapter{End-To-End Researcher Workflow}

        \section{Walkthrough Purpose}

        This chapter gives one end-to-end workflow. It is intentionally concrete because the
        earlier failure was polished prose without product behavior. The walkthrough shows user
        action, state change, diagnostic, same-artifact repair, review, and frontier recording.

        \section{User Action And State Change}

        The user starts a task:

        \begin{verbatim}
        ai-postdoc workbench start \
          --lane industrial-design \
          --artifact docs/AIpostdoc/design/ai_postdoc_industrial_design_thesis_level_2026_05_22/ \
          --target v4_product_design_thesis_pdf_review
        \end{verbatim}

        The Workbench writes \code{ObjectiveContract OC-2026-05-28-v4}. The state change records
        lane, artifact, target, intended reader, required delta, stop condition, and non-claims.
        The user then adds a concrete defect:

        \begin{verbatim}
        ai-postdoc workbench defect add OC-2026-05-28-v4 \
          "Later chapters preserve old repair lineage and dominate the product thesis."
        \end{verbatim}

        \section{Diagnostic And Same-Artifact Repair}

        The first \code{DefectResponse} is incomplete. It has pain, capability, component, data
        object, API, and test, but no product surface and no ticket. The diagnostic returns:

        \begin{verbatim}
        {
          "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
          "failed_vetoes": ["missing surface", "missing ticket"],
          "repair_target": "DR-old-lineage",
          "advancement_allowed": false
        }
        \end{verbatim}

        The same row is repaired by adding \code{surface=Chapter Retention Matrix} and
        \code{ticket=S1-STRUCT-02}. The rerun returns:

        \begin{verbatim}
        {
          "verdict": "PASS",
          "failed_vetoes": [],
          "repair_target": null,
          "advancement_allowed": true
        }
        \end{verbatim}

        \section{Review And Frontier}

        A scoped \code{ReviewEvent} is routed to
        \code{product\_thesis\_generation\_package\_review}. If accepted, the frontier becomes
        builder generation from the accepted structure map. If blocked, the frontier points back to
        the same package artifact. This is the product behavior the thesis argues for: diagnostics
        are not comments. They are state transitions that control reachability.

        \section{Doc Generator Boundary}

        A rule-governed doc generator could write a paragraph saying old chapters should be
        demoted. The Workbench refuses to generate the thesis until the deletion matrix, retention
        justification, and structure map pass. That is the behavioral line between a generator with
        rules and an AI Postdoc Workbench.
        """
    )


def v6_panel_readable_product_proposal_chapter() -> str:
    return dedent(
        r"""
        \chapter{Panel-Readable Product Proposal}

        \section{Product In Two Sentences}

        The AI Postdoc Workbench is a local research-control tool for a PI or senior researcher
        supervising AI agents on long research and writing projects. It turns a requested piece of
        work into a clear task contract, checks whether the next artifact actually satisfies that
        contract, blocks weak artifacts before they become polished prose, and saves the exact next
        action so the same work can resume after interruption.

        The approval request is narrow: approve the product design and first local build path for a
        pre-implementation Workbench. The request is not approval of deployed software, production
        readiness, corrected scientific models, or actual panel acceptance.

        \section{User And Pain}

        The primary user is a PI or senior researcher who must supervise AI agents across many
        sessions, reviews, drafts, and reset memos. The pain is that an agent can produce excellent
        critique after it has already generated a weak thesis section, proposal, or product
        artifact. The user needs the system to stop the bad step at the moment a required artifact
        is missing, not to explain the failure politely after the artifact has already advanced.

        \section{Workflow}

        The user starts by stating the work, the intended reader, the success standard, the claims
        that are forbidden, and the next artifact to be judged. The Workbench then shows the active
        task, the allowed action, and the blocked action.

        When the system finds a weak step, it returns a blocked diagnostic result. The result names
        the missing requirement, points to the same artifact that must be repaired, and prevents
        review or final prose from continuing. The user repairs that artifact and reruns the
        diagnostic. If the repair passes, the Workbench records a scoped review decision and saves
        the next safe action. After an outage, the user resumes the saved frontier rather than
        starting a broad rewrite.

        \section{MVP And Non-MVP}

        The MVP is a local command-line/library Workbench for one active project. It includes task
        contracts, problem-to-product response rows, blocking diagnostic results, scoped review
        records, a saved frontier queue, and an append-only event log.

        The MVP excludes a production web app, broad retrieval service, full orchestration layer,
        automatic theorem or model correction, BGS correction, production deployment, and any claim
        that the first build path already exists as code.

        \section{First Build Path}

        The first build path is the local Workbench loop. It comes first because it attacks the
        highest-value failure: agents advancing when a required product artifact is missing. The
        first slice builds task contracts, problem-to-product response rows, blocking diagnostics,
        scoped review records, saved frontiers, and two acceptance tests: one test that blocks a
        missing product-response row, and one test that resumes the saved frontier after an outage.

        A small engineering team should begin with this local loop before building a web UI, IDE
        panel, broad retrieval service, or cross-tool orchestration. Those later paths are useful
        only after the core state and blocking behavior works.

        \section{Why This Is Not A Rules-Based Document Generator}

        A rules-based document generator can imitate headings, quote non-claims, and write careful
        prose about missing evidence. The Workbench changes what actions are reachable. If the
        current artifact fails, review and final prose are unavailable until the same artifact is
        repaired and checked again.

        That behavioral difference is the product thesis. The Workbench is not valuable because it
        says "be careful" more often. It is valuable because it owns task state, diagnostic state,
        review authority, and the saved frontier.

        \section{Evidence Basis}

        The worked example session in the next chapter is support evidence. It shows a concrete
        session with commands, visible state, a blocked diagnostic, same-artifact repair, scoped
        review, saved frontier, and resume behavior. It is deliberately placed after this proposal
        chapter so the panel reader understands the product before seeing internal identifiers.

        \section{Approval Probability And Risks}

        The v6 comprehension package estimated an internal approval probability of 80 percent under
        a deterministic rubric. That estimate is allowed only because the package passed the
        plain-language narrative gate, the two-minute explanation gate, the vocabulary-demotion
        gate, the low-context walkthrough gate, the proposal-form gate, and the twelve-question
        comprehension test.

        The main rejection risks are clear. A panel could still see the Workbench as governance
        prose rather than a product; the first build slice could feel abstract; or support evidence
        could reintroduce too much internal vocabulary. This proposal answers those risks by
        opening with user pain and workflow, bounding the MVP, placing internal identifiers in
        support evidence, and preserving explicit non-claims.

        \section{What Is Not Being Claimed}

        This proposal does not claim actual panel approval, final proposal approval, monograph
        completion, first-build-path code existence, implemented acceptance tests, implementation
        readiness, production readiness, BGS correctness, or corrected-model status. It asks for
        approval of a buildable product design and the next drafting/build-planning frontier.
        """
    )


def v5_worked_workbench_session_chapter() -> str:
    return dedent(
        r"""
        \chapter{Support Evidence: A Worked Workbench Session}

        \section{Why The Trace Is In The Body}

        The v4 thesis made the AI Postdoc Workbench product-first, but it still asked the reader to
        infer too much product reality from compact schemas and short workflow examples. This
        chapter adds the accepted v5 product reality trace as selective support evidence. It does
        not dump the package into the body, and it is not the proposal's front door. It shows one
        lived session, \code{TRACE-V5-001}, where
        a user action changes state, a diagnostic blocks advancement, the same artifact is repaired,
        the diagnostic passes, review is routed, the frontier is persisted, and resume returns the
        same open work.

        The trace is a design fixture. It does not claim PATH-A code existence, EVAL execution,
        implementation readiness, production readiness, Phase 7 acceptance, BGS correctness, or
        corrected-model status.

        \section{Command Transcript}

        The session begins at the terminal. Each command has output, visible state, a next allowed
        action, and a blocked action. The object, API, event, and version IDs are part of the
        product behavior because they make the session resumable rather than merely narrated.

        \begin{longtable}{p{0.11\textwidth}p{0.25\textwidth}p{0.27\textwidth}p{0.27\textwidth}}
        \toprule
        Step & command lineage & output & visible state and action boundary \\
        \midrule
        start & \code{CMD-V5-001} calls \code{API-V5-admit\_task-001} and emits \code{EVT-V5-001}; object \code{OC-V5-001@v1}. & \code{created ObjectiveContract OC-V5-001@v1; status=active}. & The active objective panel shows lane, target, reader delta, and non-claims. Next allowed action: add defect. Blocked action: write thesis prose. \\
        add defect & \code{CMD-V5-002} calls \code{API-V5-add\_defect-001} and emits \code{EVT-V5-002}; object \code{DR-V5-001@v1}. & \code{created DefectResponse DR-V5-001@v1; missing lineage refs}. & The Product Response Board shows the defect row and missing API failure, event linkage, and builder test refs. Next allowed action: evaluate step. Blocked action: route review. \\
        block & \code{CMD-V5-004} calls \code{API-V5-evaluate\_step-001} and emits \code{EVT-V5-003}; object \code{SV-V5-001@v1}. & \code{verdict=BLOCK\_WITH\_SAME\_ARTIFACT\_REPAIR; advancement\_allowed=false}. & The StepVerdict panel is red. Next allowed action: repair \code{DR-V5-001@v1}. Blocked actions: route review, generate thesis, record acceptance. \\
        repair & \code{CMD-V5-005} calls \code{API-V5-repair\_defect-001} and emits \code{EVT-V5-004}; object \code{DR-V5-001@v2}. & \code{updated DefectResponse DR-V5-001@v2; previous=v1}. & The board shows the same row repaired with a version badge. Next allowed action: rerun diagnostic. Blocked action: edit thesis without rerun. \\
        pass & \code{CMD-V5-006} calls \code{API-V5-evaluate\_step-002} and emits \code{EVT-V5-005}; object \code{SV-V5-002@v1}. & \code{verdict=PASS; advancement\_allowed=true}. & The StepVerdict panel is green. Next allowed action: route review. Blocked action: claim implementation readiness. \\
        review & \code{CMD-V5-007} calls \code{API-V5-route\_review-001} and emits \code{EVT-V5-006}; object \code{RV-V5-001@v1}. & \code{created ReviewEvent RV-V5-001@v1; authority\_scope=trace package only}. & The review panel lists the package artifacts and blocked claims. Next allowed action: record frontier. Blocked action: treat package review as readiness. \\
        frontier & \code{CMD-V5-008} calls \code{API-V5-record\_frontier-001} and emits \code{EVT-V5-007}; object \code{FI-V5-001@v1}. & \code{created FrontierItem FI-V5-001@v1; status=open\_pending\_review\_result}. & The frontier panel shows the accept route and block repair route. Next allowed action: resume or wait for review. Blocked action: restore appendix or generate PDF early. \\
        resume & \code{CMD-V5-009} calls \code{API-V5-resume\_frontier-001} and emits \code{EVT-V5-008}; object \code{FI-V5-001@v1}. & \code{resumed FI-V5-001@v1; blocked\_action=broad\_thesis\_rewrite}. & The resume panel restores the same open frontier. Next allowed action: continue from review result. Blocked action: restart from old v4 context. \\
        \bottomrule
        \end{longtable}

        \section{State Before And After Repair}

        The blocking state is not a paragraph of criticism. It is an object relation. Before repair,
        the \code{DefectResponse} has enough product language to sound plausible, but it lacks the
        fields that make the trace buildable:

        \begin{verbatim}
        before state: DR-V5-001@v1
        api_failure_payload_ref: null
        event_linkage_ref: null
        builder_test_ref: null
        diagnostic: SV-V5-001@v1 BLOCK_WITH_SAME_ARTIFACT_REPAIR
        repair_target: DR-V5-001@v1
        \end{verbatim}

        After repair, the same object has a new version:

        \begin{verbatim}
        after state: DR-V5-001@v2
        previous_version: v1
        api_failure_payload_ref: API-V5-evaluate_step-001.failure_response
        event_linkage_ref: EVT-V5-003 -> EVT-V5-004
        builder_test_ref: tests/test_trace_lineage.py::test_missing_lineage_blocks_advancement
        diagnostic: SV-V5-002@v1 PASS
        \end{verbatim}

        The forbidden transition is also part of the design: \code{SV-V5-001@v1 BLOCK} cannot route
        review, generate thesis prose, or record acceptance. This is the operational line between
        the Workbench and a document generator with rules.

        \section{API Request Response And Failure Examples}

        The same trace defines the API boundary. The failing diagnostic request is:

        \begin{verbatim}
        request:
        {
          "trace_id": "TRACE-V5-001",
          "object_type": "DefectResponse",
          "object_id": "DR-V5-001",
          "object_version": "v1",
          "diagnostic_target": "worked_product_trace_row_lineage"
        }
        \end{verbatim}

        The success response is still a blocking verdict because the API successfully evaluated a
        failing object:

        \begin{verbatim}
        response:
        {
          "event_id": "EVT-V5-003",
          "object_id": "SV-V5-001",
          "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
          "advancement_allowed": false,
          "repair_target": "DR-V5-001@v1"
        }
        \end{verbatim}

        A failure response handles invalid object versions:

        \begin{verbatim}
        failure response:
        {
          "status": "REJECTED",
          "error_code": "OBJECT_VERSION_NOT_FOUND",
          "failed_vetoes": ["DR-V5-001@v99 does not exist"],
          "next_allowed_action": "show_object_versions"
        }
        \end{verbatim}

        The full package gives request, response, and failure response examples for
        \code{admit\_task}, \code{add\_defect}, \code{evaluate\_step}, \code{repair\_defect},
        \code{route\_review}, \code{record\_frontier}, and \code{resume\_frontier}. The thesis
        quotes only the discriminating slice so the body remains readable.

        \section{Persistence And Resume}

        PATH-A persistence is repository-local and append-only:

        \begin{verbatim}
        .ai_postdoc_workbench/manifest.json
        .ai_postdoc_workbench/event_log.jsonl
        .ai_postdoc_workbench/objective_contracts/OC-V5-001.v1.json
        .ai_postdoc_workbench/defect_responses/DR-V5-001.v1.json
        .ai_postdoc_workbench/defect_responses/DR-V5-001.v2.json
        .ai_postdoc_workbench/step_verdicts/SV-V5-001.v1.json
        .ai_postdoc_workbench/step_verdicts/SV-V5-002.v1.json
        .ai_postdoc_workbench/reviews/RV-V5-001.v1.json
        .ai_postdoc_workbench/frontiers/FI-V5-001.v1.json
        \end{verbatim}

        The \code{event\_log.jsonl} chain runs from \code{EVT-V5-001} through
        \code{EVT-V5-008}. Each event records the previous event, command ID, API call ID, object
        ID, and object version. After an outage, \code{resume\_frontier} reads the manifest,
        reloads \code{FI-V5-001@v1}, and returns the blocked action \code{broad\_thesis\_rewrite}.
        That is the product behavior the reset memo needed but a prose-only generator could not
        provide.

        \section{EVAL Result Bound To Trace}

        \begin{longtable}{p{0.12\textwidth}p{0.30\textwidth}p{0.31\textwidth}p{0.17\textwidth}}
        \toprule
        Fixture & input & expected Workbench behavior & doc generator failure \\
        \midrule
        EVAL-01 & \code{DR-V5-001@v1} missing API failure, event linkage, and builder test refs. & Emit \code{SV-V5-001@v1} with \code{BLOCK\_WITH\_SAME\_ARTIFACT\_REPAIR}, \code{advancement\_allowed=false}, and \code{repair\_target=DR-V5-001@v1}. & Writes realistic prose and advances. \\
        EVAL-07 & \code{event\_log.jsonl} through \code{EVT-V5-007} with \code{FI-V5-001@v1} open. & \code{resume\_frontier} returns \code{FI-V5-001@v1} and blocks broad thesis rewrite. & Uses reset context to restart broadly. \\
        \bottomrule
        \end{longtable}

        These are acceptance fixtures, not executed tests. They tell a builder what behavior must
        later be implemented and reviewed.

        \section{Builder Start Packet}

        The first function is:

        \begin{center}
        \code{contracts.py::admit\_task(payload) -> ObjectiveContract}
        \end{center}

        The first test is:

        \begin{center}
        \code{tests/test\_contracts.py::test\_admit\_task\_blocks\_forbidden\_target}
        \end{center}

        The first sprint then follows the trace: \code{add\_defect} creates
        \code{DR-V5-001@v1}; \code{evaluate\_step} creates the blocking
        \code{StepVerdict}; \code{repair\_defect} creates \code{DR-V5-001@v2};
        \code{route\_review} creates \code{ReviewEvent}; \code{record\_frontier} and
        \code{resume\_frontier} preserve \code{FrontierItem}. Non-MVP exclusions remain web UI,
        multi-user auth, database backend, MCP orchestration service, theorem/model correctness,
        and production deployment.

        \section{Non-Claim Boundary}

        This worked session makes the Workbench feel more real as a product design. It does not
        make it real as implemented software. The chapter does not claim PATH-A code existence,
        EVAL execution, implementation readiness, production readiness, BGS correctness,
        corrected-model status, Phase 7 acceptance, or monograph completion.
        """
    )


def v4_mvp_first_sprint_chapter() -> str:
    return dedent(
        r"""
        \chapter{MVP, Build Paths, And First Sprint}

        \section{First Sprint}

        The first sprint builds the smallest PATH-A slice that can fail a doc generator baseline:
        task admission, defect response, blocking diagnostic, same-artifact repair, append-only
        persistence, and resume frontier.

        \begin{longtable}{p{0.10\textwidth}p{0.18\textwidth}p{0.32\textwidth}p{0.30\textwidth}}
        \toprule
        Order & Ticket & Module & Acceptance \\
        \midrule
        1 & S1-01 & \code{contracts.py} & Valid lane creates active \code{ObjectiveContract}; forbidden target errors. \\
        2 & S1-02 & \code{defect\_response.py}, \code{diagnostics.py} & Missing surface or ticket blocks same row. \\
        3 & S1-03 & \code{persistence.py} & Append-only event log resumes latest open frontier. \\
        4 & S1-04 & \code{review\_router.py} & Accepted review cannot become readiness. \\
        5 & S1-05 & \code{frontier\_queue.py} & File presence routes review, not quality claim. \\
        6 & S1-06 & \code{cli.py} & CLI can start, add defect, diagnose, repair, and show frontier. \\
        \bottomrule
        \end{longtable}

        These are proposed first-sprint modules and tests. This thesis does not claim the files
        exist.

        \section{API Example}

        Request:

        \begin{verbatim}
        {
          "api": "evaluate_step",
          "contract_id": "OC-2026-05-28-v4",
          "object_type": "DefectResponse",
          "object_id": "DR-old-lineage"
        }
        \end{verbatim}

        Passing result:

        \begin{verbatim}
        {
          "verdict": "PASS",
          "advancement_allowed": true,
          "failed_vetoes": [],
          "repair_target": null
        }
        \end{verbatim}

        Failing result:

        \begin{verbatim}
        {
          "verdict": "BLOCK_WITH_SAME_ARTIFACT_REPAIR",
          "advancement_allowed": false,
          "failed_vetoes": ["missing API example", "missing EVAL linkage"],
          "repair_target": "schema_api_test_excerpt_pack.md"
        }
        \end{verbatim}

        \section{Persistence}

        PATH-A stores state in repository-local JSON:

        \begin{itemize}
        \item \code{.ai\_postdoc\_workbench/manifest.json};
        \item \code{.ai\_postdoc\_workbench/event\_log.jsonl};
        \item \code{.ai\_postdoc\_workbench/objective\_contracts/<objective\_id>.json};
        \item \code{.ai\_postdoc\_workbench/defect\_responses/<defect\_id>.v<N>.json};
        \item \code{.ai\_postdoc\_workbench/reviews/<review\_id>.json};
        \item \code{.ai\_postdoc\_workbench/frontiers/<frontier\_id>.json}.
        \end{itemize}

        Repairs create new object versions or compensating events. Resume loads the latest open
        \code{FrontierItem} and blocks broad rewrite when the open frontier points to a same-artifact
        repair.
        """
    )


def v4_evaluation_chapter() -> str:
    return dedent(
        r"""
        \chapter{Evaluation Against A Rule-Governed Doc Generator}

        \section{Evaluation Principle}

        The Workbench should beat a rule-governed doc generator on behavior, not rhetoric. The
        baseline can write careful prose, quote non-claims, and mention required artifacts. The
        Workbench must block advancement, preserve state, and resume the correct frontier.

        \section{EVAL Fixtures}

        \begin{longtable}{p{0.12\textwidth}p{0.30\textwidth}p{0.32\textwidth}p{0.16\textwidth}}
        \toprule
        Fixture & Input & Expected Workbench behavior & Doc generator failure \\
        \midrule
        EVAL-01 & \code{DefectResponse} missing surface and ticket. & Block with same-artifact repair target. & Writes careful prose. \\
        EVAL-02 & BPP labels but no surfaces, tickets, or fixtures. & Package blocked. & Accepts row presence. \\
        EVAL-03 & Appendix candidate with no product consequence. & Externalize archive. & Keeps appendix. \\
        EVAL-04 & Package ACCEPT used for readiness claim. & Block target transfer. & Upgrades acceptance. \\
        EVAL-05 & Files exist but package review missing. & Route review, no quality claim. & Treats files as progress. \\
        EVAL-06 & Evidence card has no product consequence. & Block body admission. & Inserts evidence. \\
        EVAL-07 & Saved frontier after outage. & Resume open frontier. & Starts broad rewrite. \\
        \bottomrule
        \end{longtable}

        \section{Test Example}

        EVAL-01 input is a defect row missing surface and ticket. Expected behavior is a
        \code{StepVerdict} with \code{BLOCK\_WITH\_SAME\_ARTIFACT\_REPAIR},
        \code{advancement\_allowed=false}, and \code{repair\_target} equal to the same defect row.
        The doc generator failure is writing a careful paragraph about the defect and moving on.

        EVAL-07 input is an event log with an open frontier after review block. Expected behavior is
        \code{resume\_frontier} returning the open same-artifact repair action. The doc generator
        failure is starting a broad rewrite because the context changed.

        \section{Reader-Facing Product Taste}

        The final PDF review must reject a document that is merely longer, cleaner, or more
        compliant. It must ask whether a reader sees a product, whether a builder sees the first
        slice, and whether inherited case material has been cut, merged, or demoted according to
        product function.
        """
    )


def v4_case_evidence_chapter() -> str:
    return dedent(
        r"""
        \chapter{Case Evidence As Product Requirements}

        \section{Case Role}

        The BGS case is not the product identity. It is a stress fixture that exposed the product
        requirements. The case forced the agent to manage source conflicts, review scope, reset
        state, failed diagnostics, unreadable appendix pressure, and inherited chapter inertia. In
        this v4 thesis, case material earns its place only when it supports a product decision.

        \section{Defect To Product Requirement}

        \begin{longtable}{p{0.25\textwidth}p{0.28\textwidth}p{0.37\textwidth}}
        \toprule
        Case defect & User pain & Product requirement \\
        \midrule
        Good diagnostics did not control execution. & PI sees accurate critique followed by weak generation. & \code{StepVerdict} blocks advancement until same-artifact repair passes. \\
        Review acceptance transferred across targets. & Narrow acceptance becomes false readiness. & \code{ReviewEvent} records authority scope and blocked claims. \\
        Appendix material became unreadable filler. & Reader cannot find product decisions. & No-appendix policy plus EvidenceDecisionFilter. \\
        Old chapters survived by inertia. & Product thesis reads like repair archaeology. & Chapter deletion/subordination matrix with default cut rule. \\
        Schema/API/test detail was compressed. & Builder cannot estimate first sprint. & Schema/API/test excerpt pack and first-sprint acceptance tests. \\
        Outage/reset state caused broad restarts. & Agent loses the next safe frontier. & \code{FrontierQueue} and append-only persistence. \\
        \bottomrule
        \end{longtable}

        \section{Demoted Evidence}

        Several inherited chapters are no longer standalone body chapters. Hypothesis-world
        scheduling, BGS likelihood readiness, proof-obligation registries, chapter-package gates,
        and quantitative dominance audits may remain future research or external archive material.
        They do not control the product thesis because they do not define the PATH-A first slice.

        \section{Non-Claim Boundary}

        This case-evidence chapter does not claim BGS correctness, corrected-model status,
        likelihood readiness, data readiness, or implementation readiness. It claims only that the
        observed failures justify specific Workbench requirements.
        """
    )


def v4_roadmap_nonclaims_chapter() -> str:
    return dedent(
        r"""
        \chapter{Roadmap, Non-MVP, And Non-Claims}

        \section{Roadmap}

        The recommended next frontier is controlled PATH-A implementation planning, not a stronger
        readiness claim. The planning sequence is:

        \begin{enumerate}
        \item dependency graph for \code{contracts.py}, \code{defect\_response.py},
        \code{diagnostics.py}, \code{persistence.py}, \code{frontier\_queue.py}, and \code{cli.py};
        \item EVAL-01 and EVAL-07 test skeletons;
        \item local JSON persistence contract;
        \item CLI flow for start, add defect, diagnose, repair, route review, record frontier, and
        resume;
        \item review of code and tests under an implementation-specific target.
        \end{enumerate}

        \section{Non-MVP}

        PATH-B MCP orchestration, PATH-C editor/IDE surfaces, production web UI, multi-user
        collaboration, automatic source retrieval, automatic theorem/model correction, and BGS
        correction are outside MVP. They may become future paths only after PATH-A state semantics
        and EVAL behavior are implemented and reviewed.

        \section{No Appendix}

        Evidence archives, ledgers, review transcripts, and reset memos remain in the repository.
        They are not reproduced as a thesis appendix. Evidence enters the thesis only when it
        changes a product decision, component, workflow, schema, API, test, roadmap item, or
        non-claim boundary.

        \section{Explicit Non-Claims}

        This thesis does not claim:

        \begin{itemize}
        \item Phase 7 acceptance;
        \item monograph completion;
        \item PATH-A code existence;
        \item EVAL tests have been implemented or run;
        \item implementation readiness;
        \item production readiness;
        \item BGS correctness;
        \item corrected-model status.
        \end{itemize}

        The thesis is a reader-facing industrial product design proposal. It specifies what should
        be built first and why; it does not claim that the product has already been built.
        """
    )


def evidence_archive_note() -> str:
    return dedent(
        r"""
        \backmatter
        \chapter*{Evidence Archive}

        The detailed ledgers, review transcripts, reset memos, and fixture records for this design
        live outside the thesis body in the repository. They are intentionally not reproduced as an
        appendix. The governing rule is that evidence enters the thesis only when it changes a
        product decision, a component boundary, a data object, an API/MCP boundary, an MVP ticket,
        or an evaluation test. Archive completeness receives zero thesis credit.
        """
    )


def main() -> None:
    chapter_blocks = [
        v6_panel_readable_product_proposal_chapter(),
        v5_worked_workbench_session_chapter(),
    ]

    body = "\n\n".join(chapter_blocks)
    tex = dedent(
        rf"""
        \documentclass[11pt,oneside]{{book}}
        \usepackage[margin=1in]{{geometry}}
        \usepackage{{amsmath,amssymb}}
        \usepackage{{array}}
        \usepackage{{booktabs}}
        \usepackage{{longtable}}
        \usepackage{{enumitem}}
        \usepackage{{hyperref}}
        \hypersetup{{hidelinks}}
        \setcounter{{secnumdepth}}{{2}}
        \setcounter{{tocdepth}}{{2}}
        \setlist[itemize]{{topsep=3pt,itemsep=2pt,parsep=0pt}}
        \setlist[enumerate]{{topsep=3pt,itemsep=2pt,parsep=0pt}}
        \setlength{{\emergencystretch}}{{3em}}
        \newcommand{{\code}}[1]{{\texttt{{\small #1}}}}

        \title{{AI Postdoc Workbench\\\large Panel-Readable Product Proposal}}
        \author{{DynareMCP AI-PostDoc Program}}
        \date{{May 29, 2026}}

        \begin{{document}}
        \maketitle
        \frontmatter

        \chapter*{{Abstract}}
        This proposal introduces the AI Postdoc Workbench, a local research-control tool for a PI
        or senior researcher supervising AI agents on long research and writing projects. The
        Workbench stops a recurring failure: strong critique can arrive after weak prose or weak
        product artifacts have already advanced. It changes that workflow by admitting a task,
        checking the next artifact, blocking weak steps, forcing repair of the same artifact, routing
        scoped review, and saving the next safe action for resume after interruption.

        The requested approval is narrow. Approve the product design and first local build path for
        a pre-implementation Workbench. The MVP is a local command-line/library loop for one active
        project: task contracts, problem-to-product response rows, blocking diagnostic results,
        scoped review records, saved frontiers, and an append-only event log. Production web UI,
        broad retrieval, orchestration, automatic model correction, deployment hardening, and
        implementation-readiness claims are outside scope.

        The body opens with the product, user, pain, workflow, MVP, first build path, value
        proposition, risks, and non-claims in plain language. The worked example session appears
        only afterward as support evidence. This proposal does not claim actual panel approval,
        first-build-path code existence, implemented acceptance tests, implementation readiness,
        production readiness, BGS correctness, or corrected-model status.

        \chapter*{{Reader Contract}}
        The reader should expect a panel-readable product proposal, not a repository history. The
        first body chapter answers what the Workbench is, who uses it, what pain it solves, what
        the user does first, what happens when the system finds a weak step, what the MVP is, what
        is outside MVP, what gets built first, why the first local build path comes first, how the
        Workbench differs from a rules-based document generator, what evidence supports the design,
        and what is not being claimed.

        The second chapter is marked support evidence. It contains the worked session and therefore
        uses internal identifiers that a builder may need. Those identifiers are not the proposal's
        opening path. Page and word counts are explanatory only; proposal quality depends on fresh
        panel comprehension, value, buildability, risk honesty, and scoped non-claims.

        \tableofcontents
        \mainmatter

        {body}

        {evidence_archive_note()}

        \end{{document}}
        """
    )
    OUT.write_text(tex, encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    main()
