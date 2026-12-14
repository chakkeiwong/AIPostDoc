"""Verify this language revision against frozen v114; no readability verdict."""
from pathlib import Path
from collections import Counter
import argparse,hashlib,json,re,difflib
import fitz
from PIL import Image, ImageChops, ImageDraw

DISPLAY=re.compile(r'\\begin\{(equation\*?|align\*?|gather\*?|multline\*?|eqnarray\*?|displaymath)\}.*?\\end\{\1\}|\\\[.*?\\\]',re.S)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def comments(s):return re.sub(r'(?m)(?<!\\)%.*$','',s)
def inline(s):
 s=DISPLAY.sub('',comments(s));out=[];i=0
 while i<len(s):
  if s.startswith('\\(',i):
   j=s.find('\\)',i+2)
   if j<0:raise ValueError('unclosed inline math')
   out.append(s[i:j+2]);i=j+2
  elif s[i]=='$':
   j=i+1
   while j<len(s):
    if s[j]=='\\':j+=2;continue
    if s[j]=='$':break
    j+=1
   if j==len(s):raise ValueError('unclosed dollar math')
   out.append(s[i:j+1]);i=j+1
  elif s[i]=='\\':i+=2
  else:i+=1
 return out

def numbers(s):
 # A sentence-final period is punctuation, not part of a decimal.
 # Preserve Chapter 22 and Chapter 22. as the same numeric reference.
 return Counter(re.findall(r'(?<![A-Za-z0-9.])\d+(?:[,.]\d+)*(?![A-Za-z0-9]|\.\d)',comments(s)))
def command(s,name):return re.findall(r'\\'+name+r'(?:\[[^]]*\])?\{[^}]*\}',comments(s))

parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--version',required=True,type=int);args=parser.parse_args()
out=Path(__file__).resolve().parent;r=out.parents[1];base=r/'build_evidence/recurrence_exec_v114';build=r/f'build_evidence/recurrence_exec_v{args.version}'
exceptions=json.loads((out/'reviewed_display_edits.json').read_text())
allowed={(x['file'],x['index']):x for x in exceptions}
checks=[];errors=[];patch=[];hunks=[]
figure_edits=json.loads((out/'reviewed_figure_edits.json').read_text()) if (out/'reviewed_figure_edits.json').exists() else []
diagram_environment_edits=json.loads((out/'reviewed_diagram_environment_edits.json').read_text()) if (out/'reviewed_diagram_environment_edits.json').exists() else []
figure_checks=[]
for e in figure_edits:
 original=r.parents[3]/e['original_path'];presentation=r/e['presentation_path'];frozen=build/e['presentation_path']
 if not frozen.exists():
  errors.append('Missing frozen presentation figure: '+e['presentation_path']);continue
 aimg=Image.open(original).convert('RGB');bimg=Image.open(frozen).convert('RGB')
 same_size=aimg.size==bimg.size==tuple(e['size'])
 outside_exact=False
 if same_size:
  diff=ImageChops.difference(aimg,bimg);draw=ImageDraw.Draw(diff)
  for x0,y0,x1,y1 in e['editable_title_rectangles_xyxy']:draw.rectangle((x0,y0,x1-1,y1-1),fill=0)
  outside_exact=diff.getbbox() is None
 valid=bool(e['review_reason'] and same_size and outside_exact and digest(original)==e['original_sha256'] and digest(presentation)==digest(frozen)==e['presentation_sha256'])
 figure_checks.append({'presentation_path':e['presentation_path'],'hashes_and_non_title_pixels_preserved':valid})
 if not valid:errors.append('Figure preservation failed: '+e['presentation_path'])
for old in sorted((base/'source').glob('*.tex')):
 new=build/'source'/old.name;a=old.read_text();b=new.read_text()
 if a==b:continue
 ad=[m.group() for m in DISPLAY.finditer(a)];bd=[m.group() for m in DISPLAY.finditer(b)]
 modified=[]
 for i,(x,y) in enumerate(zip(ad,bd)):
  if x==y:continue
  e=allowed.get((old.name,i))
  valid=bool(e and e['old']==x and e['new']==y and e['review_reason'])
  modified.append({'index':i,'reviewed_prose_only':valid})
  if not valid:errors.append(f'Unreviewed display change: {old.name}:{i}')
 # Normalize only reviewed figure paths before counting prose numbers. Dates
 # embedded in historical paths are provenance, not numerical findings.
 b_provenance=b
 for e in figure_edits:
  if e['file']==old.name and e['old'] in a and e['new'] in b:
   b_provenance=b_provenance.replace(e['new'],e['old'])
 # Normalize only the two phase102 layout directives whose exact anchors match.
 layout_edits=[
  ('parts_v_vi_scientific_reader_route.tex',r'\pagebreak[4]'+chr(10)+r'\section{Exact lower-bound tests fail on the local reconstructed paths}',r'\Needspace{20\baselineskip}'+chr(10)+r'\section{Exact lower-bound tests fail on the local reconstructed paths}'),
  ('bgs_mathematical_economic_teaching_reconstruction.tex',r'\Needspace{26\baselineskip}'+chr(10)+r'\section{Why Setting One Liquidity Coefficient To Zero Does Not Remove Liquidity}',r'\Needspace{18\baselineskip}'+chr(10)+r'\section{Why Setting One Liquidity Coefficient To Zero Does Not Remove Liquidity}')
 ]
 for filename,before,after in layout_edits:
  if old.name==filename and a.count(before)==1 and b.count(after)==1 and before not in b:
   b_provenance=b_provenance.replace(after,before,1)
 removed=numbers(a)-numbers(b_provenance);added=numbers(b_provenance)-numbers(a)
 permitted_date=old.name=='bgs_forensic_opening_repaired_main.tex' and removed==Counter({'22':1}) and added==Counter({'24':1})
 # The removed 4 is TeX's forced-pagebreak priority, not a result or equation number.
 # Permit only this exact, reviewed source replacement; all other numeric losses fail.
 layout_before=r'\pagebreak[4]'+chr(10)+r'\section{Third Break: Liquidity, Interest Rates, Wages, and Observations}'
 layout_after=r'\Needspace{20\baselineskip}'+chr(10)+r'\section{Liquidity, Interest Rates, Wages, and Observations}'
 permitted_layout=(old.name=='errors_and_gaps_linear_synthesis.tex' and removed==Counter({'4':1}) and a.count(layout_before)==1 and b.count(layout_after)==1 and layout_before not in b)
 capital_before=r'\pagebreak[4]'+chr(10)+r'\subsection{Capital Producers And Investment Dynamics}'
 capital_after=r'\Needspace{20\baselineskip}'+chr(10)+r'\subsection{Capital Producers And Investment Dynamics}'
 permitted_layout=permitted_layout or (old.name=='chapter_7_source_led_archive.tex' and removed==Counter({'4':1}) and a.count(capital_before)==1 and b.count(capital_after)==1 and capital_before not in b)
 if removed and not permitted_date and not permitted_layout:errors.append(f'Removed number tokens: {old.name}: {dict(removed)}')
 row={'file':old.name,'baseline_sha256':digest(old),'candidate_sha256':digest(new),'display_counts':[len(ad),len(bd)],'changed_displays':modified,'inline_sequence_exact':inline(a)==inline(b),'label_sequence_exact':command(a,'label')==command(b,'label'),'citation_sequence_exact':command(a,'cite\\w*')==command(b,'cite\\w*'),'figure_inputs_exact':command(a,'includegraphics')==command(b,'includegraphics'),'environment_sequence_exact':command(a,'begin')==command(b,'begin'),'removed_numbers':dict(removed),'added_numbers':dict(added),'date_change_reviewed':permitted_date}
 row['reviewed_pagebreak_priority_removal']=permitted_layout
 # Normalize only the exact reviewed diagram blocks for the environment check.
 # Mathematical, numeric, citation and source-binding checks still use actual text.
 environment_comparator=b
 for e in diagram_environment_edits:
  if e['file']==old.name and e['review_reason'] and a.count(e['old'])==1 and b.count(e['new'])==1:
   environment_comparator=environment_comparator.replace(e['new'],e['old'],1)
 row['environment_sequence_preserved_or_reviewed']=command(a,'begin')==command(environment_comparator,'begin')
 row['figure_inputs_preserved_or_reviewed']=command(a,'includegraphics')==command(b_provenance,'includegraphics')
 checks.append(row)
 for k in ['inline_sequence_exact','label_sequence_exact','citation_sequence_exact','figure_inputs_preserved_or_reviewed','environment_sequence_preserved_or_reviewed']:
  if not row[k]:errors.append(f'{k} failed: {old.name}')
 if len(ad)!=len(bd):errors.append(f'Display count changed: {old.name}')
 patch.extend(difflib.unified_diff(a.splitlines(keepends=True),b.splitlines(keepends=True),fromfile='v114/'+old.name,tofile=f'v{args.version}/'+old.name))
 for tag,i,j,k,l in difflib.SequenceMatcher(None,a.splitlines(),b.splitlines(),autojunk=False).get_opcodes():
  if tag!='equal':hunks.append({'file':old.name,'baseline_lines':[i+1,j],'candidate_lines':[k+1,l],'before':'\n'.join(a.splitlines()[i:j]),'after':'\n'.join(b.splitlines()[k:l]),'semantic_review':'pending unless recorded in contextual edit log'})
manifest=json.loads((build/'manifest.json').read_text());mismatches=[]
for name,h in manifest['source_hashes'].items():
 if digest(build/name)!=h or digest(r/name)!=h:mismatches.append(name)
for name,h in manifest.get('figure_hashes',{}).items():
 if digest(build/name)!=h or digest(r/name)!=h:mismatches.append(name)
if mismatches:errors.append('Source/build hash mismatch')
stem='bgs_release_candidate_2026_10_21';doc=fitz.open(build/f'{stem}.pdf');baseline_pdf=fitz.open(base/f'{stem}.pdf')
invalid_links=[];links=0
for page in doc:
 for link in page.get_links():
  if link['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED):
   links+=1
   if not 0<=link.get('page',-1)<len(doc):invalid_links.append({'page':page.number+1,'link':str(link)})
toc=doc.get_toc();bad_toc=[x for x in toc if not 1<=x[2]<=len(doc)]
log=(build/f'{stem}.log').read_text();warnings=re.findall(r'LaTeX Warning:.*',log);overfull=re.findall(r'Overfull \\[hv]box.*',log);underfull=re.findall(r'Underfull \\[hv]box.*',log)
if invalid_links or bad_toc or warnings or overfull:errors.append('PDF navigation/build warning check failed')
label_re=re.compile(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}')
old_labels=dict(label_re.findall((base/f'{stem}.aux').read_text()));new_labels=dict(label_re.findall((build/f'{stem}.aux').read_text()))
changed_labels=[k for k,v in old_labels.items() if new_labels.get(k)!=v]
if changed_labels:errors.append('Compiled reference numbering changed')
notes=(build/'source/reader_reference_notes.tex').read_text();defined=set(re.findall(r'bgsrecorddesc(D\d+[A-Z]?)',notes));used=set()
for p in (build/'source').glob('*.tex'):used.update(re.findall(r'\\BGSRecord\{(D\d+[A-Z]?)\}',p.read_text()))
undefined=sorted(used-defined)
if undefined:errors.append('Undefined local record description')
result={'baseline':'v114','candidate':f'v{args.version}','baseline_pdf_sha256':digest(base/f'{stem}.pdf'),'candidate_pdf_sha256':digest(build/f'{stem}.pdf'),'pages':[len(baseline_pdf),len(doc)],'changed_sources':checks,'source_mismatches':mismatches,'internal_links':links,'invalid_internal_links':invalid_links,'outline_entries':len(toc),'invalid_outline_entries':bad_toc,'latex_warnings':warnings,'overfull_boxes':overfull,'underfull_boxes':underfull,'changed_compiled_reference_numbers':changed_labels,'undefined_record_descriptions':undefined,'errors':errors,'scope':'Mechanical preservation and document structure only. Does not certify semantic equivalence, continuous reading, independent review, or human acceptance.'}
(out/f'v{args.version}_verification.json').write_text(json.dumps(result,indent=2)+'\n');(out/'current_diff.patch').write_text(''.join(patch));(out/f'v{args.version}_diff_hunks.json').write_text(json.dumps(hunks,indent=2)+'\n')
result['reviewed_figure_preservation']=figure_checks
(out/f'v{args.version}_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='changed_sources'},indent=2));print('Changed source files:',len(checks),'Diff hunks:',len(hunks))
raise SystemExit(bool(errors))
