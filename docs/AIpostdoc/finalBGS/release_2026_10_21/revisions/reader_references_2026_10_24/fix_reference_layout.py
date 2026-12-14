from pathlib import Path
import importlib.util
import re

out=Path(__file__).resolve().parent
root=out.parents[1]
spec=importlib.util.spec_from_file_location('expansion',out/'expand_references.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
for path in (root/'source').glob('*.tex'):
    if path.name in ['reader_reference_notes.tex','visual_master_catalog.tex']:continue
    text=old=path.read_text()
    # Compact source columns already pair each symbol with its meaning.
    def table(m):
        value=m.group()
        if 'Main source role' not in value:return value
        value=value.replace('Main source role','BGS appendix equation(s)')
        value=re.sub(r'BGS appendix equations? \((C\.[^)]*)\)',r'(\1)',value)
        return value
    text=re.sub(r'\\begin\{tabular\}[\s\S]*?\\end\{tabular\}',table,text)
    protected=mod.protected_spans(text);changes=[]
    # Sentence-final references were excluded from the first pass's filename guard.
    for m in re.finditer(r'(?<![\w./-])C\.\d+(?:(?:--|/)C\.\d+)*(?![\w/]|\.[A-Za-z0-9])',text):
        if any(a<=m.start()<b for a,b in protected):continue
        before=text[max(0,m.start()-100):m.start()]
        line=text[text.rfind('\n',0,m.start())+1:text.find('\n',m.end())]
        if 'Main source role' in line:continue
        # A parenthesized or explicitly introduced source number is already marked.
        if before.endswith('('):continue
        if re.search(r'(?:equations?|subsections?|eqs?\.)\s*$',before,re.I):continue
        if 'numbers its equations' in before or 'subsections' in before:continue
        if 'BGS appendix' in before and re.search(r'C\.\d+[^A-Za-z]*$',before):continue
        value=m.group();rep='BGS appendix '+('equations ' if '/' in value or '--' in value else 'equation ')+'('+value.replace('/',') and (')+')'
        start=m.start();prefix=re.search(r'(?:BGS|[Ss]ource)\s+$',before)
        if prefix:start-=len(prefix.group())
        changes.append((start,m.end(),rep))
    for a,b,replacement in reversed(changes):text=text[:a]+replacement+text[b:]
    # Replace jargon for relations outside the printed Appendix C sequence.
    text=text.replace('post-C.96','additional model').replace('Post-C.96','Additional model')
    # Local IDs at sentence ends/range endpoints also need explicit treatment.
    protected=mod.protected_spans(text);changes=[]
    for m in re.finditer(r'(?<![A-Za-z0-9_/])D\d{2,4}[A-Z]?(?![A-Za-z0-9_/]|\.[A-Za-z0-9])',text):
        if m.group() not in mod.RECORD_NAMES or any(a<=m.start()<b for a,b in protected):continue
        before=text[max(0,m.start()-60):m.start()]
        line=text[text.rfind('\n',0,m.start())+1:text.find('\n',m.end())]
        if r'\BGSRecord{' in before[-12:]:continue
        if any(x in line for x in [r'\section',r'\chapter',r'\addcontentsline']):continue
        if re.search(r'(?:records?|as|draft)\s*$',before,re.I):continue
        changes.append((m.start(),m.end(),r'\BGSRecord{'+m.group()+'}'))
    for a,b,replacement in reversed(changes):text=text[:a]+replacement+text[b:]
    if text!=old:path.write_text(text)
print('Compacted explained lookup columns and expanded remaining prose references.')
