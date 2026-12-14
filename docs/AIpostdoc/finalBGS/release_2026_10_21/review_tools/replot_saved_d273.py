"""Relabel saved D273 arrays; no model import, simulation, or estimation."""
from pathlib import Path
import hashlib
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

REPO=Path(__file__).resolve().parents[5]
RELEASE=Path(__file__).resolve().parents[1]
SOURCE=REPO/'docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d273_appendix_g6_expected_duration_reconstruction_2026_07_01/run/d273_g6_expected_duration_arrays.npz'
a=np.load(SOURCE,allow_pickle=False)
dates=a['dates'].astype(str);state=a['state_k'];trans=a['transition_k']
assert state.shape==trans.shape==(12,88)
assert np.all(state[a['state_flag']==2]==17)
assert np.all(trans[a['transition_flag']==2]==17)
assert np.count_nonzero(a['state_flag']==2)==231
assert np.count_nonzero(a['transition_flag']==2)==8
x=np.arange(88);quarters=[f'{d[:4]}Q{(int(d[5:7])-1)//3+1}' for d in dates]
fig=plt.figure(figsize=(11,7.7),layout='constrained')
gs=fig.add_gridspec(3,4,height_ratios=[2.2,.55,1.25])
ax=fig.add_subplot(gs[0,:]);mean=np.nanmean(state,axis=0);lo,hi=np.nanpercentile(state,[10,90],axis=0)
ax.plot(x,mean,color='#1f77b4',lw=2,label='Mean returned k, updated-state input')
ax.fill_between(x,lo,hi,color='#1f77b4',alpha=.18,label='Empirical 10–90% range across 12 selected reconstructions')
ax.plot(x,np.nanmean(trans,axis=0),color='#b63633',lw=1.5,ls='--',label='Mean returned k, transition input')
ax.axhline(17,color='#666666',lw=.7,ls=':',label='Search cap: flag-2 failures return k = 17')
ax.set_ylim(-.4,18);ax.set_ylabel('Returned binding-spell index k')
ticks=np.linspace(0,87,8,dtype=int);ax.set_xticks(ticks,[quarters[i] for i in ticks])
ax.legend(loc='upper left',fontsize=8);ax.grid(axis='y',alpha=.15)
ax.set_title('Returned lower-bound duration indices, including search failures',fontsize=13)
tx=fig.add_subplot(gs[1,:]);tx.axis('off');tx.text(.5,.5,'12 high-probability parameter/state reconstructions; no averaging over unknown future shocks.\nAll flags retained: 231 of 1,056 updated-state values and 8 of 1,056 transition values are flag-2 failures.',ha='center',va='center',fontsize=10)
for n,q in enumerate(['2009Q1','2011Q1','2012Q1','2013Q1']):
 i=quarters.index(q);hx=fig.add_subplot(gs[2,n]);hx.hist(state[:,i],bins=np.arange(19)-.5,color='#4c78a8',edgecolor='white')
 hx.set_xlim(-.5,17.5);hx.set_title(q);hx.set_xlabel('Returned k');hx.set_xticks([0,4,8,12,17]);hx.set_ylim(0,12)
 if n==0:hx.set_ylabel('Selected reconstruction count')
for suffix in ['pdf','png']:fig.savefig(RELEASE/'figures'/f'd273_saved_spell_indices.{suffix}',dpi=170)
manifest={'source':str(SOURCE.relative_to(REPO)),'sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'operation':'same nanmean, percentile, and histograms as saved historical D273, with corrected labels; all flags retained','state_flag2':231,'transition_flag2':8,'shape':[12,88],'models_executed':False,'figure':str((RELEASE/'figures/d273_saved_spell_indices.pdf').relative_to(REPO))}
(RELEASE/'reviews/d273_saved_replot_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest))
