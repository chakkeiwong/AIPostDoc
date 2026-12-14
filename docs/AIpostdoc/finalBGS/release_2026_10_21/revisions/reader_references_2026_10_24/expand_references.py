"""One-time, audited prose-only expansion of BGS reference names from v105.

Does not alter mathematical environments, code arguments, labels or file paths.
The replacement log is a review aid, not a comprehension verdict.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'source'
BASE = ROOT / 'build_evidence/recurrence_exec_v105'
OUT = Path(__file__).resolve().parent

def protected_spans(text):
    spans = []
    for pattern in [
        r'(?m)^\s*%[^\n]*',
        r'\\begin\{(equation\*?|align\*?|alignat\*?|gather\*?|multline\*?|verbatim|lstlisting)\}[\s\S]*?\\end\{\1\}',
        r'\\\[[\s\S]*?\\\]', r'\\\([\s\S]*?\\\)',
        r'(?<!\\)\$\$[\s\S]*?(?<!\\)\$\$',
        r'(?<!\\)\$[^$]*?(?<!\\)\$',
    ]:
        spans.extend((m.start(), m.end()) for m in re.finditer(pattern, text))
    # Arguments whose spelling is an executable/provenance/navigation key.
    commands = r'\\(?:code|texttt|url|path|label|ref|eqref|pageref|cite|input|includegraphics|typeout|BGSVisualPlacement|BGSVisualRecall|BGSDeclareVisual)(?:\[[^\]]*\])?\{'
    for m in re.finditer(commands, text):
        depth = 1
        end = m.end()
        while end < len(text) and depth:
            if text[end] == '{' and text[end - 1] != '\\': depth += 1
            elif text[end] == '}' and text[end - 1] != '\\': depth -= 1
            end += 1
        spans.append((m.start(), end))
    return sorted(spans)

def expand(text, filename):
    # Source subsections share the C.n notation with source equations.
    text = re.sub(r'(?<![\w])(?:BGS )?Appendix C\.([1-6])(?!\d|--)',
                  r'BGS appendix subsection C.\1', text)
    # A paragraph heading already names the relation: put its source last.
    text = re.sub(r'\\paragraph\{(C\.\d+(?:(?:--| and )C\.\d+)?): ([^{}]+)\.\}',
                  lambda m: r'\paragraph{' + m[2][0].upper() + m[2][1:] +
                  ' (BGS appendix ' + ('equations ' if '--' in m[1] or ' and ' in m[1] else 'equation ') +
                  '(' + m[1] + ')).}', text)
    protected = protected_spans(text)
    changes = []
    pattern = r'(?<![\w./-])C\.\d+(?:(?:--|/| and )C\.\d+)*(?![\w./])'
    for m in re.finditer(pattern, text):
        if any(a <= m.start() < b for a, b in protected): continue
        before = text[max(0, m.start()-90):m.start()]
        # Already explicit, or a source subsection rather than an equation.
        if re.search(r'(?:equations?|subsections?)\s*\(?\s*$', before, re.I): continue
        if re.search(r'subsections?[^.\n]{0,50}C\.\d+,?\s*$', before, re.I): continue
        # Do not disturb the deliberately explained list of source numbering.
        if 'numbers its equations' in before or 'numbers its \\emph{subsections}' in before: continue
        value = m.group()
        plural = any(x in value for x in ['--', '/', ' and '])
        value = value.replace('/', ') and (')
        replacement = 'BGS appendix ' + ('equations ' if plural else 'equation ') + '(' + value + ')'
        # Replace a redundant preceding source-name token in the same operation.
        start = m.start()
        prefix = re.search(r'(?:BGS|[Ss]ource|[Ss]ource equation|[Ss]ource equations)\s+$', before)
        if prefix:
            start -= len(prefix.group())
        changes.append((start, m.end(), replacement, text[start:m.end()]))
    for start, end, replacement, old in reversed(changes):
        text = text[:start] + replacement + text[end:]
    # The macro marks an ID as a local record and supplies a descriptive
    # footnote at its first use in each chapter. Key openings are edited by hand.
    protected = protected_spans(text)
    local_changes = []
    for m in re.finditer(r'(?<![A-Za-z0-9_/.-])D\d{2,4}[A-Z]?(?![A-Za-z0-9_/.-])', text):
        if any(a <= m.start() < b for a, b in protected): continue
        before = text[max(0,m.start()-70):m.start()]
        if m.group() not in RECORD_NAMES: continue
        line=text[text.rfind('\n',0,m.start())+1:text.find('\n',m.end())]
        if any(x in line for x in [r'\section',r'\subsection',r'\chapter',r'\addcontentsline']): continue
        # Explicit explanations already naming the evidence record need no note.
        if re.search(r'(?:records?|label(?:s)?|called|as|draft)\s*\(?\s*$',before,re.I): continue
        local_changes.append((m.start(),m.end(),r'\BGSRecord{'+m.group()+'}',m.group()))
    for start,end,replacement,old in reversed(local_changes):
        text=text[:start]+replacement+text[end:]
    return text, changes, local_changes

def main():
    inputs = json.loads((BASE/'manifest.json').read_text())['source_hashes']
    compiled=set()
    for line in (BASE/'bgs_release_candidate_2026_10_21.fls').read_text().splitlines():
        if line.startswith('INPUT '):
            p=Path(line[6:]);p=(p if p.is_absolute() else ROOT.parent/p).resolve()
            compiled.add(p)
    records = []
    for rel in inputs:
        if not rel.startswith('source/') or not rel.endswith('.tex'): continue
        path=ROOT/rel
        if path.resolve() not in compiled: continue
        # The visual catalogue contains provenance keys and compact diagrams;
        # its visible wording is handled explicitly, not by lexical expansion.
        if path.name=='visual_master_catalog.tex': continue
        old=path.read_text()
        new,source,local=expand(old,path.name)
        if old!=new:
            path.write_text(new)
            records.append({'file':rel,'before_sha256':hashlib.sha256(old.encode()).hexdigest(),
                'after_sha256':hashlib.sha256(new.encode()).hexdigest(),
                'source_references':[{'old':x[3],'new':x[2]} for x in source],
                'local_records':[{'old':x[3],'new':x[2]} for x in local]})
    (OUT/'reference_expansion_changes.json').write_text(json.dumps(records,indent=2)+'\n')
    print(json.dumps({'files':len(records),'source_references':sum(len(x['source_references']) for x in records),
                      'local_record_qualifiers':sum(len(x['local_records']) for x in records)}))

RECORD_NAMES=json.loads((OUT/'record_descriptions.json').read_text()) if (OUT/'record_descriptions.json').exists() else {}

if __name__=='__main__': main()
