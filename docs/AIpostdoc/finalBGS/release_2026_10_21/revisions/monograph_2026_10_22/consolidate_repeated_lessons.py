"""Consolidate confirmed duplicates without removing distinct results."""
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
S = BASE / "source"
scene_path = S / "sme_scene_efficient_obc.tex"
scene = scene_path.read_text()
opening = scene[:scene.index(r"\section*{The geometric sum is repeated substitution written once}")]
opening = opening.replace(r"\begin{teachingscene}", "")
opening = opening.replace(r"\scenequestion{How can repeated backward substitution be stored without hiding" + "\n" + "where the expected duration enters today's choice?}",
                          "The next calculation stores repeated substitution while keeping its\nduration dependence explicit.")
scene_path.write_text(opening)

p = S / "parts_ii_iii_causal_reader_route.tex"
s = p.read_text()
aliases = {
    "reader-p23-scalar-geometric-spell": ["sme-efficient-scalar-sum"],
    "reader-p23-geometric-spell": ["sme-efficient-matrix-sum", "sme-efficient-geometric-form"],
    "reader-p23-matrix-geometric-proof": ["sme-efficient-geometric-proof"],
    "reader-p23-terminal-manifold": ["sme-efficient-terminal-manifold"],
    "reader-p23-duration-control": ["sme-efficient-duration-control"],
    "reader-p23-start-duration-control": ["sme-efficient-start-duration-control"],
    "reader-p23-efficient-spell-test": ["sme-efficient-spell-test"],
    "reader-p23-singular-original-system": ["sme-efficient-redundant-rows"],
}
for label, extra in aliases.items():
    old = r"\label{eq:" + label + "}"
    assert s.count(old) == 1
    s = s.replace(old, old + "\n" + "\n".join(r"\label{eq:" + x + "}" for x in extra))

old = "\\[\nx_{t+1}=nx_t+d.\n\\]"
assert s.count(old) == 1
s = s.replace(old, "\\begin{equation}\nx_{t+1}=nx_t+d.\n\\label{eq:sme-efficient-scalar-law}\n\\end{equation}")
old = "\\[\nx_{t+1}=Nx_t+q_0\\bar r.\n\\]"
assert s.count(old) == 1
s = s.replace(old, "\\begin{equation}\nx_{t+1}=Nx_t+q_0\\bar r.\n\\label{eq:sme-efficient-matrix-law}\n\\end{equation}")

a = scene.index("For $n=0.8$")
b = scene.index(r"\section*{The matrix version", a)
numerical = scene[a:b]
s = s.replace("Matrices do the same job.  Order now matters, but the logic does not.",
              numerical + "Matrices do the same job. Order now matters, but the logic does not.", 1)
s = s.replace("The path still needs an ending. Let the unique stable solution with an\nall-slack continuation be $c=\\Omega s$.",
              "The path still needs an ending. Let the unique stable solution with an\nall-slack continuation be\n\\begin{equation}\nc=\\Omega s.\n\\label{eq:sme-efficient-terminal-rule}\n\\end{equation}", 1)
a = scene.index("The earlier values $1,1.8,2.44$")
b = scene.index("For a candidate $(l,k)$, the test is", a)
numerical = scene[a:b]
marker = r"\section{A faster representation must still satisfy the path inequalities}"
s = s.replace(marker, numerical + "\n" + marker, 1)
marker = "\\section{Applying the three rate concepts to BGS}"
s = s.replace(marker, r"""A concrete inconsistency remains impossible to repair by changing coordinates:
\begin{equation}
c_t-s_{t-1}=0,\qquad c_t-s_{t-1}=1.
\label{eq:sme-efficient-inconsistent-rows}
\end{equation}
The redundant-row example in the preceding chapter had one equation written
twice. Here the two rows demand different values of the same quantity. An
invertible transformation preserves that contradiction. This distinction
must be resolved before treating a failed matrix inverse as a solver issue.

""" + marker, 1)
p.write_text(s)

p = S / "paper_appendix_mathematical_issues_reader_chapter.tex"
s = p.read_text()
a = s.index(r"\subsubsection{The twenty-unit holder swap}")
b = s.index(r"\subsubsection{The source-faithful replacement for the YAML hybrid}", a)
example = s[a:b]
s = s[:a] + s[b:]
marker = "The fixed-price holder swap above is the discriminating check:"
assert s.count(marker) == 1
s = s.replace(marker, example + marker, 1)
p.write_text(s)
print("Chapter9 repeats one derivation once; distinct scalar/rank examples retained; entrant law now precedes its arithmetic.")
