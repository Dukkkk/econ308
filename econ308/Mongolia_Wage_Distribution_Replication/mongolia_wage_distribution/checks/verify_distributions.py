"""Verify saved wage CDFs, group masses, moments and simulations without a private input file."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import quad


def verify(path):
    t = path/'tables'
    table = lambda name: pd.read_csv(t/(name+'.csv'))
    obs=table('empirical_q4_ecdf'); b=table('bracket_shares'); pars=table('parameter_audit'); metrics=table('performance').query("period == 'q4'").set_index('model')
    labels=['observed','original','extended']; mass=obs.weighted_mass.to_numpy(); wages=obs.wage_mnt.to_numpy()
    np.testing.assert_allclose(obs.weighted_ecdf,mass.cumsum(),rtol=0,atol=2e-14)
    np.testing.assert_allclose(b[labels].sum(),1.,atol=1e-12)
    pred=metrics.loc['observed']; m=mass @ wages
    np.testing.assert_allclose([m,np.sqrt(mass@(wages-m)**2)], [pred.mean_mnt,pred.sd_mnt],rtol=2e-12)
    g=(mass[:,None]*mass[None,:]*abs(wages[:,None]-wages[None,:])).sum()/(2*m)
    np.testing.assert_allclose(g,pred.gini,rtol=1e-12)
    for label in labels[1:]:
        diff=b[label]-b.observed; cs=metrics.loc[label]
        np.testing.assert_allclose([sum(abs(diff))/2,np.sqrt(np.mean(diff**2)),abs(diff).max()],[cs.bracket_tv,cs.bracket_rmse,cs.bracket_max_abs_error],atol=1e-12)
    for label in labels:
        x=table('lorenz'); assert (np.diff(x[label])>=-1e-11).all(); assert abs(1-x[label].iloc[-1])<1e-11
    p=pars.iloc[0]; q=lambda s:p.p0_mnt-(p.p0_mnt-p.R_mnt)/(1+p.k*s)**2
    qm=quad(q,0,1)[0]; sd=np.sqrt(quad(lambda s:(q(s)-qm)**2,0,1)[0]); g=2*quad(lambda s:s*q(s),0,1)[0]/qm-1
    np.testing.assert_allclose([qm,sd,g],metrics.loc['original',['mean_mnt','sd_mnt','gini']].to_numpy(dtype=float),rtol=3e-8)
    sim=table('static_simulation_check'); assert (sim.n==200000).all() and (sim.max_grid_cdf_error<.004).all()
    sims=pd.read_csv(path/'synthetic_comparison.csv.gz');assert len(sims)==200000 and sims.synthetic_draw.nunique()==200000
    for lab in labels[1:]:
        np.testing.assert_allclose(sims[lab+'_mnt'].mean(),sim.set_index('model').loc[lab,'mean_mnt'],rtol=1e-10)
    fit=table('sensitivity_scores').query('scale == 1').iloc[0]
    np.testing.assert_allclose(fit.w1_integrated_mnt,metrics.loc['extended','w1_integrated_mnt'],rtol=1e-10)
    assert table('sensitivity_primitives').residual_mnt.abs().max()<.001
    assert b.q4_unweighted_n.sum()==2066 and table('sample_flow').iloc[-1].Q1_Q3==5937
    assert len(list((path/'figures').glob('*.png')))==8 and len(list((path/'figures').glob('*.pdf')))==8
    print('Passed observed weighted moments, pairwise Gini, independent original model quadrature, group error totals, Lorenz endpoints, paired draws, equilibrium root and all eight figures.')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--out',type=Path,default=Path('distribution_results'));verify(parser.parse_args().out)
