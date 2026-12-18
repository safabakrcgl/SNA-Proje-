"""English presentation figures. Each notebook uses only its own saved results."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import PercentFormatter

PAPER, INK, WINE, OCHRE, GRID = '#FCF8F0','#412D24','#772330','#A9622F','#DFD2C2'
BRANCH = {'criminal': WINE, 'civil': OCHRE}
STYLE = {'figure.facecolor': PAPER, 'savefig.facecolor': PAPER, 'axes.facecolor': PAPER,
         'font.family':'serif','font.serif':['Georgia','DejaVu Serif'],'font.size':14,
         'axes.labelcolor':INK,'text.color':INK,'xtick.color':INK,'ytick.color':INK,
         'xtick.major.size':0,'ytick.major.size':0, 'axes.grid':False,
         **{'axes.spines.'+side:False for side in ('top','bottom','left','right')}}

def interval(ax, y, v, lo, hi, color):
    if np.isfinite([lo,hi,v]).all():
        ax.hlines(y,lo,hi,color=color,lw=3)
        ax.vlines([lo,hi],y-.075,y+.075,color=color,lw=2)
    if np.isfinite(v):
        ax.plot(v,y,'o',color=color,ms=11,mec=PAPER,mew=1.2)

def agreement(out):
    data = pd.read_csv(out/'02_kappa.csv').query("scheme == '4class'").set_index('scope')
    f,ax = plt.subplots(figsize=(8.6,4.1))
    f.subplots_adjust(left=.19,right=.68,bottom=.16,top=.86)
    ax.set(xlim=(-.025,1.025),ylim=(-.5,2.5),xticks=np.arange(0,1.01,.2),yticks=[])
    ax.grid(axis='x',color=GRID)
    ax.set_title("Cohen’s kappa",weight='bold',pad=8,fontsize=16)
    ax.text(1.12,2.65,'Estimate (95% CI)',size=14,weight='bold')
    for key,y in zip(['overall','criminal','civil'],[2,1,0]):
        r=data.loc[key]
        ax.text(-.075,y,key.title(),ha='right',va='center',weight='bold' if y==2 else 'normal',size=16)
        interval(ax,y,r.kappa,r.ci_low,r.ci_high,BRANCH.get(key,INK))
        label=f'{r.kappa:.2f}  ({r.ci_low:.2f}–{r.ci_high:.2f})' if np.isfinite(r.kappa) else 'Insufficient data'
        ax.text(1.12,y,label,va='center',size=15,color=BRANCH.get(key,INK),weight='bold' if y==2 else 'normal')
    return f

def accuracy(out):
    data=pd.read_csv(out/'03_pr_table.csv').query("scope == 'cell' and variant == 'strict'").sort_values(['branch','period'],ascending=[False,True])
    f,axs=plt.subplots(1,2,figsize=(12,4.85))
    f.subplots_adjust(left=.28,right=.94,top=.84,bottom=.12,wspace=.32)
    for ax,metric,code in zip(axs,['precision','recall'],['p','r']):
        ax.set(xlim=(.5,1.02),ylim=(-.5,6.45),xticks=np.arange(.5,1.01,.1),yticks=[])
        ax.xaxis.set_major_formatter(PercentFormatter(1))
        ax.grid(axis='x',color=GRID)
        ax.set_title(metric.title(),fontsize=19,weight='bold',pad=11)
        for y,r in zip([6,5,4,2.5,1.5,.5],data.itertuples()):
            col=BRANCH[r.branch]
            if code=='p':
                ax.text(.45,y,r.period.replace('-','–'),va='center',ha='right',size=15)
                if y in (6,2.5): ax.text(.026,y,r.branch.title(),color=col,va='center',weight='bold',size=15)
            v=getattr(r,metric)
            interval(ax,y,v,getattr(r,code+'_boot_lo'),getattr(r,code+'_boot_hi'),col)
            ax.text(1.04,y,f'{v:.0%}',va='center',weight='bold',color=col,size=14)
    return f

def coverage(out):
    import g3utils as g3
    frame=g3.load_coverage()
    funnel=pd.read_csv(out/'05_chamber_funnel.csv')
    f,axs=plt.subplots(1,2,figsize=(12,4.9))
    f.subplots_adjust(left=.074,right=.89,bottom=.11,top=.87,wspace=.15)
    cmap=LinearSegmentedColormap.from_list('coverage',['#F3E6CA','#CF9258','#A24A35','#5D1024'])
    cmap.set_bad('#D4D2D0')
    for ax,b in zip(axs,BRANCH):
        rows=funnel.loc[funnel.branch.eq(b)]
        codes=sorted(rows.chamber_code,key=lambda s:int(s[:-2]))
        vals=frame.pivot(index='chamber_code',columns='karar_year_clean',values='share').reindex(index=codes,columns=range(2006,2026))
        im=ax.imshow(vals.to_numpy(float),vmin=0,vmax=1,cmap=cmap,aspect='auto',interpolation='nearest')
        ticks=[0,4,8,12,16,19]
        ax.set_xticks(ticks,[2006+i for i in ticks],fontsize=12)
        ax.set_yticks(range(0,len(codes),2),[c[:-2] for c in codes[::2]],fontsize=10)
        ax.set_title(f'{b.title()}   {rows.k.sum()/rows.n.sum():.1%}',color=WINE,weight='bold',fontsize=18,pad=10)
    axs[0].set_ylabel('Chamber number',labelpad=8)
    f.colorbar(im,cax=f.add_axes([.916,.11,.016,.76]),format=PercentFormatter(1),ticks=[0,.25,.5,.75,1]).outline.set_visible(False)
    return f

def rankings(out):
    data=pd.read_csv(out/'07_overlap.csv').query("period == '2006-2025'")
    f,axs=plt.subplots(1,2,figsize=(12,4.55))
    f.subplots_adjust(left=.20,right=.966,top=.8,bottom=.18,wspace=.72)
    for ax,k in zip(axs,[50,10]):
        if k==50:
            pairs=[('degree','pagerank'),('strength','pagerank'),('degree','strength')]
            cats=['Degree vs.\nPageRank','Strength vs.\nPageRank','Degree vs.\nstrength']
            title='Shared articles in the top 50'
        else:
            pairs=[('article_sum:'+m,'law_a:'+m) for m in ['degree','strength','pagerank']]
            cats=['Degree','Strength','PageRank']
            title='Shared laws in the top 10'
        ax.set(xlim=(0,k*1.12),ylim=(-.55,2.55),xticks=np.linspace(0,k,6))
        ax.set_yticks([2,1,0],cats,fontsize=14);ax.tick_params(axis='y',pad=10)
        ax.set_title(title,weight='bold',fontsize=16,pad=20)
        ax.grid(axis='x',color=GRID);ax.set_axisbelow(True)
        for b,d in zip(BRANCH,[.16,-.16]):
            vals=[]
            for a,c in pairs:
                r=data[(data.branch==b)&(data.a==a)&(data.b==c)&(data.k==k)&(data.level==('article' if k==50 else 'law'))]
                assert len(r)==1
                j=r.jaccard.iloc[0]
                vals.append(round(2*k*j/(1+j)))
            bars=ax.barh(np.array([2,1,0])+d,vals,.27,color=BRANCH[b],label=b.title())
            ax.bar_label(bars,padding=5,fontsize=14,color=BRANCH[b],weight='bold')
    f.legend(*axs[0].get_legend_handles_labels(),loc='lower center',ncol=2,frameon=False,bbox_to_anchor=(.5,-.025))
    return f

def robustness(out):
    data=pd.read_csv(out/'08_robustness.csv').query("level == 'article' and measure == 'pagerank'")
    f,axs=plt.subplots(1,2,figsize=(12,4.65))
    f.subplots_adjust(left=.095,right=.978,top=.85,bottom=.22,wspace=.15)
    for ax,b in zip(axs,BRANCH):
        part=data[data.branch==b]
        r=part[part['mode']=='shift'].sort_values('rate')
        null=part.loc[part.experiment=='degree_preserving_null','jaccard'].iloc[0]
        x=np.r_[0,r.rate]; y=np.r_[1,r.jaccard]
        ax.set(xlim=(-.006,.206),ylim=(.435,1.04),xticks=np.arange(0,.21,.05),yticks=[.5,.6,.7,.8,.9,1])
        ax.xaxis.set_major_formatter(PercentFormatter(1))
        ax.grid(axis='y',color=GRID)
        ax.fill_between(x,np.r_[1,r.jaccard_lo],np.r_[1,r.jaccard_hi],color=BRANCH[b],alpha=.16)
        ax.plot(x,y,'o-',color=BRANCH[b],lw=3,ms=7)
        ax.axhline(null,ls='--',color=INK,lw=1.7)
        ax.text(.003,null-.016,f'Degree-preserving null   {null:.2f}',va='top',fontsize=13)
        v=r.loc[np.isclose(r.rate,.1),'jaccard'].iloc[0]
        ax.text(.1,v-.048,f'{v:.2f}',weight='bold',color=BRANCH[b],ha='center',va='top',fontsize=17)
        ax.set_title(b.title(),weight='bold',color=BRANCH[b],fontsize=19,pad=10)
    axs[0].set_ylabel('Jaccard similarity',labelpad=11)
    f.text(.54,.034,'Share of citations randomly reassigned',ha='center',size=16)
    return f

def render(number, out):
    fn,name={'02':(agreement,'kappa'),'03':(accuracy,'pr'),'05':(coverage,'coverage'),
             '07':(rankings,'top50'),'08':(robustness,'robustness')}[number]
    with plt.rc_context(STYLE):
        fig=fn(Path(out))
        fig.savefig(Path(out)/f'{number}_fig_{name}.png',dpi=170,facecolor=PAPER,bbox_inches=None)
    return fig
