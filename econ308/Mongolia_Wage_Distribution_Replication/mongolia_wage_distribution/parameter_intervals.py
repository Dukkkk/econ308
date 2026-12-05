"""Survey geographic PSU bootstrap of both fitted primary models. No scenario restrictions enter."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from estimate import fit_model
from survey import DECILES,ECDF,read_sample,tenure_fit


def parameters(training):
    values={}
    for sectoral,model_name in [(False,'original'),(True,'extended')]:
        delta,k,_=tenure_fit(training,sectoral=sectoral)
        for key,val in [('delta',delta),('k',k),('lambda1',delta*k)]:values[(model_name,'all',key)]=val
        groups=training.groupby('sector') if sectoral else [('all',training)]
        for group,g in groups:
            label=['other','mining'][int(group)] if sectoral else 'all'
            target=ECDF(g.wage,g.wt).quantile(DECILES)
            model=fit_model(DECILES,'heterogeneous' if sectoral else 'homogeneous',cuts=target,fixed_k=k).model
            p0,d=model.productivity()
            vals={'share':g.wt.sum()/training.wt.sum(),'R':model.floor,'p0':p0,'d':d,'H':model.homogeneous_spread,'D':model.dispersion_spread,'upper':model.quantile(1.)}
            for key,val in vals.items():values[(model_name,label,key)]=val
    return values


def main(path,out,reps):
    raw,sample,_=read_sample(path);df=sample[sample.quarter.lt(4)]; estimates=parameters(df)
    psus=raw[['axcaimagcode','psu']].drop_duplicates();assert not psus.psu.duplicated().any()
    strata=[g.psu.to_numpy() for _,g in psus.groupby('axcaimagcode')]; num=int(raw.psu.max())+1
    rng=np.random.default_rng(271828); rr=[]
    for _ in range(reps):
        draws=np.concatenate([rng.choice(s,len(s),replace=True) for s in strata]);mult=np.bincount(draws,minlength=num)[df.psu]
        subset=df[mult>0].copy();subset['wt']*=mult[mult>0];rr.append(parameters(subset))
    rows=[]
    for (mod,sec,param),val in estimates.items():
        values=[x[(mod,sec,param)] for x in rr]
        unit='per month' if param in ('lambda1','delta') else ('fraction' if param=='share' else 'ratio' if param=='k' else 'million MNT per month')
        fixed=mod=='original' and param in ('share','d','D')
        lower,upper=np.quantile(values,[.025,.975])
        rows.append(dict(model=mod,sector=sec,parameter=param,point=val,p025=lower,p975=upper,unit=unit,replicates=reps,imposed=fixed))
    out.mkdir(parents=True,exist_ok=True);pd.DataFrame(rows).to_csv(out/'bootstrap_parameter_intervals.csv',index=False)
    print(f'Bootstrapped both markets from {len(strata)} strata, {reps} paired geographic resamples.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--lfs',type=Path,required=True);ap.add_argument('--out',type=Path,default=Path('distribution_results/tables'));ap.add_argument('--replicates',type=int,default=399);args=ap.parse_args();main(args.lfs,args.out,args.replicates)
