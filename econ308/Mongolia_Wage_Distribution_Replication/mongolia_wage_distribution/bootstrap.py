"""Pairs of waves stay together when PSU weights are resampled within aimag."""
import numpy as np
import pandas as pd
from survey import ECDF, fit_wages, score


def run_bootstrap(raw, sample, out, repetitions=399, seed=271828):
    rng = np.random.default_rng(seed)
    psus = raw[['axcaimagcode','psu']].drop_duplicates()
    if psus.psu.duplicated().any():
        raise ValueError('PSU numbers must be nationally unique in this file')
    strata = [v.psu.to_numpy() for _,v in psus.groupby('axcaimagcode')]
    npsu = int(psus.psu.max()+1)
    rows=[]
    for rep in range(repetitions):
        drawn = np.concatenate([rng.choice(v,len(v),replace=True) for v in strata])
        mult = np.bincount(drawn,minlength=npsu)[sample.psu]
        s = sample.loc[mult>0].copy()
        s['wt'] *= mult[mult>0]
        tr, te = s[s.quarter.lt(4)],s[s.quarter.eq(4)]
        models,par = fit_wages(tr,resolution=1025)
        p=par[par.model.eq('Sector heterogeneous')].reset_index(drop=True)
        emp=ECDF(te.wage,te.wt)
        losses={name:score(m,emp,n_grid=2048)['W1'] for name,m in models.items()}
        r=dict(rep=rep,delta=p.delta[0],k=p.k[0],lambda1=p.lambda1[0],
               W1_extension=losses['Sector heterogeneous'],
               W1_gain_over_baseline=losses['Pooled homogeneous']-losses['Sector heterogeneous'],
               W1_extra_vs_persistence=losses['Sector heterogeneous']-losses['Empirical persistence'])
        for j,label in enumerate(['nonmining','mining']):
            for field in ['R','p0','d','upper']:
                r[f'{field}_{label}']=p.loc[j,field]
        rows.append(r)
    df=pd.DataFrame(rows)
    df.to_csv(out/'cluster_replicates.csv',index=False)
    df.drop(columns='rep').quantile([.025,.5,.975]).rename_axis('percentile').to_csv(out/'cluster_intervals.csv')


def panel_intervals(raw, sample, parameters, out, seed=271828):
    """Paired cluster uncertainty for entry evidence and the conditional bound."""
    from numpy.polynomial.legendre import leggauss
    from survey import panel_diagnostics
    from experiments import from_primitives
    from model import worker_rank
    params=parameters.loc[parameters.model.eq('Sector heterogeneous')].iloc[0]
    c=panel_diagnostics(raw,sample[sample.quarter.lt(4)],params,contributions=True)
    strata=[x.psu.to_numpy() for _,x in raw[['axcaimagcode','psu']].drop_duplicates().groupby('axcaimagcode')]
    rng=np.random.default_rng(seed)
    t,quadw=leggauss(80);t=(1+t)/2;quadw=quadw/2;r=np.log1p(.04)/12
    records=[]
    for rep in pd.read_csv(out/'cluster_replicates.csv').itertuples():
        drawn=np.concatenate([rng.choice(x,len(x),replace=True) for x in strata])
        sums=c.loc[drawn].sum()
        p=sums.seek_entry/sums.seek_den
        lo=-np.log1p(-p)/3
        up=[]
        for label in ('nonmining','mining'):
            R=getattr(rep,'R_'+label);p0=getattr(rep,'p0_'+label);d=getattr(rep,'d_'+label)
            m=from_primitives(rep.k,R,p0,d)
            I=quadw @ ((m.quantile(worker_rank(t,rep.k))-R)*(r+rep.delta)/(r+rep.delta+rep.lambda1*(1-t))**2)
            up.append(rep.lambda1+R/I)
        records.append(dict(entry_share=p,exit_proxy=sums.exit_num/sums.exit_den,entry_lower=lo,
                            model_upper=min(up),lower_minus_upper=lo-min(up)))
    pd.DataFrame(records).quantile([.025,.5,.975]).rename_axis('percentile').to_csv(out/'panel_intervals.csv')
