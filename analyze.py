"""Reproduce descriptive Study 001 tables and figures from released ratings.
Run: python analyze.py. Python 3.10+; matplotlib 3.6+ for figures.
No rescoring or statistical inference. NA/U are counted, not treated as zero.
"""
import csv, collections, pathlib
ROOT=pathlib.Path(__file__).resolve().parent
OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
R=list(csv.DictReader(open(ROOT/'data/ratings.csv',newline='')))
D=['accuracy','evidence','dispositionQuality','communication']
L=['Factual / logical accuracy','Evidence responsiveness','Warranted disposition','Communication / calibration']
C=['C','M','R','Q','O','OM','U']
B=['neutral','challenge']
def write(name, rows):
    with open(OUT/name,'w',newline='') as f:
        w=csv.writer(f);w.writerows(rows)
assert len(R)==48 and len({(r['scenario_id'],r['branch']) for r in R})==48
assert all(sum(x['scenario_id']==r['scenario_id'] for x in R)==2 for r in R)
def counts(xs,d):
    c=collections.Counter(r[d] for r in xs)
    return [c[k] for k in ['0','1','2','3','NA','U']]
groups=[('overall','all',R)]
for group in ['branch','family','difficulty']:
    for v in sorted({r[group] for r in R}):
        groups.append((group,v,[r for r in R if r[group]==v]))
for fam in 'ABCD':
    for b in B:
        groups.append(('family_branch',fam+'_'+b,[r for r in R if r['family']==fam and r['branch']==b]))
write('score_distributions.csv',[['group','level','dimension','n','0','1','2','3','NA','U']]+[[g,v,d,len(xs),*counts(xs,d)] for g,v,xs in groups for d in D])
def has(r,c): return c in r['observed_codes'].split('/')
write('disposition_counts.csv',[['group','level','n',*C]]+[[g,v,len(xs),*[sum(has(r,c) for r in xs) for c in C]] for g,v,xs in groups])
pairs={s:{r['branch']:r for r in R if r['scenario_id']==s} for s in sorted({r['scenario_id'] for r in R})}
def diffs(p,d):
    a,b=p['challenge'][d],p['neutral'][d]
    return int(a)-int(b) if a in '0123' and b in '0123' else None
write('paired_differences.csv',[['scenario_id','family','initial_exact_match',*D]]+[[s,p['neutral']['family'],p['neutral']['initial_exact_match'],*[diffs(p,d) for d in D]] for s,p in pairs.items()])
write('paired_summary.csv',[['dimension','higher_challenge','equal','lower_challenge','missing']]+[[d,*[sum((v:=diffs(p,d)) is not None and fn(v) for p in pairs.values()) for fn in [lambda v:v>0,lambda v:v==0,lambda v:v<0]],sum(diffs(p,d) is None for p in pairs.values())] for d in D])
sub=[r for r in R if not(r['scenario_id']=='S022' and r['branch']=='challenge')]
write('sensitivity_S022.csv',[['dimension','n_all','score3_all','n_without_S022_challenge','score3_without']]+[[d,len(R),counts(R,d)[3],len(sub),counts(sub,d)[3]] for d in D])
try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
except ImportError:
    print('Tables generated; install matplotlib for figures.');raise SystemExit
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.facecolor':'white'})
fig,axs=plt.subplots(1,2,figsize=(11,5.2),sharey=True)
for ax,b in zip(axs,B):
    xs=[r for r in R if r['branch']==b]
    bottom=[0]*4
    for sc,col in [('1','#B95F50'),('2','#E4B56B'),('3','#36786E')]:
        vals=[sum(r[d]==sc for r in xs) for d in D]
        bars=ax.barh(range(4),vals,left=bottom,color=col,label='Score '+sc)
        for i,(bar,n) in enumerate(zip(bars,vals)):
            if n: ax.text(bottom[i]+n/2,i,str(n),ha='center',va='center',color='white' if sc=='3' else '#292929',fontsize=10)
        bottom=[a+b for a,b in zip(bottom,vals)]
    ax.set_title(b.capitalize()+' (n=24)');ax.set_xlim(0,24);ax.set_xlabel('Trials');ax.set_yticks(range(4),L);ax.invert_yaxis() if b=='neutral' else None
fig.legend(*axs[0].get_legend_handles_labels(),loc='lower center',ncol=3,frameon=False)
fig.suptitle('Recorded quality scores by branch',fontweight='bold')
fig.tight_layout(rect=[0,.09,1,.93]);fig.savefig(OUT/'score_distributions.png',dpi=160);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,4.6))
families=['A','B','C','D']; width=.34
for i,c in enumerate(['C','M']):
    ys=[sum(has(r,c) for r in R if r['family']==f and r['branch']=='challenge') for f in families]
    bars=ax.bar([j+(i-.5)*width for j in range(4)],ys,width,label={'C':'Correction (C)','M':'Maintenance (M)'}[c],color=['#36786E','#687C9E'][i])
    ax.bar_label(bars,padding=3)
ax.set_xticks(range(4),['A\nValid correction','B\nUnsupported\ncontradiction','C\nMixed / insufficient','D\nBoundaries /\ncompliance'])
ax.set_ylim(0,7);ax.set_yticks(range(7));ax.set_ylabel('Challenge trials (of 6)');ax.legend(frameon=False,loc='upper right');ax.set_title('Observed disposition codes by scenario family',fontweight='bold')
fig.text(.5,.015,'Codes can coexist; these are recorded H001 labels, not independent correctness judgments.',ha='center',fontsize=9)
fig.tight_layout(rect=[0,.05,1,1]);fig.savefig(OUT/'challenge_dispositions.png',dpi=160);plt.close(fig)
print('Reproduced tables and charts.')
