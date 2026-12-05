"""Eight distribution figures using aggregate CSV outputs of distributions.py."""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, MultipleLocator
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
import pandas as pd


INK="#192E43"
MUTED="#4B6271"
GRID="#DBE3E7"
PALETTE={"observed":"#243D59","original":"#BE5B23","extended":"#007F76"}
LABELS={"observed":"Observed Q4","original":"Original BM","extended":"Extended BM"}
DASH={"observed":"-","original":"--","extended":"-"}
SOURCE="Source: Mongolia 2025 LFS, Q4. 2,066 interviews, survey-weighted. Model estimates use Q1–Q3."
COVERAGE="Ages 25–54, ordinary employees with employer social insurance and monthly main-job cash pay."
FILES=["01_observed","02_original_observed","03_extended_observed","04_three_distributions",
       "05_earnings_cdfs","06_wage_quantiles","07_lorenz_gini","08_productivity_sensitivity"]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":12,"text.color":INK,"axes.labelcolor":INK,
                     "xtick.color":MUTED,"ytick.color":MUTED,"axes.spines.right":False,
                     "axes.spines.top":False,"axes.spines.left":False,"axes.edgecolor":GRID,
                     "pdf.fonttype":42,"axes.axisbelow":True,"figure.facecolor":"white",
                     "axes.facecolor":"white","savefig.facecolor":"white"})


def page(no,title,sub,foot2=COVERAGE):
    fig=plt.figure(figsize=(12,6.6))
    fig.text(.075,.94,title,fontsize=24.5,fontweight="bold",ha="left",va="top")
    fig.text(.076,.855,sub,fontsize=13.1,color=MUTED,va="top")
    fig.text(.075,.062,SOURCE,fontsize=9.4,color=MUTED)
    fig.text(.075,.028,foot2,fontsize=9.4,color=MUTED)
    fig.text(.973,.031,f"Fig. {no}",fontsize=10,ha="right",color=MUTED)
    return fig


def axis(fig,pos=(.08,.215,.89,.49)):
    ax=fig.add_axes(pos)
    ax.grid(axis="y",color=GRID,linewidth=.8)
    ax.tick_params(length=0,pad=6)
    return ax


def legend(fig,ax,**kwargs):
    handles,labels=ax.get_legend_handles_labels()
    fig.legend(handles,labels,loc="upper left",bbox_to_anchor=(.073,.809),
               ncol=kwargs.get("ncol",len(labels)),frameon=False,
               handlelength=2.3,handletextpad=.6,columnspacing=1.7,borderpad=.1,fontsize=12)


def money_axis(ax):
    ax.set_xlabel("Monthly pay (million MNT)",labelpad=10)


def draw(root):
    root=Path(root)
    dest=root/"figures";dest.mkdir(parents=True,exist_ok=True)
    read=lambda name: pd.read_csv(root/"tables"/(name+".csv"))
    bins=read("bracket_shares"); cdf=read("cdf"); quant=read("quantiles")
    lor=read("lorenz"); sens=read("sensitivity_quantiles"); pf=read("performance")
    pf=pf[pf.period.eq("q4")].set_index("model")
    right=read("empirical_q4_ecdf")
    models=["observed","original","extended"]
    def finish(fig,i,pages):
        fig.savefig(dest/(FILES[i-1]+".png"),dpi=320)
        fig.savefig(dest/(FILES[i-1]+".pdf"))
        pages.savefig(fig)
        plt.close(fig)
    with PdfPages(root/"Mongolia_Wage_Distribution_Figures.pdf",
                  metadata={"Title":"The distribution of Mongolian employee wages","Author":"Labour economics course project"}) as pages:
        titles=["Where monthly earnings fell in the survey","The original model clusters wages below its ceiling",
                "Employer heterogeneity broadens the wage distribution","Observed wages and both equilibrium predictions"]
        subtitles=["Survey-weighted employee shares in 500,000 MNT bands, with an open upper band",
                   "Held-out employee shares by wage band, 2025 Q4",
                   "Held-out employee shares by wage band, 2025 Q4",
                   "Held-out wage-band shares for monthly cash-paid employees, 2025 Q4"]
        selections=[["observed"],["observed","original"],["observed","extended"],models]
        ymax=np.ceil(100*bins[models].to_numpy().max()/10)*.1
        for i,items in enumerate(selections,1):
            fig=page(i,titles[i-1],subtitles[i-1],COVERAGE+" Bands include their upper endpoint.")
            ax=axis(fig)
            x=np.arange(len(bins))
            width={1:.67,2:.35,3:.245}[len(items)]
            for j,name in enumerate(items):
                pos=x+width*(j-(len(items)-1)/2)
                ax.bar(pos,bins[name],width=width*.91,color=PALETTE[name],label=LABELS[name],zorder=3)
                if i==1:
                    for xx,y in zip(pos,bins[name]):
                        ax.text(xx,y+.008,(f"{100*y:.2f}%" if 0<y<.001 else f"{100*y:.1f}%"),ha="center",va="bottom",fontsize=9.5)
            ax.set_xticks(x,bins.label_million_mnt,fontsize=10.5)
            ax.set(xlim=(-.65,len(bins)-.35),ylim=(0,ymax+.018),ylabel="Share of employees")
            ax.yaxis.set_major_locator(MultipleLocator(.1));ax.yaxis.set_major_formatter(PercentFormatter(1,0))
            money_axis(ax)
            if len(items)>1: legend(fig,ax)
            finish(fig,i,pages)
        fig=page(5,"How quickly do the wage distributions accumulate?","Employee earnings CDFs. The right panel enlarges the upper tail.")
        a=axis(fig,(.08,.217,.50,.48));b=axis(fig,(.675,.217,.29,.48))
        xx=np.r_[0,right.wage_mnt/1e6,10.]; yy=np.r_[0.,right.weighted_ecdf,1.]
        for ax in [a,b]:
            ax.step(xx,yy,where="post",lw=2.1,color=PALETTE["observed"],label=LABELS["observed"])
            for n in models[1:]:
                ax.plot(cdf.wage_mnt/1e6,cdf[n],DASH[n],lw=2.25,color=PALETTE[n],label=LABELS[n])
            ax.yaxis.set_major_formatter(PercentFormatter(1,0));money_axis(ax)
        a.set(xlim=(0,5),ylim=(0,1.015),ylabel="Share earning this amount or less")
        b.set(xlim=(3,10),ylim=(.8,1.005)); b.yaxis.set_major_locator(MultipleLocator(.05))
        a.set_title("Main wage range",loc="left",fontsize=12.5);b.set_title("Upper tail",loc="left",fontsize=12.5)
        legend(fig,a)
        finish(fig,5,pages)
        fig=page(6,"Which percentiles do the models miss?","Reported and equilibrium monthly pay from P1 to P99, 2025 Q4")
        ax=axis(fig)
        plot_ranks=np.r_[.01,right.loc[right.weighted_ecdf.between(.01,.99,inclusive="neither"),"weighted_ecdf"],.99]
        plot_wages=right.wage_mnt.to_numpy()[np.searchsorted(right.weighted_ecdf,plot_ranks)]
        ax.step(plot_ranks*100,plot_wages/1e6,
                where="pre",lw=2.15,color=PALETTE["observed"],label=LABELS["observed"])
        for n in models[1:]:
            shown=quant["rank"].between(.01,.99)
            ax.plot(quant.loc[shown,"rank"]*100,quant.loc[shown,n+"_mnt"]/1e6,DASH[n],lw=2.4,color=PALETTE[n],label=LABELS[n])
        for n in models:
            value=pf.loc[n,'p99_mnt']/1e6
            ax.scatter(99,value,s=30,color=PALETTE[n],zorder=4)
            ax.text(100.1,value,f"{value:.2f}",color=PALETTE[n],fontsize=11,va="center")
        ax.set(xlim=(1,106),ylim=(0,5.55),xlabel="Employee wage percentile",ylabel="Monthly pay (million MNT)")
        ax.set_xticks([1,10,25,50,75,90,99]);legend(fig,ax)
        finish(fig,6,pages)
        fig=page(7,"How much of the wage bill goes to lower-paid workers?","Lorenz curves and Gini coefficients for the same employee distributions")
        a=axis(fig,(.08,.215,.49,.48));b=axis(fig,(.74,.255,.22,.36))
        for n in models: a.plot(lor.population_share,lor[n],DASH[n],lw=2.25,color=PALETTE[n],label=LABELS[n])
        a.plot([0,1],[0,1],":",color="#788995",linewidth=1.4,label="Equality")
        a.set(xlim=(0,1),ylim=(0,1),xlabel="Cumulative employee share",ylabel="Cumulative wage share")
        a.xaxis.set_major_formatter(PercentFormatter(1,0));a.yaxis.set_major_formatter(PercentFormatter(1,0))
        b.grid(False); b.spines["bottom"].set_visible(False);b.set_xticks([])
        y=np.arange(3)
        b.barh(y,pf.loc[models,"gini"],color=[PALETTE[n] for n in models],height=.50)
        b.set_yticks(y,[LABELS[n] for n in models],fontsize=11);b.invert_yaxis();b.set_xlim(0,.29)
        for j,n in enumerate(models):
            v=pf.loc[n,"gini"];b.text(v+.007,j,f"{v:.3f}",va="center",fontsize=12)
        b.set_title("Gini coefficient",loc="left",fontsize=13);legend(fig,a)
        finish(fig,7,pages)
        fig=page(8,"Wider employer productivity gaps raise upper wages",
                 "Sector productivity scales vary together. Each sector’s reservation wage adjusts in equilibrium.",
                 "Scenario holds minimum productivity, outside values, contact and destruction rates, discounting and sector shares fixed.")
        ax=axis(fig)
        colors=["#6A7887","#779ABE",PALETTE["extended"],"#754888"]
        styles=[":","--","-","-."]
        for v,color,ls in zip([0,.5,1,1.5],colors,styles):
            ax.plot(sens["rank"]*100,sens[f"d_times_{v:g}_mnt"]/1e6,ls,color=color,lw=2.6 if v==1 else 2.0,
                    label=("Fitted scales" if v==1 else f"{v:g} × fitted scales"))
        ax.set(xlim=(1,99),ylim=(0,np.ceil(sens.loc[sens['rank'].le(.99),"d_times_1.5_mnt"].max()/1e6)),
               xlabel="Employee wage percentile",ylabel="Monthly pay (million MNT)")
        ax.set_xticks([1,10,25,50,75,90,99]);legend(fig,ax);finish(fig,8,pages)


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path,required=True)
    draw(ap.parse_args().out)
