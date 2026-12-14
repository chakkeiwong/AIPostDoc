"""Local arithmetic and source preservation, not a historical model rerun."""
from pathlib import Path
import difflib
import hashlib
import json
import math
import re
import sympy as S

release=Path(__file__).resolve().parents[2]
out=Path(__file__).resolve().parent
baseline=release/'build_evidence/recurrence_exec_v50/source'
frozen=release/'build_evidence/recurrence_exec_v51/source'
candidate=frozen if frozen.exists() else release/'source'
checks={}
def check(name,condition):
    checks[name]=bool(condition)
    assert checks[name],name

check('max_of_mean_illustration',max((0+2)/2,(2+0)/2)==1)
check('mean_of_maxima_illustration',(max(0,2)+max(2,0))/2==2)
check('annualization_commutes_with_draw_mean',4*((1+3)/2)==(4*1+4*3)/2)
check('slack_example_violates_floor',S.Rational(-2,10)<0)
check('binding_example_respects_maximum',max(0,S.Rational(-2,10))==0)
d=S.Rational(1,100);eps=S.Rational(4,100);z=S.Rational(1,10)
check('variance_example_old_quadratic',z*z/d==1)
check('variance_example_new_quadratic',z*z/eps==S.Rational(1,4))
delta=-S.Rational(1,2)*(S.log(eps/d)+z*z/eps-z*z/d)
check('variance_example_log_density_change',abs(float(delta)+.3181471805599453)<1e-14)
check('variance_floor_example_determinant_ratio',eps/d==4)
U=S.Matrix([[S.Rational(3,5),-S.Rational(4,5)],[S.Rational(4,5),S.Rational(3,5)]])
D=S.diag(S.Rational(1,100),S.Rational(1,4));Sigma=U*D*U.T;e=S.Matrix([S.Rational(1,10),S.Rational(2,10)]);rot=U.T*e
check('orthogonal_gaussian_determinant',Sigma.det()==D.det())
check('orthogonal_gaussian_quadratic',(e.T*Sigma.inv()*e)[0]==(rot.T*D.inv()*rot)[0])

bs=chr(92);changed=[];diffs=[];inventories={}
for p in sorted(candidate.glob('*.tex')):
    old=(baseline/p.name).read_text();new=p.read_text()
    if old==new:continue
    changed.append(p.name);inventories[p.name]={}
    for env in ['equation','align','gather','multline','tabular']:
        pattern=re.escape(bs+'begin{'+env+'}')+'.*?'+re.escape(bs+'end{'+env+'}')
        a=re.findall(pattern,old,re.S);b=re.findall(pattern,new,re.S)
        check(p.name+'_'+env+'_preserved',a==b);inventories[p.name][env]=len(a)
    label=re.escape(bs+'label{')+'[^}]+}'
    check(p.name+'_labels_preserved',re.findall(label,old)==re.findall(label,new))
    inventories[p.name]['net_whitespace_words']=len(new.split())-len(old.split())
    if p.name=='part_iv_candidate_and_evidence_route.tex':
        marker=bs+'ifdefined'+bs+'bgsrendercandidateexperiments'
        check('chapter15_arm_unchanged',old.split(marker)[0]==new.split(marker)[0])
        for value in ['-992.0206707582074','-952.7910998947327','-39.22957086347467',
                      '-993.8438','-952.8445861069526','-40.9992138930474',
                      '1.8231292','0.0534862','1.7696430','-0.8965292',
                      '+7.9447026','-1.1551950','645.7162','102.26','99.4681','0.149']:
            check('historical_value_'+value,old.count(value)==new.count(value))
        for text in ['186 loaded observations, 11 observables','common 45-parameter mode',
                     '2004Q4 through 2019Q4','all 2,000 stored draws','Among 145 recorded flagged snapshots, 74',
                     'sixteen official masked rows flagged','historical contemporaneous binding test']:
            check('historical_identity_'+text,text in old and text in new)
    if p.name=='visual_master_catalog.tex':
        check('only_P056_question_changed',old.replace('Which of these four procedures answers the question at hand, and which ones answer different questions?',
              'What does each historical computation establish about the economic result?')==new)
    if p.name=='sme_scene_experiments.tex':
        for text in ['0.05','7.94','C.75','C.38','Posterior exploration']:
            check('scene_retains_'+text,text in old and text in new)
    diffs.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='v50/'+p.name,tofile='v51/'+p.name))
check('only_three_intended_sources_changed',set(changed)=={'part_iv_candidate_and_evidence_route.tex','sme_scene_experiments.tex','visual_master_catalog.tex'})
record={'baseline':str(baseline),'candidate':str(candidate),'source_hashes':{n:hashlib.sha256((candidate/n).read_bytes()).hexdigest() for n in changed},'checks':checks,'inventories':inventories,'all_pass':all(checks.values()),'scope':'Named local examples and preservation only; no filter, historical result, full-model validation or reader acceptance.'}
(out/'ch17_v51_focused_checks.json').write_text(json.dumps(record,indent=2)+chr(10))
(out/'v50_v51_source.diff').write_text(''.join(diffs))
print(json.dumps(record,indent=2))
