"""Independent integral, equilibrium, synthetic recovery and probability checks."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
from scipy.integrate import quad
from model import SearchModel, offer_rank, worker_rank, bases, dispersion_top
from estimate import fit_model
from survey import tenure_fit, log_age_mass, ECDF
from experiments import from_primitives, option_integral


def main():
    errors=[]
    for k in [.01,.54,2.44,10.]:
        for xi in [0.,.49,.9,.99]:
            for t in [.01,.3,.8,.99,1.]:
                A=lambda v:1+k*(1-v)
                def integrand(z):
                    typ=-np.log(z) if xi==0 else np.expm1(-xi*np.log(z))/xi
                    return 2*k*A(t)**2*typ/(1+k*z)**3
                raw=quad(integrand,1-t,1,epsabs=2e-9)[0]
                theo=bases(worker_rank(t,k),k,xi)[1]*dispersion_top(k,xi)
                errors.append(abs(raw-theo)/(1+abs(raw)))
    assert max(errors)<2e-7,max(errors)
    k=.65; wage=from_primitives(k,.8,1.9,2.6)
    t=np.linspace(.001,.999,501); A=1+k*(1-t)
    w=wage.quantile(worker_rank(t,k))
    assert np.max(abs(offer_rank(worker_rank(t,k),k)-t))<1e-14
    assert np.min(np.diff(w))>0
    p=1.9-2.6*np.log1p(-t)
    # Directly compare each type's profit from its own and all other ranks.
    profit=(p[:,None]-w[None,:])/A[None,:]**2
    assert max(np.max(profit,axis=1)-np.diag(profit))<1e-10
    for h in [.001,.01,.2]:
        d=np.arange(50000)
        assert abs(np.exp(log_age_mass(np.full(len(d),h),d)).sum()-1)<1e-9
    # Solve the homogeneous zero-discount reservation formula against the Bellman integral.
    delta,l1,l0=.012,.024,.04; z,p0=.7,3.2
    R=(z*(delta+l1)**2+(l0-l1)*l1*p0)/((delta+l1)**2+(l0-l1)*l1)
    h=from_primitives(l1/delta,R,p0,0)
    assert abs(R-z-(l0-l1)*option_integral(h,delta,l1,0.0))<1e-10
    cuts=np.linspace(.08,.92,11)
    fitted=fit_model(cuts,'heterogeneous',cuts=wage.quantile(cuts),fixed_k=k).model
    assert np.max(abs(wage.quantile(cuts)-fitted.quantile(cuts)))<1e-10
    # Recovery from known synthetic current ages, correctly month-coarsened.
    rng=np.random.default_rng(242); s=rng.random(100000); delta=.015; k=1.1
    age=rng.exponential((1+k*s)/(delta*(1+k)))
    D=np.ceil(age-rng.random(len(s)))
    synthetic=pd.DataFrame({'sector':0,'wage':s+1,'wt':1.,'tenure':D})
    dh,kh,_=tenure_fit(synthetic)
    assert abs(dh/delta-1)<.04 and abs(kh-k)<.12
    print(f'Equilibrium quadrature max scaled error {max(errors):.2g}; synthetic monthly delta {dh:.5f}, k {kh:.4f}.')
    print('Rank inversion, profit deviations, calendar-age probabilities, reservation closure and wage recovery passed.')


if __name__=='__main__':
    main()
