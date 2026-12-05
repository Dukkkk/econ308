"""Payroll benchmark, tail sensitivity, numerical closure, and independent simulations."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import quad
from scipy.optimize import brentq
from estimate import fit_model, fit_atom, probabilities
from model import CUTS, SearchModel, worker_rank, dispersion_top
from survey import DECILES, ECDF, Mixture, score


def payroll_files(data,out):
    frame=pd.read_csv(data)
    y=frame.iloc[:,2:10].to_numpy()
    probs=y/y.sum(1)[:,None]
    ranks=np.cumsum(probs[1])[:-1]
    models={}
    parameters=[]
    for fam in ['homogeneous','heterogeneous','lognormal']:
        for atom in [False,True]:
            result=fit_atom(ranks,fam) if atom else fit_model(ranks,fam)
            label=fam+(' + bracket mass' if atom else '')
            models[label]=result.model
            p=dict(family=label,rms_million=result.mse**.5,**vars(result.model))
            if isinstance(result.model,SearchModel):
                p['p0'],p['d']=result.model.productivity()
            parameters.append(p)
    pd.DataFrame(parameters).to_csv(out/'payroll_parameters.csv',index=False)
    profile=[]
    for k in [0,.05,.25,.5,1,2,2.43517,4,8,25,100]:
        fit=fit_model(ranks,'heterogeneous',fixed_k=k)
        p0,d=fit.model.productivity()
        profile.append(dict(k=k,rms=fit.mse**.5,R=fit.model.floor,p0=p0,d=d))
    pd.DataFrame(profile).to_csv(out/'payroll_profile.csv',index=False)
    bins,loss=[],[]
    for i,row in frame.iterrows():
        obs=probs[i]
        for label,model in list(models.items())+[('Q2 persistence',None)]:
            pred=probabilities(model) if model is not None else probs[1]
            for j,(p,h) in enumerate(zip(obs,pred)):
                bins.append(dict(quarter=row.period,model=label,bin=j+1,observed=p,predicted=h,observed_thousands=y[i,j]))
            loss.append(dict(quarter=row.period,model=label,TV=.5*abs(obs-pred).sum(),
                             max_CDF=np.max(abs(np.cumsum(obs-pred))),predicted_mean=model.mean() if model else frame.mean_million_mnt[1],
                             observed_mean=row.mean_million_mnt, predicted_median=model.quantile(.5) if model else frame.median_million_mnt[1],
                             observed_median=row.median_million_mnt))
    pd.DataFrame(bins).to_csv(out/'payroll_bins.csv',index=False)
    pd.DataFrame(loss).to_csv(out/'payroll_scores.csv',index=False)
    return models


def tail_files(train,hold,models,par,out):
    k=par.loc[par.model.eq('Sector heterogeneous'),'k'].iloc[0]
    emp=ECDF(hold.wage,hold.wt)
    rows=[]
    for use95 in [False,True]:
        ranks=np.r_[DECILES,.95] if use95 else DECILES
        for xi in [0,.25,.49,.5,.75,.9,.95,.99]:
            ms=[];shares=[]; loss=0.
            for _,g in train.groupby('sector'):
                share=g.wt.sum()/train.wt.sum()
                fit=fit_model(ranks,'heterogeneous',cuts=ECDF(g.wage,g.wt).quantile(ranks),fixed_k=k,xi=xi)
                shares.append(share);ms.append(fit.model);loss+=share*fit.mse
            mix=Mixture(ms,shares)
            rows.append(dict(include_P95=use95,xi=xi,train_rms=loss**.5,upper=mix.knots[-1],**score(mix,emp)))
    pd.DataFrame(rows).to_csv(out/'survey_tail_sensitivity.csv',index=False)
    # A generous observation check: round all predictions to 100,000 MNT.
    # Reported survey pay has mixed rounding, so this is solely a sensitivity.
    model=models['Sector heterogeneous']
    u=(np.arange(100000)+.5)/100000
    rounded=ECDF(np.floor(model.quantile(u)*10+.5)/10,np.ones_like(u))
    pd.DataFrame([score(rounded,emp)]).to_csv(out/'survey_rounded_check.csv',index=False)


def from_primitives(k,R,p0,d):
    return SearchModel(k,R,(p0-R)*(-np.expm1(-2*np.log1p(k))),d*dispersion_top(k,0))


def option_integral(model,delta,l1,r):
    def f(t):
        s=worker_rank(t,model.k)
        return ((model.quantile(s)-model.floor)*(r+delta)/
                (r+delta+l1*(1-t))**2)
    return quad(f,0,1,epsabs=1e-9)[0]


def dynamic_sim(models,shares,delta,l1,l0,rng,n=120000,months=1200):
    """Exact CTMC terminal draws by uniformization, starting all unemployed."""
    sector=rng.choice(len(shares),size=n,p=shares)
    rate=max(l0,delta+l1)
    steps=rng.poisson(rate*months,n)
    rank=np.full(n,-1.0)
    hires=separations=moves=0
    for j in range(steps.max()):
        idx=np.flatnonzero(steps>j)
        e=rank[idx]>=0
        u=rng.random(len(idx))
        hired=idx[~e & (u<l0/rate)]
        separated=idx[e & (u<delta/rate)]
        offered=idx[e & (u>=delta/rate) & (u<(delta+l1)/rate)]
        rival=rng.random(len(offered))
        moves+=int(np.sum(rival>rank[offered]))
        rank[offered]=np.maximum(rival,rank[offered])
        rank[hired]=rng.random(len(hired))
        rank[separated]=-1
        hires+=len(hired);separations+=len(separated)
    paid=rank>=0
    wages=np.empty(paid.sum())
    for i,m in enumerate(models):
        choose=sector[paid]==i
        wages[choose]=m.quantile(worker_rank(rank[paid][choose],m.k))
    return wages,dict(n=n,months=months,hires=hires,job_losses=separations,job_to_job=moves,
                      u_observed=1-paid.mean(),u_theory=delta/(delta+l0))


def simulate_and_close(models,par,hold,out):
    m=models['Sector heterogeneous']; param=par.loc[par.model.eq('Sector heterogeneous')].iloc[0]
    delta,l1=param.delta,param.lambda1
    r=np.log1p(.04)/12
    I=[option_integral(j,delta,l1,r) for j in m.models]
    bounds=[l1+j.floor/v for j,v in zip(m.models,I)]
    l0=(l1+min(bounds))/2
    z=[j.floor-(l0-l1)*v for j,v in zip(m.models,I)]
    rows=[]
    for factor in [.5,1.,1.5]:
        current_l1=l1*factor;k=current_l1/delta
        ms=[]
        for j,outside in zip(m.models,z):
            p0,d=j.productivity()
            def residual(R):
                test=from_primitives(k,R,p0,d)
                return R-outside-(l0-current_l1)*option_integral(test,delta,current_l1,r)
            R=brentq(residual,0,p0)
            ms.append(from_primitives(k,R,p0,d))
        mix=Mixture(ms,m.shares)
        rows.append(dict(l1_multiplier=factor,l0_scenario=l0,l1=current_l1,r=r,upper_l0=min(bounds),
                         z_nonmining=z[0],z_mining=z[1],R_nonmining=ms[0].floor,R_mining=ms[1].floor,
                         mean=mix.mean(),p50=mix.quantile(.5),p90=mix.quantile(.9),u=delta/(delta+l0)))
    pd.DataFrame(rows).to_csv(out/'conditional_scenarios.csv',index=False)
    rng=np.random.default_rng(314159)
    n=200000
    g=rng.choice(len(m.models),n,p=m.shares)
    u=rng.random(n)
    w=np.empty(n)
    for i,j in enumerate(m.models):
        w[g==i]=j.quantile(u[g==i])
    # This export consists entirely of model draws independent of all survey respondents.
    pd.DataFrame(dict(synthetic_id=np.arange(1,n+1),mining=g,worker_rank=u,
                      pay_million_mnt=w)).to_csv(out/'simulated_wages.csv.gz',index=False,
                      float_format='%.8f',compression={'method':'gzip','mtime':0})
    dynamic,diagnostic=dynamic_sim(m.models,m.shares,delta,l1,l0,rng)
    points=np.array([.10,.25,.50,.75,.90,.95,.99])
    observed=ECDF(hold.wage,hold.wt)
    pd.DataFrame(dict(rank=points,observed=observed.quantile(points),
                 equilibrium=m.quantile(points),simulated_static=np.quantile(w,points),
                 simulated_dynamic=np.quantile(dynamic,points))).to_csv(out/'simulation_quantiles.csv',index=False)
    money=np.arange(0.,10.001,.05)
    out_cdf=pd.DataFrame(dict(wage_million=money,observed_Q4=observed.cdf(money),equilibrium=m.cdf(money),
               baseline=models['Pooled homogeneous'].cdf(money),lognormal=models['Lognormal'].cdf(money),
               simulated=np.searchsorted(np.sort(w),money,side='right')/n))
    out_cdf.to_csv(out/'cdf_comparison.csv',index=False)
    diagnostic.update(n_static=n,static_mean=w.mean(),dynamic_mean=dynamic.mean(),analytic_mean=m.mean(),
                      dynamic_employed=len(dynamic),max_static_grid_CDF_error=max(abs(out_cdf.simulated-out_cdf.equilibrium)))
    pd.DataFrame([diagnostic]).to_csv(out/'simulation_check.csv',index=False)


def tenure_diagnostics(train,hold,par,out):
    from survey import log_age_mass
    from scipy.optimize import minimize
    p=par.loc[par.model.eq('Sector heterogeneous')].iloc[0]
    rows=[]
    for name,g in [('training',train),('Q4',hold)]:
        temp=g.copy()
        for sec,x in temp.groupby('sector'):
            tr=train[train.sector.eq(sec)]
            temp.loc[x.index,'rank']=ECDF(tr.wage,tr.wt).midrank(x.wage)
        temp=temp[temp.tenure.ge(0)].copy()
        temp['fifth']=np.minimum(4,(5*temp['rank']).astype(int))
        for grp,x in [('all',temp),*temp.groupby('fifth')]:
            avg=lambda v:np.average(v,weights=x.wt)
            h=p.delta*(1+p.k)/(1+p.k*x['rank'].to_numpy())
            row=dict(period=name,rank_fifth=grp,n=len(x),observed_age_mean=avg(x.tenure),predicted_age_mean=avg(1/h))
            for cutoff in [12,60,120]:
                row[f'observed_ge_{cutoff}']=avg(x.tenure>=cutoff)
                row[f'predicted_ge_{cutoff}']=avg(np.exp(-h*(cutoff-1))*(-np.expm1(-h))/h)
            rows.append(row)
    pd.DataFrame(rows).to_csv(out/'survey_tenure_fit.csv',index=False)
    # Allow destruction rates to vary across age bands, with additional cell ranks in a second run.
    a=train.copy(); a['age_band']=((a.a05.astype(int)-25)//10).astype(int)
    a['degree']=a.a28.ge(7)
    rows=[]
    for lab,keys in [('sector rank',['sector']),('sector, age, education rank',['sector','age_band','degree'])]:
        for _,g in a.groupby(keys):
            a.loc[g.index,'rank']=ECDF(g.wage,g.wt).midrank(g.wage)
        x=a[a.tenure.ge(0)]
        def fun(z):
            k=np.expm1(z[3])
            h=np.exp(z[:3])[x.age_band]*(1+k)/(1+k*x['rank'].to_numpy())
            return -np.average(log_age_mass(h,x.tenure.to_numpy()),weights=x.wt)
        o=minimize(fun,np.r_[np.repeat(np.log(.01),3),np.log(1.5)],method='L-BFGS-B',bounds=[(-11,0)]*3+[(0,np.log(501))],
                   options={'ftol':1e-14,'gtol':1e-7})
        if not o.success: raise RuntimeError(o.message)
        rows.append(dict(ranks=lab,k=np.expm1(o.x[3]),**{f'delta_{25+j*10}':np.exp(o.x[j]) for j in range(3)}))
    pd.DataFrame(rows).to_csv(out/'survey_age_controls.csv',index=False)
