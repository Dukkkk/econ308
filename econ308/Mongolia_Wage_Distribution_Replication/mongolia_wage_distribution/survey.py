"""Analysis of the Mongolian-language 2025 NSO LFS Stata file.

Every returned table aggregates person-interviews. Money is in million MNT.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import ndtri
from estimate import fit_model
from model import Lognormal

DECILES = np.arange(1, 10) / 10
REPORTED_RANKS = np.array([.05, .10, .25, .50, .75, .90, .95, .99])


def read_sample(path):
    cols = 'year quarter month axcaimagcode psu ssu p01 a01b a03 a05 a28 e04 e19 e03c e27a e27b f01 f02 f03 weight_cal_y g01a b04 h01a h01b h10 h11'.split()
    d = pd.read_stata(path, columns=cols, convert_categoricals=False)
    if set(d.year.unique()) != {25}:
        raise ValueError('Expected the Mongolian 2025 file with year code 25')
    d['sector'] = (d.e03c // 100).between(5, 9).astype(int)
    d['wage'] = d.f02 / 1000.0  # f02 recorded in thousand MNT
    d['tenure'] = (2025 - d.e27a) * 12 + d.month - d.e27b
    d['wt'] = d.weight_cal_y
    keep = pd.Series(True, index=d.index)
    steps = [('All interviews', keep.copy()), ('Aged 25 to 54', d.a05.between(25, 54)),
             ('Ordinary paid employee', d.e04.eq(3)), ('Employer pays social insurance', d.e19.eq(1)),
             ('Last pay was cash', d.f01.eq(1)), ('Pay period was one month', d.f03.eq(5)),
             ('Positive reported pay and survey weight', d.wage.gt(0) & d.wt.gt(0))]
    audit = []
    for label, condition in steps:
        keep &= condition
        audit.append({'step':label, 'all':int(keep.sum()), 'Q1_Q3':int((keep & d.quarter.lt(4)).sum()),
                      'Q4':int((keep & d.quarter.eq(4)).sum())})
    d['eligible'] = keep
    return d, d.loc[keep].copy(), pd.DataFrame(audit)


class ECDF:
    """Inverse empirical CDF uses the first value whose weight attains p."""
    def __init__(self, values, weights):
        self.x, idx = np.unique(values, return_inverse=True)
        mass = np.bincount(idx, weights=weights)
        pos = mass > 0
        self.x = self.x[pos]
        self.mass = mass[pos] / mass.sum()
        self.right = np.cumsum(self.mass)
        self.right[-1] = 1.0

    def quantile(self, s):
        return self.x[np.searchsorted(self.right, s)]

    def cdf(self, x, side='right'):
        return np.r_[0.0, self.right][np.searchsorted(self.x, x, side)]

    def midrank(self, x):
        return (self.cdf(x) + self.cdf(x, 'left')) / 2

    def mean(self):
        return self.x @ self.mass


class Mixture:
    """CDF/quantile interpolation on each continuous component's rank grid."""
    def __init__(self, models, shares, resolution=8193):
        self.models, self.shares = models, np.asarray(shares)
        self.grid = np.unique(np.r_[np.linspace(0, 1, resolution), 1-np.geomspace(1e-14, 1e-3, 100)])
        self.wages = [m.quantile(self.grid) for m in models]
        self.knots = np.unique(np.concatenate(self.wages))
        self.probs = self.cdf(self.knots)

    def cdf(self, x):
        return sum(a * np.interp(x, w, self.grid, left=0, right=1)
                   for a, w in zip(self.shares, self.wages))

    def quantile(self, s):
        return np.interp(s, self.probs, self.knots)

    def mean(self):
        return sum(a * m.mean() for a, m in zip(self.shares, self.models))


def log_age_mass(h, age, cap=None):
    # Integrate over the unobserved interview day (uniform within month).
    # D=0 has probability 1-(1-exp(-h))/h. Use a series for tiny h.
    c = -np.expm1(-h)
    zero = np.where(h < 1e-4, h * (.5 - h / 6 + h**2 / 24), 1 - c / h)
    out = np.where(age == 0, np.log(zero), 2 * np.log(c) - np.log(h) - h * (age - 1))
    if cap is not None:
        out = np.where(age >= cap, np.log(c / h) - h * (cap - 1), out)
    return out


def tenure_fit(sample, sectoral=True, cap=None):
    x = sample.reset_index(drop=True)
    ranks = np.zeros(len(x))
    for _, g in x.groupby('sector' if sectoral else np.zeros(len(x))):
        ranks[g.index] = ECDF(g.wage, g.wt).midrank(g.wage)
    valid = x.tenure.ge(0).to_numpy() & np.isfinite(x.tenure.to_numpy())
    weights = x.wt.to_numpy()[valid].copy()
    weights /= weights.sum()
    s, age = ranks[valid], x.tenure.to_numpy()[valid]
    def nll(par):
        delta, k = np.exp(par[0]), np.expm1(par[1])
        h = delta * (1 + k) / (1 + k * s)
        return -np.dot(weights, log_age_mass(h, age, cap))
    fit = minimize(nll, [np.log(.01), np.log(2)], method='L-BFGS-B',
                   bounds=[(-11, 0), (0, np.log(501))],
                   options={'ftol':1e-14, 'gtol':1e-7, 'maxiter':150})
    if not fit.success:
        fit = minimize(nll, fit.x, method='Powell', bounds=[(-11,0),(0,np.log(501))],
                       options={'xtol':1e-9,'ftol':1e-12})
    if not fit.success:
        raise RuntimeError(fit.message)
    delta, k = np.exp(fit.x[0]), np.expm1(fit.x[1])
    return delta, k, ranks


def fit_wages(train, resolution=8193):
    out, parameters = {}, []
    obs = ECDF(train.wage, train.wt)
    for sectoral, prefix in [(False,'Pooled'),(True,'Sector')]:
        delta, k, _ = tenure_fit(train, sectoral)
        groups = list(train.groupby('sector' if sectoral else np.zeros(len(train))))
        shares = [g.wt.sum() / train.wt.sum() for _, g in groups]
        for fam in ['homogeneous','heterogeneous']:
            models = []
            for (sector, g), share in zip(groups, shares):
                q = ECDF(g.wage, g.wt).quantile(DECILES)
                m = fit_model(DECILES, fam, cuts=q, fixed_k=k).model
                models.append(m)
                p0,d = m.productivity()
                parameters.append(dict(model=prefix+' '+fam, group=int(sector) if sectoral else 'all',
                                       share=share, delta=delta, k=k, lambda1=delta*k,
                                       R=m.floor,p0=p0,d=d,H=m.homogeneous_spread,
                                       D=m.dispersion_spread,upper=m.quantile(1.),mean=m.mean()))
            out[prefix+' '+fam] = Mixture(models, shares, resolution=resolution)
    out['Lognormal'] = fit_model(DECILES, 'lognormal', cuts=obs.quantile(DECILES)).model
    out['Empirical persistence'] = obs
    return out, pd.DataFrame(parameters)


def score(model, empirical, n_grid=8192):
    u = (np.arange(n_grid) + .5) / n_grid
    q = model.quantile(u)
    model_right = model.cdf(empirical.x)
    if isinstance(model, ECDF):
        # Both left and right limits at the union of the two sets of atoms.
        x = np.union1d(model.x, empirical.x)
        ks = max(np.max(abs(model.cdf(x,side)-empirical.cdf(x,side))) for side in ['left','right'])
    else:
        ks = max(np.max(abs(model_right - empirical.right)),
                 np.max(abs(model_right - (empirical.right - empirical.mass))))
    return dict(W1=np.mean(abs(q - empirical.quantile(u))), KS=ks,
                mean=model.mean(), **{f'p{p:.0f}':v for p,v in zip(100*REPORTED_RANKS,model.quantile(REPORTED_RANKS))})


def rows_for_period(name, models, sample):
    emp = ECDF(sample.wage, sample.wt)
    return [dict(sample=name,model=label,**score(m,emp)) for label,m in
            [('Observed',emp),*models.items()]]


def panel_diagnostics(raw, trained, params, contributions=False):
    keys = ['axcaimagcode','psu','ssu','p01']
    if raw.duplicated(keys+['quarter']).any():
        raise ValueError('Nonunique candidate link within quarter')
    # Pair adjacent waves; the survey reports past participation at the second interview.
    b = raw.sort_values(keys+['quarter']).copy()
    a = b.groupby(keys, sort=False).shift()
    pair = b.quarter.eq(a.quarter+1) & b.month.eq(a.month+3)
    checked = (pair & b.a01b.eq(1) & b.a03.eq(a.a03) &
               (b.a05.astype(float)-a.a05).isin([0,1]) & b.b04.notna())
    frame = checked & a.eligible.eq(True) & b.quarter.eq(4)
    w = a.loc[frame,'wt']
    start_after = ((b.e27a.eq(2025) & b.e27b.gt(a.month) & b.e27b.le(b.month)) & b.e04.notna())
    no_employment = b.e04.isna()
    lost = start_after | no_employment
    before = a.loc[frame]
    ranks = np.zeros(len(before))
    for sec in [0,1]:
        sel = before.sector.eq(sec).to_numpy()
        train = trained[trained.sector.eq(sec)]
        ranks[sel] = ECDF(train.wage,train.wt).midrank(before.loc[sel,'wage'])
    delta, k = params['delta'],params['k']
    pred = -np.expm1(-3*delta*(1+k)/(1+k*ranks))
    def share(mask):
        return np.average(mask.loc[frame],weights=w)
    both = frame & b.eligible & start_after
    age_valid = b.tenure.ge(0) & a.tenure.ge(0)
    old_dates = (frame & b.e04.notna() & a.e04.notna() & age_valid & ~start_after)
    old_changed = old_dates & (~b.e27a.eq(a.e27a) | ~b.e27b.eq(a.e27b))
    same_dates = (frame & b.eligible & b.e27a.eq(a.e27a) & b.e27b.eq(a.e27b))
    searcher = (checked & b.quarter.eq(4) & a.a05.between(25,54) & a.e04.isna()
                & a.h01a.eq(1) & (a.h10.eq(1)|a.h11.eq(1)) & a.wt.gt(0))
    def search_share(event):
        return np.average(event.loc[searcher],weights=a.loc[searcher,'wt'])
    sector_move = frame & b.eligible & b.sector.ne(a.sector)
    if contributions:
        # Collapse the weighted evidence to clusters before resampling.
        c = pd.DataFrame({'psu': b.psu, 'seek_den': a.wt.where(searcher,0.0),
                          'seek_entry': a.wt.where(searcher & b.eligible,0.0),
                          'exit_den': a.wt.where(frame,0.0),
                          'exit_num': a.wt.where(frame & lost,0.0)})
        return c.groupby('psu').sum()
    return dict(adjacent_all=int(pair.sum()),checked_adult_end_all=int(checked.sum()),baseline_eligible_Q3=int(raw.loc[raw.quarter.eq(3),'eligible'].sum()),
                n_same_dates=int(same_dates.sum()),pay_changed_same_dates=np.average(b.loc[same_dates,'wage'].ne(a.loc[same_dates,'wage']),weights=a.loc[same_dates,'wt']),
                sector_switches=int(sector_move.sum()),n_linked_searchers=int(searcher.sum()),searched_to_target=search_share(b.eligible),
                searched_to_other_employment=search_share(b.e04.notna() & ~b.eligible),
                linked_baseline_Q3_to_Q4=int(frame.sum()),q4_no_employment=share(no_employment),
                q4_employer_start_after=share(start_after), q4_exit_proxy=share(lost),
                implied_exit= np.average(pred,weights=w), both_in_frame_new_start=int(both.sum()),
                lower_reported_pay_among_both_new=np.average(b.loc[both,'wage']<a.loc[both,'wage'],weights=a.loc[both,'wt']) if both.any() else np.nan,
                old_date_revised_share=a.loc[old_changed,'wt'].sum()/a.loc[old_dates,'wt'].sum())


def survey_files(path, out):
    raw, sample, audit = read_sample(path)
    audit.to_csv(out/'survey_sample.csv',index=False)
    train, hold = sample[sample.quarter.lt(4)], sample[sample.quarter.eq(4)]
    models, par = fit_wages(train)
    par.to_csv(out/'survey_parameters.csv',index=False)
    scores = pd.DataFrame(rows_for_period('train',models,train)+rows_for_period('Q4',models,hold))
    scores.to_csv(out/'survey_scores.csv',index=False)
    marks=[]
    for name, subset in [('all',train),('age_35_54',train[train.a05.ge(35)]),
                         ('hours_35_60',train[train.g01a.between(35,60)]),('tenure_censored_120',train),
                         ('nonmining',train[train.sector.eq(0)]),('mining',train[train.sector.eq(1)])]:
        delta,k,_=tenure_fit(subset,True,120 if name=='tenure_censored_120' else None)
        marks.append(dict(specification=name,n_wage=len(subset),n_tenure=int(subset.tenure.ge(0).sum()),delta=delta,k=k,lambda1=delta*k))
    pd.DataFrame(marks).to_csv(out/'survey_tenure_sensitivity.csv',index=False)
    check=panel_diagnostics(raw,train,marks[0])
    pd.DataFrame([check]).to_csv(out/'survey_panel_check.csv',index=False)
    # Q4 PSUs absent from ALL Q1-Q3 interviews, including ineligible respondents.
    unseen = hold[~hold.psu.isin(raw.loc[raw.quarter.lt(4),'psu'])]
    if len(unseen):
        pd.DataFrame(rows_for_period('Q4_new_PSU',models,unseen)).to_csv(out/'survey_new_psu_scores.csv',index=False)
    profile=[]
    for name, g in [('train',train),('Q4',hold),('Q4_new_PSU',unseen)]:
        if not len(g): continue
        emp=ECDF(g.wage,g.wt)
        weighted=lambda x: np.average(x,weights=g.wt)
        profile.append(dict(period=name,n=len(g),psus=g.psu.nunique(),mining_obs=int(g.sector.sum()),mining_share=weighted(g.sector),
                            invalid_tenure=int((~g.tenure.ge(0)).sum()),wage100k=weighted(g.f02.mod(100).eq(0)),
                            max_atom=emp.mass.max(),mode_mnt_million=emp.x[emp.mass.argmax()],
                            max_observed=g.wage.max(),mean=emp.mean(),median=emp.quantile(.5),
                            above_model_top=weighted(g.wage.gt(models['Sector heterogeneous'].knots[-1]))))
    pd.DataFrame(profile).to_csv(out/'survey_profile.csv',index=False)
    return raw,sample,models,par,scores
