"""One-use, guarded moves for the October 22 monograph revision.

These moves retain source blocks, displays, labels and citations. They are
editorial changes to the frozen v16 baseline, not a general authoring system.
"""
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[2] / "source"


def cut(text, start, end):
    a = text.index(start)
    b = text.index(end, a)
    return text[:a] + text[b:], text[a:b]


def before(text, marker, block):
    assert text.count(marker) == 1, marker
    return text.replace(marker, block + "\n" + marker, 1)


p = SOURCE / "forensic_introduction.tex"
s = p.read_text()
s, mechanism = cut(s, r"\section*{The mechanism the evidence must test}",
                   r"\section*{Where the public mathematical account breaks or branches}")
s = before(s, r"\section*{The evidence boundary and the mechanism to test}", mechanism)
s = s.replace(r"\section*{The evidence boundary and the mechanism to test}",
              r"\section*{Following the mechanism into equations and computations}")
s = s.replace("Because each arrow is a claim-bearing object, the\nnext task is to inspect the dates, units, constraints, and regime path that make\nthe chain valid.  The following sections do that in that order.",
              "Each link therefore needs an equation with a specified date and\nunit, and the equations must agree on the expected lower-bound path. That\nrequirement takes us from the economic explanation to the published model and\nthe computations used to evaluate it.")
p.write_text(s)

p = SOURCE / "bgs_mathematical_economic_teaching_reconstruction.tex"
s = p.read_text()
s, reference = cut(s, r"\section*{Reference Map Before The Equations}",
                   r"\section{GK2013 Section 2.1: Households}")
reference = reference.replace("Reference Map Before The Equations", "The Derived GK Relations At A Glance")
s = before(s, r"\section{What the benchmark now explains}", reference)
s, bridge = cut(s, r"\paragraph{Bridge to BGS notation.}",
                r"\section{GK2013 Section 2.4: Direct Household Securities Holdings}")
s = before(s, r"\chapter{Smets--Wouters Medium-Scale Backbone}", bridge)
s = s.replace("These are\nthe source boundaries the equations below must preserve; the maps that follow\nare retrieval aids, not a second mechanism opening.",
              "These financing and arbitrage assumptions are needed throughout\nthe derivation. We begin with the household's valuation of the deposit payoff,\nthen derive the bank's additional return requirement. A notation reference\nfollows the completed model.")
s, reference = cut(s, r"\section{SW Equation-By-Equation Reader Map Into BGS}",
                   r"\section{Resource Constraint And Absorption}")
reference = reference.replace("SW Equation-By-Equation Reader Map Into BGS", "Translating The Derived SW Equations Into BGS")
reference = reference.replace("This selective map previews the source rows and their BGS uses. The following\nsections supply their derivations; in particular, the reset-price and union\nproblems have not yet been solved. For the map define", "The household, investment, price and wage problems now supply the\ncoefficients that BGS inherits. We collect those results here to identify what\nthe financial extension receives and what it changes. Recall")
reference = reference.replace("fully defined and derived in their immediately following dedicated sections.", "defined and derived in the preceding price and wage sections.")
s = before(s, r"\section{SW-to-GK Interface}", reference)
p.write_text(s)

p = SOURCE / "sme_scene_computation.tex"
s = p.read_text()
s = s.replace(r"\begin{teachingscene}", "", 1).replace(r"\end{teachingscene}", "")
s = s.replace(r"\section*{One hidden state and one observation}",
              r"\section{One Hidden State And One Observation}")
s = s.replace(r"\scenequestion{What does the likelihood add to this state update?}",
              "The state update answers how our estimate changes. The likelihood\nanswers a different question: how probable was this observation before it\narrived?")
s, rest = cut(s, "The full BGS state-space object has the same two laws in vector form:",
              r"\section*{Four calculations that are often called one calculation}")
# The vector equations are exactly repeated in the receiving chapter. Preserve
# their label there; the following four-test and ridge discussion moves after
# likelihood/posterior definitions rather than preceding them.
idx = s.index(r"\section*{Four calculations that are often called one calculation}")
comparisons = s[idx:]
s = s[:idx]
p.write_text(s)

p = SOURCE / "parts_v_vi_scientific_reader_route.tex"
s = p.read_text()
a = s.index("The model describes an economy whose full state is not observed.")
b = s.index("The calculation has a direction", a)
s = s[:a] + ("The scalar example has separated a hidden state, a noisy observation,\n"
               "a statistical update and a predictive density. The full model repeats\n"
               "these operations jointly for many quantities. Its covariance matrix must\n"
               "also describe how errors move together across those quantities.\n\n") + s[b:]
s = s.replace(r"\label{eq:panel-state-measurement}",
              r"\label{eq:panel-state-measurement}" + "\n" + r"\label{eq:sme-computation-state-space}", 1)
s, likelihood = cut(s, "The same scalar example also shows what a likelihood is doing.",
                    r"\section{What ``the same model'' requires}")
likelihood = likelihood.replace("The same scalar example also shows what a likelihood is doing.",
                                "The Gaussian density just derived includes uncertainty about the hidden\nstate. A useful limiting case treats that state prediction as known.")
likelihood = r"\subsection{From Prediction Densities To Parameter Evidence}" + "\n\n" + likelihood
s = before(s, r"\subsection{Parameter coordinates, priors, and covariance}", likelihood)
comparisons = comparisons.replace(r"\section*{Four calculations that are often called one calculation}",
                                  r"\section{Four Different Uses Of The Computed Model}")
s = before(s, r"\section{What ``the same model'' requires}", comparisons)
p.write_text(s)
print("Moved GK/SW reference material behind derivations; integrated Chapter 20 teaching sequence; reordered introduction.")
