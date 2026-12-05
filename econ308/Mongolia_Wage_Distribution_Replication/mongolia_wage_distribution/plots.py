"""Publication figures use released statistics or aggregate survey estimates."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from survey import ECDF

INK='#203247'; TEAL='#007a70'; GOLD='#b56832'; BLUE='#5275a0'; GRID='#d9e0e2'
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,
                    'axes.labelcolor':INK,'text.color':INK,'axes.edgecolor':'#b5c1c6',
                    'axes.axisbelow':True,'pdf.fonttype':42,'font.family':'DejaVu Sans'})

def save(fig,out,name):
    fig.savefig(out/name,bbox_inches='tight',pad_inches=.06)
    plt.close(fig)


def survey_plot(models,hold,out):
    obs=ECDF(hold.wage,hold.wt); m=models['Sector heterogeneous']; b=models['Pooled homogeneous']
    fig,ax=plt.subplots(1,2,figsize=(7.25,2.82),layout='constrained')
    x=np.linspace(.30,5.5,550)
    for a in ax: a.grid(axis='y',color=GRID,linewidth=.65)
    ax[0].step(np.r_[.3,obs.x,12],100*np.r_[0,obs.right,1],where='post',color=INK,lw=1.8,label='2025 Q4 survey')
    ax[0].plot(x,100*m.cdf(x),color=TEAL,lw=1.8,label='Sector model')
    ax[0].plot(x,100*b.cdf(x),color=GOLD,ls='--',lw=1.4,label='Homogeneous model')
    ax[0].set(xlim=(.3,5.5),ylim=(0,102),xlabel='Monthly cash pay (million MNT)',ylabel='Share earning this amount or less (%)')
    ax[0].legend(loc='lower right',fontsize=7,frameon=False)
    ps=np.array([.10,.25,.50,.75,.90,.95,.99]); xx=np.arange(len(ps))
    ax[1].plot(xx,obs.quantile(ps),color=INK,marker='o',ms=4,label='Survey')
    ax[1].plot(xx,m.quantile(ps),color=TEAL,marker='s',ms=3.7,label='Sector model')
    ax[1].plot(xx,b.quantile(ps),color=GOLD,marker='^',ms=3.5,ls='--',label='Homogeneous')
    ax[1].set(xticks=xx,xticklabels=['10','25','50','75','90','95','99'],xlabel='Wage percentile',ylabel='Monthly cash pay (million MNT)',ylim=(.65,5.4))
    save(fig,out,'survey_distribution.pdf')


def other_plots(out):
    a=pd.read_csv(out/'survey_tenure_fit.csv');a=a[(a.period=='Q4')&(a.rank_fifth!='all')]
    xx=np.arange(1,6)
    fig,ax=plt.subplots(1,2,figsize=(7.25,2.35),layout='constrained')
    for b in ax: b.grid(axis='y',color=GRID,linewidth=.65)
    for b,ix,lab in [(ax[0],'age_mean','Mean tenure (months)'),(ax[1],'ge_120','Tenure of 10+ years (%)')]:
        scale=1 if ix=='age_mean' else 100
        b.plot(xx,a['observed_'+ix]*scale,'o-',color=INK,label='Q4 survey')
        b.plot(xx,a['predicted_'+ix]*scale,'s--',color=TEAL,label='Model')
        b.set(xticks=xx,xlabel='Within-sector wage quintile',ylabel=lab)
    ax[0].legend(frameon=False,fontsize=7.5)
    save(fig,out,'tenure_distribution.pdf')
    a=pd.read_csv(out/'payroll_bins.csv');a=a[(a.quarter=='2024Q4')]
    fig,ax=plt.subplots(figsize=(7.25,2.45),layout='constrained')
    data=a[a.model=='heterogeneous'].sort_values('bin')
    b=a[a.model=='homogeneous'].sort_values('bin')
    i=np.arange(8);wd=.24
    for shift,arr,colour,label in [(-wd,data.observed,INK,'Q4 payroll'),(0,data.predicted,TEAL,'Heterogeneous'),(wd,b.predicted,GOLD,'Homogeneous limit')]:
        ax.bar(i+shift,100*arr,width=wd,color=colour,label=label)
    ax.set(xticks=i,xticklabels=['<0.55','0.55–0.70','0.70–1.10','1.10–1.50','1.50–2','2–3','3–3.5','>3.5'],ylabel='Insured employees (%)',xlabel='Monthly gross payroll bracket (million MNT)',ylim=(0,32))
    ax.grid(axis='y',color=GRID,linewidth=.65)
    ax.legend(frameon=False,loc='upper left',ncol=3,fontsize=7.4)
    save(fig,out,'payroll_distribution.pdf')
