from pathlib import Path
from collections import Counter
import fitz,json,hashlib,difflib,re,sys,sympy as s
v=int(sys.argv[1]);R=Path('docs/AIpostdoc/finalBGS/release_2026_10_21');O=R/'revisions/recurrence_2026_10_22'
f='source/bgs_mathematical_economic_teaching_reconstruction.tex'; old=(R/'build_evidence/recurrence_exec_v100'/f).read_text();new=(R/f).read_text()
dis=re.compile(r'\\begin\{(equation\*?|align\*?|gather\*?)\}.*?\\end\{\1\}|\\\[.*?\\\]',re.S);num=re.compile(r'\\begin\{(equation|align|gather)\}.*?\\end\{\1\}',re.S)
A=[m.group() for m in dis.finditer(old)];B=[m.group() for m in dis.finditer(new)];missing=list((Counter(A)-Counter(B)).elements());assert not missing
assert [m.group() for m in num.finditer(old)]==[m.group() for m in num.finditer(new)]
labels=lambda t:re.findall(r'\\label\{[^}]+\}',t);cites=lambda t:re.findall(r'\\cite\w*\{[^}]+\}',t)
assert labels(old)==labels(new);assert not (Counter(cites(old))-Counter(cites(new)))
checks=[]
def check(name,expr):
 r=s.simplify(expr);assert r==0,(name,r);checks.append({'name':name,'residual':str(r),'pass':True})
Kb,Kh,Kcb,dKb,dKh,dKcb,Q,Y,dQ,dY=s.symbols('Kb Kh Kcb dKb dKh dKcb Q Y dQ dY',positive=True);K=Kb+Kh+Kcb;dK=dKb+dKh+dKcb
check('weighted level clearing',dKcb/K-(dK/K-Kb/K*dKb/Kb-Kh/K*dKh/Kh))
z=s.symbols('z');check('first derivative of log-to-relative-level',s.diff(s.exp(z)-1,z).subs(z,0)-1)
check('public zero baseline remains finite', (dKcb/K).subs(Kcb,0)-dKcb/(Kb+Kh))
check('capital steady-price GDP cancellation',dKcb/K*(Q*K/(4*Y))-Q*dKcb/(4*Y))
Bb,Bh,Bcb,dBb,dBh,dBcb,Qb=s.symbols('Bb Bh Bcb dBb dBh dBcb Qb',positive=True);Btot=Bb+Bh+Bcb
check('bond weighted clearing',(dBb+dBh+dBcb)/Btot-Bb/Btot*dBb/Bb-Bh/Btot*dBh/Bh-dBcb/Btot)
check('bond GDP scaling',dBcb/Btot*(Qb*Btot/(4*Y))-Qb*dBcb/(4*Y))
m=Q*Kcb/(4*Y);diff=s.diff(m,Kcb)*dKcb+s.diff(m,Q)*dQ+s.diff(m,Y)*dY
check('full GDP ratio differential',diff-(Q*dKcb/(4*Y)+Kcb*dQ/(4*Y)-Q*Kcb*dY/(4*Y**2)))
check('zero baseline valuation terms vanish',diff.subs(Kcb,0)-Q*dKcb/(4*Y))
check('illustrative bank reallocation',-s.Rational(80,100)*(-s.Rational(2,80))-s.Rational(2,100))
la,th,De=s.symbols('lambda theta Delta',nonnegative=True);w=De*la/(1+la)*th
check('zero bond diversion wedge',w.subs(De,0));check('zero shadow value wedge',w.subs(la,0))
phi,N=s.symbols('phi N',positive=True);check('fixed leverage capacity sensitivity',s.diff(phi*N,N)-phi)
p=R/f'build_evidence/recurrence_exec_v{v}/bgs_release_candidate_2026_10_21.pdf';d=fitz.open(p);base=R/'build_evidence/recurrence_exec_v100/bgs_release_candidate_2026_10_21.pdf';db=fitz.open(base)
sys.path.insert(0,str(R/'review_tools'));from map_review_versions import pages
T=pages(p);T0=pages(base);clip=fitz.Rect(0,60,612,730)
def raster(doc,n):return hashlib.sha256(doc[n-1].get_pixmap(dpi=72,clip=clip).samples).hexdigest()
index={}
for n,t in enumerate(T0,1):index.setdefault(t,[]).append(n)
matches=[];exceptions=[];changed=[]
for n,t in enumerate(T,1):
 c=index.get(t,[]);eq=[k for k in c if raster(db,k)==raster(d,n)]
 if eq:matches.append({'old_page':min(eq,key=lambda k:abs(k-n)),'new_page':n})
 elif c:exceptions.append({'new_page':n,'text_matches':c})
 else:changed.append(n)
out=Path(f'/tmp/bgs_ch6_reference_v{v}');out.mkdir(exist_ok=True)
for n in sorted(set(changed+[e['new_page'] for e in exceptions])):d[n-1].get_pixmap(dpi=120).save(out/f'p{n:03}.png')
links=[];bad=[]
for page in d:
 for l in page.get_links():
  if l['kind'] in (fitz.LINK_GOTO,fitz.LINK_NAMED):
   links.append(l)
   if not 0<=l.get('page',-1)<len(d):bad.append([page.number+1,l])
toc=d.get_toc();bt=[t for t in toc if not 1<=t[2]<=len(d)];log=p.with_suffix('.log').read_text();man=json.loads((p.parent/'manifest.json').read_text());sm=[f for f,h in man['source_hashes'].items() if hashlib.sha256((R/f).read_bytes()).hexdigest()!=h]
spans=[]
for typ,i,j,k,l in difflib.SequenceMatcher(None,old.splitlines(),new.splitlines(),autojunk=False).get_opcodes():
 if typ!='equal':spans.append({'id':f'C6R-S{len(spans)+1:02}','operation':typ,'old_lines':[i+1,j],'new_lines':[k+1,l],'before':'\n'.join(old.splitlines()[i:j]),'after':'\n'.join(new.splitlines()[k:l])})
(O/f'ch6_reference_v100_v{v}_change_spans.json').write_text(json.dumps(spans,indent=2)+'\n');(O/f'ch6_reference_v100_v{v}.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='v100/'+f,tofile=f'v{v}/'+f)))
res={'candidate':f'v{v}','comparator':'v100','pages':len(d),'pdf_sha256':man['pdf_sha256'],'same_body_text_raster_matches':len(matches),'matching_pages':matches,'text_equal_raster_different':exceptions,'changed_or_reflowed':changed,'old_displays':len(A),'new_displays':len(B),'removed_old_displays':missing,'numbered_environments_retained':len(list(num.finditer(old))),'labels_identical':True,'old_citations_retained':True,'added_citations':list((Counter(cites(new))-Counter(cites(old))).elements()),'local_algebra_checks':checks,'internal_links':len(links),'invalid_links':bad,'outline_entries':len(toc),'invalid_outlines':bt,'latex_warnings':len(re.findall(r'LaTeX Warning:',log)),'overfull':len(re.findall(r'Overfull \\[hv]box',log)),'underfull':len(re.findall(r'Underfull \\[hv]box',log)),'active_source_mismatches':sm}
(O/f'ch6_reference_v{v}_checks.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps({k:val for k,val in res.items() if k not in ['matching_pages','local_algebra_checks']},indent=2));print('Algebra checks:',len(checks));print('Chapter7:',[t for t in toc if 'Smets' in t[1]]);print('Change spans:',[(r['id'],r['before'][:60],r['after'][:70]) for r in spans])
assert not sm and not bad and not bt
