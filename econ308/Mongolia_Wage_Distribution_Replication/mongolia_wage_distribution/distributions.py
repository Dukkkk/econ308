"""Replicate wage distributions from the original 2025 Mongolia study.

Inputs require the restricted 2025 Stata file. Exports are weighted aggregates
or explicitly synthetic workers. Internal wage units follow the original code
(millions of MNT). Every monetary column in the new outputs states its unit.
"""
import argparse
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq

from experiments import from_primitives, option_integral
from model import bases
from survey import DECILES, ECDF, Mixture, fit_wages, log_age_mass, read_sample, score, tenure_fit

MNT = 1_000_000
TARGETS = {"original": "Pooled homogeneous", "extended": "Sector heterogeneous"}
CUTS = np.arange(0.5, 5.01, 0.5)  # right-inclusive bounds, overflow is >5 million
REPORTED = np.array([.01, .05, .10, .25, .50, .75, .90, .95, .99])
SCALES = (0.0, 0.5, 1.0, 1.5)
SURVEY_HASH = "149a10b405224589158080c63e926a405786e8b0e4c98d955e9a66687da33c72"


def wage_brackets(dist):
    return np.diff(np.r_[0., dist.cdf(CUTS), 1.])


class QuantileIntegral:
    """Integrate step empirical or piecewise-linear model quantiles by segments."""
    def __init__(self, dist):
        if isinstance(dist, ECDF):
            left = np.r_[0., dist.right[:-1]]
            right = dist.right
            low = high = dist.x
        else:
            left, right = dist.probs[:-1], dist.probs[1:]
            low, high = dist.knots[:-1], dist.knots[1:]
        used = right > left
        self.left, self.right = left[used], right[used]
        self.low, self.high = low[used], high[used]
        width = self.right - self.left
        avg = (self.low + self.high) / 2
        self.cum_income = np.r_[0., np.cumsum(width * avg)]
        self.mean = self.cum_income[-1]
        second = width @ ((self.low**2 + self.low*self.high + self.high**2) / 3)
        self.sd = np.sqrt(max(0., second-self.mean**2))
        rank_income = width @ (self.left*avg + width*(self.low/6+self.high/3))
        self.gini = 2*rank_income/self.mean-1

    def lorenz(self, population_share):
        p = np.asarray(population_share)
        i = np.clip(np.searchsorted(self.right, p), 0, len(self.right)-1)
        span = p-self.left[i]
        rise = (self.high[i]-self.low[i]) / (self.right[i]-self.left[i])
        income = self.cum_income[i] + span*(self.low[i]+span*rise/2)
        return income/self.mean


def quantile_losses(model, empirical):
    """Exact on the numerical mixture representation and all empirical jumps."""
    if isinstance(model, ECDF):
        knots = np.union1d(np.r_[0., model.right], empirical.right)
        mid = (knots[:-1]+knots[1:])/2
        a = b = model.quantile(mid)-empirical.quantile(mid)
    else:
        knots = np.union1d(np.r_[0., empirical.right], model.probs)
        target = empirical.quantile((knots[:-1]+knots[1:])/2)
        a, b = model.quantile(knots[:-1])-target, model.quantile(knots[1:])-target
    widths = np.diff(knots)
    area = (abs(a)+abs(b))/2
    cross = a*b < 0
    area[cross] = (a[cross]**2+b[cross]**2)/(2*(abs(a[cross])+abs(b[cross])))
    return widths @ area, np.sqrt(widths @ ((a*a+a*b+b*b)/3))


def performance(model, empirical):
    q = model.quantile(REPORTED)
    shape = QuantileIntegral(model)
    w1, rmse = quantile_losses(model, empirical)
    ranks = np.arange(1, 100)/100
    errors = wage_brackets(model)-wage_brackets(empirical)
    paper = score(model, empirical)
    return {
        "mean_mnt":shape.mean*MNT,"sd_mnt":shape.sd*MNT,"gini":shape.gini,
        **{f"p{r:02d}_mnt":v*MNT for r,v in zip(np.rint(100*REPORTED).astype(int),q)},
        "p90_p10":q[6]/q[2],"p90_p50":q[6]/q[4],"p50_p10":q[4]/q[2],
        "ks":paper["KS"],"w1_paper_8192_mnt":paper["W1"]*MNT,"w1_integrated_mnt":w1*MNT,
        "quantile_rmse_full_mnt":rmse*MNT,
        "quantile_rmse_p01_to_p99_mnt":np.sqrt(np.mean((model.quantile(ranks)-empirical.quantile(ranks))**2))*MNT,
        "bracket_tv":np.sum(abs(errors))/2,"bracket_max_abs_error":np.max(abs(errors)),
        "bracket_rmse":np.sqrt(np.mean(errors**2))
    }


def parameter_audit(train, fits, par, dest):
    durations, moments, closures, experiments = [], [], [], []
    r = np.log1p(.04)/12
    varying = {}
    for short,label in TARGETS.items():
        mix = fits[label]
        rows = par[par.model.eq(label)].reset_index(drop=True)
        delta,k,ranks = tenure_fit(train,sectoral=(short=="extended"))
        valid = np.isfinite(train.tenure) & train.tenure.ge(0)
        age,wt = train.loc[valid,"tenure"].to_numpy(), train.loc[valid,"wt"].to_numpy()
        for stage,dd,kk in [("initial",.01,1.),("fitted",delta,k)]:
            hazard = dd*(1+kk)/(1+kk*ranks[valid])
            durations.append(dict(model=short,stage=stage,n=len(age),delta=dd,k=kk,
                                  lambda1=dd*kk,nll=-np.average(log_age_mass(hazard,age),weights=wt)))
        l1 = delta*k
        integrals = [option_integral(m,delta,l1,r) for m in mix.models]
        upper = min(l1+m.floor/I for m,I in zip(mix.models,integrals))
        l0 = (l1+upper)/2
        new_models = {scale:[] for scale in SCALES}
        for n,(m,I) in enumerate(zip(mix.models,integrals)):
            sector = "all" if short=="original" else ("other" if n==0 else "mining")
            group = train if short=="original" else train[train.sector.eq(n)]
            targets = ECDF(group.wage,group.wt).quantile(DECILES)
            h,b = bases(DECILES,k)
            pred = m.quantile(DECILES)
            for s,obs,fitted,bh,bd in zip(DECILES,targets,pred,h,b):
                moments.append(dict(model=short,sector=sector,rank=s,observed_mnt=obs*MNT,
                                    fitted_mnt=fitted*MNT,residual_mnt=(fitted-obs)*MNT,
                                    homogeneous_basis=bh,heterogeneity_basis=bd))
            z = m.floor-(l0-l1)*I
            p0,d = m.productivity()
            closures.append(dict(model=short,sector=sector,n_wage=len(group),
                                 wt_sum=group.wt.sum(),share=mix.shares[n],k=k,delta=delta,lambda1=l1,
                                 r_per_month=r,I_million_mnt=I,lower_lambda0=l1,upper_lambda0=upper,
                                 scenario_lambda0=l0,scenario_z_mnt=z*MNT,
                                 scenario_u=delta/(delta+l0),R_mnt=m.floor*MNT,p0_mnt=p0*MNT,
                                 d_mnt=d*MNT,H_mnt=m.homogeneous_spread*MNT,
                                 D_mnt=m.dispersion_spread*MNT,upper_wage_mnt=m.quantile(1.)*MNT,
                                 mean_mnt=m.mean()*MNT,wage_decile_sse_mnt2=np.sum(((pred-targets)*MNT)**2),
                                 design_rank=np.linalg.matrix_rank(np.column_stack([np.ones(9),h] if short=="original" else [np.ones(9),h,b]))))
            if short=="extended":
                for scale in SCALES:
                    def residual(R):
                        trial=from_primitives(k,R,p0,d*scale)
                        return R-z-(l0-l1)*option_integral(trial,delta,l1,r)
                    R=brentq(residual,0,p0)
                    trial=from_primitives(k,R,p0,d*scale)
                    new_models[scale].append(trial)
                    experiments.append(dict(scale=scale,sector=sector,R_mnt=R*MNT,
                                            p0_mnt=p0*MNT,d_mnt=d*scale*MNT,upper_mnt=trial.quantile(1.)*MNT,
                                            z_mnt=z*MNT,r=r,lambda0=l0,delta=delta,lambda1=l1,
                                            residual_mnt=residual(R)*MNT))
        if short=="extended":
            varying={scale:Mixture(comps,mix.shares) for scale,comps in new_models.items()}
            np.testing.assert_allclose(varying[1.].quantile(DECILES),mix.quantile(DECILES),rtol=1e-9)
    for name,records in [("wage_estimation_moments",moments),("tenure_objectives",durations),
                         ("parameter_audit",closures),("sensitivity_primitives",experiments)]:
        pd.DataFrame(records).to_csv(dest/(name+".csv"),index=False)
    return varying


def run(path, root):
    dest = root/"tables"
    dest.mkdir(parents=True,exist_ok=True)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != SURVEY_HASH:
        print("Input hash differs from the study extract. Measure comparability before interpreting results.")
    raw,sample,flow = read_sample(path)
    assert sample.e03c.notna().all()
    train = sample[sample.quarter.lt(4)]
    test = sample[sample.quarter.eq(4)]
    fits,par = fit_wages(train)
    chosen = {short:fits[label] for short,label in TARGETS.items()}
    varying = parameter_audit(train,fits,par,dest)
    flow.to_csv(dest/"sample_flow.csv",index=False)
    wmean = lambda x,w:np.average(x,weights=w)
    obs = ECDF(test.wage,test.wt)
    curves = {"observed":obs,**chosen}
    meta = dict(sha256=digest,raw_rows=len(raw),train_n=len(train),test_n=len(test),
                train_weight=train.wt.sum(),q4_weight=test.wt.sum(),n_train_tenure=train.tenure.ge(0).sum(),
                n_q4_tenure=test.tenure.ge(0).sum(),q4_min_mnt=obs.x[0]*MNT,q4_max_mnt=obs.x[-1]*MNT,
                n_distinct_q4_wages=len(obs.x),q4_mass_2million=obs.mass[obs.x==2.].sum(),
                q4_multiple_100k=wmean(test.f02.mod(100).eq(0),test.wt))
    pd.DataFrame([meta]).to_csv(dest/"provenance.csv",index=False)
    pd.DataFrame({"wage_mnt":obs.x*MNT,"weighted_mass":obs.mass,"weighted_ecdf":obs.right}).to_csv(dest/"empirical_q4_ecdf.csv",index=False)
    samples = {"training":train,"q4":test,"q4_new_psu":test[~test.psu.isin(raw.loc[raw.quarter.lt(4),"psu"])]}
    perf = []
    for period,g in samples.items():
        empirical=ECDF(g.wage,g.wt)
        for lab,model in {"observed":empirical,**chosen}.items():
            perf.append(dict(period=period,model=lab,n_empirical=len(g),**performance(model,empirical)))
    pd.DataFrame(perf).to_csv(dest/"performance.csv",index=False)
    sector_checks = []
    for j, name in enumerate(["other","mining"]):
        g=test[test.sector.eq(j)]
        e=ECDF(g.wage,g.wt)
        comp=chosen["extended"].models[j]
        component=Mixture([comp],[1.])
        low, high=g.wage.lt(comp.floor),g.wage.gt(comp.quantile(1.))
        sector_checks.append(dict(sector=name,n=len(g),weighted_share=g.wt.sum()/test.wt.sum(),
                                  outside_count=(low|high).sum(),share_below=wmean(low,g.wt),share_above=wmean(high,g.wt),
                                  observed_mean_mnt=e.mean()*MNT,observed_p99_mnt=e.quantile(.99)*MNT,
                                  fitted_p99_mnt=comp.quantile(.99)*MNT,**performance(component,e)))
    pd.DataFrame(sector_checks).to_csv(dest/"sector_validation.csv",index=False)
    labels=[f"{a:g}–{b:g}" for a,b in zip(np.r_[0.,CUTS[:-1]],CUTS)]+[">5"]
    bins=pd.DataFrame({"label_million_mnt":labels,"lower_exclusive_mnt":np.r_[0.,CUTS]*MNT,
                       "upper_inclusive_mnt":np.r_[CUTS*MNT,np.inf]})
    for name,model in curves.items(): bins[name]=wage_brackets(model)
    counts=np.searchsorted(CUTS,test.wage,side="left")
    bins["q4_unweighted_n"]=np.bincount(counts,minlength=len(bins))
    assert np.allclose(bins[list(curves)].sum(),1.)
    assert bins.q4_unweighted_n.sum()==len(test)
    bins.to_csv(dest/"bracket_shares.csv",index=False)
    alternate=np.diff(np.r_[0.,obs.cdf(CUTS,side="left"),1.])
    alt=[]
    for name,model in chosen.items():
        model_mass=wage_brackets(model)
        for convention,emp_mass in [("upper inclusive",bins.observed.to_numpy()),("lower inclusive",alternate)]:
            alt.append(dict(model=name,convention=convention,
                            bracket_tv=np.sum(abs(model_mass-emp_mass))/2,
                            max_abs_error=np.max(abs(model_mass-emp_mass))))
    pd.DataFrame(alt).to_csv(dest/"bracket_boundary_sensitivity.csv",index=False)
    grid=np.unique(np.r_[np.linspace(0,np.ceil(obs.x[-1]),1001),obs.x])
    cdf=pd.DataFrame({"wage_mnt":grid*MNT})
    for name,m in curves.items(): cdf[name]=m.cdf(grid)
    cdf.to_csv(dest/"cdf.csv",index=False)
    ranks=np.arange(1,1000)/1000
    quant=pd.DataFrame({"rank":ranks})
    for name,m in curves.items(): quant[name+"_mnt"]=m.quantile(ranks)*MNT
    quant.to_csv(dest/"quantiles.csv",index=False)
    population=np.linspace(0,1,1001)
    income=pd.DataFrame({"population_share":population})
    for name,m in curves.items(): income[name]=QuantileIntegral(m).lorenz(population)
    np.testing.assert_allclose(income[list(curves)].iloc[-1],np.ones(len(curves)),atol=1e-11)
    income.to_csv(dest/"lorenz.csv",index=False)
    sens=[]
    for scale,m in varying.items():
        sens.append(dict(scale=scale,**performance(m,obs)))
    pd.DataFrame(sens).to_csv(dest/"sensitivity_scores.csv",index=False)
    sq=pd.DataFrame({"rank":ranks})
    for scale,m in varying.items(): sq[f"d_times_{scale:g}_mnt"]=m.quantile(ranks)*MNT
    sq.to_csv(dest/"sensitivity_quantiles.csv",index=False)
    # New Monte Carlo check for BOTH models with common uniforms. The analytic
    # score is independent of these draws. Exported rows are wholly synthetic.
    gen=np.random.default_rng(5302025)
    n=200000
    ranks=gen.uniform(size=n)
    mix=chosen["extended"]; sector=gen.choice(2,size=n,p=mix.shares)
    wage_orig=chosen["original"].models[0].quantile(ranks)
    wage_ext=np.empty(n)
    for j,model in enumerate(mix.models):
        sel=sector==j
        wage_ext[sel]=model.quantile(ranks[sel])
    pd.DataFrame({"synthetic_draw":np.arange(1,n+1),"employee_rank":ranks,
                  "synthetic_ext_sector":sector,"original_mnt":wage_orig*MNT,"extended_mnt":wage_ext*MNT}).to_csv(
                      root/"synthetic_comparison.csv.gz",index=False,float_format="%.8f",compression={"method":"gzip","mtime":0})
    sims=[]
    for lab,wage in [("original",wage_orig),("extended",wage_ext)]:
        model=chosen[lab]
        sample_cdf=np.searchsorted(np.sort(wage),grid,side="right")/n
        sims.append(dict(model=lab,n=n,seed=5302025,mean_mnt=wage.mean()*MNT,analytic_mean_mnt=model.mean()*MNT,
                         max_grid_cdf_error=np.max(abs(sample_cdf-model.cdf(grid))),
                         **{f"p{int(round(r*100))}_mnt":np.quantile(wage,r)*MNT for r in REPORTED}))
    pd.DataFrame(sims).to_csv(dest/"static_simulation_check.csv",index=False)
    print(f"Training {len(train):,}, Q4 {len(test):,}, tenure training {meta['n_train_tenure']:,}.")
    from distribution_figures import draw
    draw(root)


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lfs",required=True,type=Path)
    ap.add_argument("--out",type=Path,default=Path("distribution_results"))
    args=ap.parse_args()
    run(args.lfs,args.out)
