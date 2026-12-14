from pathlib import Path
import re

root=Path(__file__).resolve().parents[2]
source=root/'source'
for path in source.glob('*.tex'):
    if path.name=='reader_reference_notes.tex': continue
    text=old=path.read_text()
    replacements={
        'Rows BGS appendix equations':'BGS appendix equations',
        'rows BGS appendix equations':'BGS appendix equations',
        '(BGS appendix equation (C.77))':'(C.77)',
        'the BGS appendix equation (C.75) branch':'the bank-discounting branch (BGS appendix equation (C.75))',
        'the BGS appendix equation (C.77) branch':'the entrant-funding branch (BGS appendix equation (C.77))',
        'The BGS appendix equation (C.75) conditional':"The bank discount factor's conditional",
        'The BGS appendix equation (C.77) asset base':'The new-bank funding base (BGS appendix equation (C.77))',
        'The BGS appendix equation (C.79) convention':'The long-bond return convention (BGS appendix equation (C.79))',
        'What D379--D381 Established':'What The Earlier Computational Checks Established',
        'How D445 Changed The Interpretation':'How The Source And Numerical Review Changed The Interpretation',
        'D446 Remaining-Gap Closure Upgrade':'What The Follow-Up Review Resolved',
        'Clean Remaining Gap List After D445 Closure':'Remaining Scientific Questions After The Review',
        'D446 Decisions In Plain Language':'Decisions And Their Scientific Reasons',
        'What D446 Removes From The Open-Unresolved Issue List':'Which Questions The Follow-Up Resolves',
        'Interpretation Retained After D446':'Interpretation After The Follow-Up',
    }
    for a,b in replacements.items(): text=text.replace(a,b)
    anchor=r'\renewcommand{\theHequation}{release.RC.\arabic{equation}}'
    if anchor in text:
        text=text.replace(anchor,anchor+r'''

Here RC means \emph{Reference C in this book}. For example, equation
(RC.20) below tests the initial binding date and first exit date of a
one-period lower-bound spell. It is distinct from equation (C.20) in the
BGS online appendix, which describes differentiated-labor demand. These
reference-guide equations restate and work through the lower-bound reasoning
developed in Chapters 8--11; their meaning is given beside each calculation.
''')
    if text!=old:path.write_text(text)

path=source/'part_iv_candidate_and_evidence_route.tex'
text=path.read_text()
anchor=r'\chapter{Three Experiments, Three Different Answers}'
addition=r'''

Two kinds of numerical evidence must remain separate. The public-output
replay uses values and parameter draws released by the authors. The local
reconstruction implements specified equations independently. Its early
restricted version is called B16 in the research records: 45 parameters are
estimated from 11 observed series, while the direct liquidity coefficient is
fixed at 0.149. The later source-led candidate estimates that coefficient
and has 46 parameters. Neither local name identifies the published model
without the accompanying specification.

Labels beginning with D identify local research records. They are retained
only to locate a particular calculation. The prose states what was held fixed,
what was computed and what the result establishes; explanatory notes identify
a record when it first appears in this chapter.
'''
assert text.count(anchor)==1
text=text.replace(anchor,anchor+addition)
text=text.replace(r"The historical comparison is \BGSRecord{D139A}'s \texttt{d139a\_m} raw-mode row,",
    r'The historical matched-parameter likelihood comparison (\BGSRecord{D139A}) uses the \texttt{d139a\_m} raw-mode calculation,')
text=text.replace(r"\BGSRecord{D140}'s preserved public-output calculation loads",
    r'The stored-output replay (\BGSRecord{D140}) loads')
path.write_text(text)
print('Refined source-reference wording, model aliases, and Reference C numbering.')
