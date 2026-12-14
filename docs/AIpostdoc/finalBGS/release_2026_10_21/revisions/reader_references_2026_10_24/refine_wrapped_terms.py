"""Complete the contextual vocabulary pass, allowing line-wrapped phrases."""
from pathlib import Path
import json
import re

out = Path(__file__).resolve().parent
release = out.parents[1]
compiled = json.loads((release / 'build_evidence/recurrence_exec_v110/compiled_input_hashes.json').read_text())
replacements = [
    ('same-surface', 'same-model'), ('Same-surface', 'Same-model'),
    ('restricted surface', 'restricted model'),
    ('declared surface', 'specified model'),
    ('limited-B16 surface', 'limited-B16 model'),
    ('reconstruction surface', 'reconstruction'),
    ('computational surface', 'computational model'),
    ('reconstructed surface', 'reconstructed likelihood'),
    ('tested surface', 'tested specification'),
    ('code-surface', 'implementation'),
    ('code surface', 'implementation'),
    ('source-surface tension', 'discrepancy between the reconstructed result and the published interval'),
    ('evidence surface', 'body of evidence'),
    ('surface-matching', 'specification-matching'),
    ('prior surface', 'prior distribution'),
    ('policy-measure surface', 'set of policy measures'),
    ('model and sampler surface', 'model and saved sampler'),
    ('final-surface', 'final-model'),
    ('selected-surface', 'selected-model'),
    ('full-surface', 'full-model'),
    ('The matched surface used', 'The matched comparison used'),
    ('establish the surface as final full BGS', 'establish the specification as the final full BGS model'),
    ('whatever surface is promoted as the final candidate', 'whichever model is selected as the final candidate'),
    ('Four surfaces were considered', 'Four model specifications were considered'),
    ('that receiver, its units', 'that economic relation, its units'),
    ('one receiver and ignoring the other', 'one equation and ignoring the other'),
    ('through every receiver', 'through every affected equation'),
]
records = []
for name in compiled:
    if not name.startswith('source/') or not name.endswith('.tex'):
        continue
    path = release / name
    text = path.read_text()
    edits = []
    for old, new in replacements:
        protected = []
        for pattern in [
            r'(?m)^\s*%[^\n]*',
            r'\\begin\{(equation\*?|align\*?|alignat\*?|gather\*?|multline\*?|verbatim|lstlisting)\}[\s\S]*?\\end\{\1\}',
            r'\\\[[\s\S]*?\\\]', r'\\\([\s\S]*?\\\)',
            r'\\(?:code|texttt|path|label|ref|eqref|cite|input|typeout)\{[^}]*\}',
        ]:
            protected.extend((m.start(), m.end()) for m in re.finditer(pattern, text))
        pattern = r'(?<!\w)' + r'\s+'.join(re.escape(w) for w in old.split()) + r'(?!\w)'
        matches = [m for m in re.finditer(pattern, text)
                   if not any(a <= m.start() < b for a, b in protected)]
        for m in reversed(matches):
            text = text[:m.start()] + new + text[m.end():]
        if matches:
            edits.append({'old': old, 'new': new, 'count': len(matches)})
    if edits:
        path.write_text(text)
        records.append({'file': name, 'edits': edits})
(out / 'wrapped_term_replacements.json').write_text(json.dumps(records, indent=2) + '\n')
print(json.dumps({'files':len(records), 'substitutions':sum(e['count'] for r in records for e in r['edits'])}))
