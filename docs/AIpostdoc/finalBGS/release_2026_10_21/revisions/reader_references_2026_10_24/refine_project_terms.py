"""One-time contextual terminology repairs; preserves math and provenance keys."""
from pathlib import Path
import json
import re
from expand_references import protected_spans

out = Path(__file__).resolve().parent
release = out.parents[1]
compiled = json.loads((release / 'build_evidence/recurrence_exec_v110/compiled_input_hashes.json').read_text())
replacements = [
    ('same-surface', 'same-model'),
    ('Same-Surface', 'Same-Model'),
    ('model-surface', 'model-specification'),
    ('candidate equation surface', 'candidate equation system'),
    ('candidate model surface', 'candidate model specification'),
    ('candidate surface', 'candidate model'),
    ('restricted surface', 'restricted model'),
    ('Restricted Surface', 'Restricted Model'),
    ('declared surface', 'specified model'),
    ('model surface', 'model specification'),
    ('raw-mode surface', 'model evaluated at the recorded mode'),
    ('full-BGS surface', 'full BGS model'),
    ('limited-B16 surface', 'limited-B16 model'),
    ('limited-B16 code surface', 'limited-B16 implementation'),
    ('limited-B16 package-local surface', 'local limited-B16 implementation'),
    ('active-lambda surface', 'active-liquidity model'),
    ('source-led surface', 'source-led model'),
    ('local reconstruction surface', 'local reconstruction'),
    ('pydsge surface', 'pydsge implementation'),
    ('computational surface', 'computational model'),
    ('full-BGS parameter surface', 'full-BGS parameter specification'),
    ('full 54-parameter surface', 'full 54-parameter model'),
    ('current surface', 'current model'),
    ('that same surface', 'that same model specification'),
    ('that surface', 'that model specification'),
    ('this surface', 'this model specification'),
    ('surface decision', 'model-selection decision'),
    ('surface mismatch', 'specification mismatch'),
    ('reconstructed surface', 'reconstructed model'),
    ('tested surface', 'tested specification'),
    ('captured surface', 'saved model specification'),
    ('reconstruction surface', 'reconstruction'),
    ('policy-measure surface', 'set of policy measures'),
    ('every liquidity receiver', 'every equation affected by liquidity'),
    ('named receiver in the structural equations', 'specified role in the structural equations'),
    ('sender--receiver links', 'dependencies between equations'),
    ('first source receiver', 'first affected source equation'),
    ('first downstream receiver', 'first affected economic quantity'),
    ('bank-capacity receiver', 'bank-capacity term'),
    ('measurement receiver', 'measurement relation'),
    ('first receiver changed', 'first economic quantity changed'),
    ('The next receivers are', 'The next quantities affected are'),
    ('those receivers', 'those economic relations'),
    ('all other receiver terms', 'all other affected terms'),
    ('one receiver and ignoring the other', 'one equation and ignoring the other'),
    ('through every receiver', 'through every affected equation'),
    ('Through Every Receiver', 'Through Every Affected Equation'),
    ('until its receiver is supplied', 'until the missing equation is supplied'),
    ('the macro side of the handoff', 'the macroeconomic relations needed here'),
    ('The Filter As The Empirical Receiver Of The Spell', 'How The Filter Infers The Lower-Bound Path'),
    ('the regenerated artifact', 'the regenerated figure'),
    ('regenerated Figure 1 artifact', 'regenerated Figure 1'),
    ('reader-facing reproduction artifact', 'reproduction of the reported graph'),
    ('BGS appendix equations (C.78--C.85) carries', 'BGS appendix equations (C.78--C.85) carry'),
    ('BGS appendix equations (C.44--C.51) is', 'The block of BGS appendix equations (C.44--C.51) is'),
    ('BGS appendix equations (C.86--C.96) is', 'The block of BGS appendix equations (C.86--C.96) is'),
]
changes = []
for name in compiled:
    if not name.startswith('source/') or not name.endswith('.tex'):
        continue
    path = release / name
    text = path.read_text()
    edits = []
    spans = protected_spans(text)
    # Apply each substitution in sequence, recalculating protected locations.
    for old, new in replacements:
        matches = [m for m in re.finditer(re.escape(old), text)
                   if not any(a <= m.start() < b for a, b in spans)]
        if not matches:
            continue
        for m in reversed(matches):
            text = text[:m.start()] + new + text[m.end():]
        edits.append({'old': old, 'new': new, 'count': len(matches)})
        spans = protected_spans(text)
    if edits:
        path.write_text(text)
        changes.append({'file': name, 'replacements': edits})
(out / 'project_term_replacements.json').write_text(json.dumps(changes, indent=2) + '\n')
print(json.dumps({'files': len(changes), 'substitutions': sum(e['count'] for f in changes for e in f['replacements'])}))
