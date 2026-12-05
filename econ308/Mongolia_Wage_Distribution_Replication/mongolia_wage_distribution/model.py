"""Stationary Burdett–Mortensen economy with shifted-exponential firm productivity.

Money is in millions of monthly MNT. Dimensionless k = employed offer rate /
destruction rate. In the fitting parameterization, H and D are contributions
to the bottom-to-top *wage* spread, not productivity parameters.
"""
from dataclasses import dataclass
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ndtr, ndtri, xlogy, hyp2f1

CUTS = np.array([0.55, 0.70, 1.10, 1.50, 2.00, 3.00, 3.50])
MIN_WAGE = 0.660


def offer_rank(worker_rank, k):
    s = np.asarray(worker_rank, dtype=float)
    return (1 + k) * s / (1 + k * s)


def worker_rank(offer_rank_value, k):
    t = np.asarray(offer_rank_value, dtype=float)
    return t / (1 + k * (1 - t))


def dispersion_basis(z, k, xi):
    """GPD wage-spread term from integrating the wage ODE; xi in (0,1)."""
    beta = 1 - xi
    def integral(v):
        return v**beta / beta * hyp2f1(3, beta, 1 + beta, -k * v)
    b = 1 + k * z
    # Integral of (1+k*v)^(-3), from z to 1.
    i0 = (1-z) * (2 + k*(1+z)) / (2 * b**2 * (1+k)**2)
    return 2*k*b**2/xi * (integral(1.) - integral(z) - i0)


def dispersion_top(k, xi):
    if xi == 0:
        return np.log1p(k) + k / (1 + k)
    return dispersion_basis(0., k, xi)


def bases(s, k, xi=0.):
    """Two quantile functions normalized to zero at s=0 and one at s=1.

    k=0 denotes the closure of schedules with exploding productivity gaps.
    With finite structural productivity and lambda1=0 all wages equal R.
    """
    s = np.asarray(s, dtype=float)
    if k == 0:
        if xi > 0:
            return s, (1 - (1-s)**(1-xi) - (1-xi)*s)/xi
        return s, s + xlogy(1 - s, 1 - s)
    a = 1 + k
    z = (1 - s) / (1 + k * s)  # 1 - offer rank
    t = a * s / (1 + k * s)
    b = 1 + k * z
    homogeneous = s * (2 + k * s) / (2 + k) * (a / (1 + k * s))**2
    if xi > 0:
        raw = dispersion_basis(z, k, xi)
        return homogeneous, raw / dispersion_top(k, xi)
    # K=(b^2-1)log(z)+b^2 log(a/b)+b(1-b/a). Stable at both endpoints.
    dispersion = (k * (2 + k * z) * xlogy(z, z)
                  + b**2 * np.log1p(k * s) + b * k * t / a)
    return homogeneous, dispersion / (np.log1p(k) + k / a)


@dataclass(frozen=True)
class SearchModel:
    k: float
    floor: float
    homogeneous_spread: float
    dispersion_spread: float
    atom: float = 0.0

    xi: float = 0.0

    def smooth_quantile(self, s):
        h, d = bases(s, self.k, self.xi)
        return self.floor + self.homogeneous_spread * h + self.dispersion_spread * d

    def smooth_cdf(self, w):
        if w < self.floor:
            return 0.0
        upper = self.floor + self.homogeneous_spread + self.dispersion_spread
        if w >= upper:
            return 1.0
        return brentq(lambda s: self.smooth_quantile(s) - w, 0.0, 1.0)

    def cdf(self, w):
        scalar = np.ndim(w) == 0
        x = np.atleast_1d(w)
        smooth = np.array([self.smooth_cdf(v) for v in x])
        mixture = (1 - self.atom) * smooth + self.atom * (x >= MIN_WAGE)
        return float(mixture[0]) if scalar else mixture

    def quantile(self, s):
        ranks = np.asarray(s, dtype=float)
        if self.atom == 0:
            return self.smooth_quantile(ranks)
        left = (1 - self.atom) * self.smooth_cdf(MIN_WAGE)
        use_atom = (ranks >= left) & (ranks <= left + self.atom)
        smooth_ranks = (ranks - self.atom * (ranks > left + self.atom)) / (1 - self.atom)
        return np.where(use_atom, MIN_WAGE, self.smooth_quantile(np.clip(smooth_ranks, 0, 1)))

    def mean(self):
        smooth = quad(self.smooth_quantile, 0, 1, epsabs=1e-10)[0]
        return (1 - self.atom) * smooth + self.atom * MIN_WAGE

    def productivity(self):
        """Return minimum productivity and exponential scale for finite k>0."""
        if self.k == 0:
            return np.nan, np.nan
        a = 1 + self.k
        gap = self.homogeneous_spread / (-np.expm1(-2 * np.log1p(self.k)))
        scale = self.dispersion_spread / dispersion_top(self.k, self.xi)
        return self.floor + gap, scale


@dataclass(frozen=True)
class Lognormal:
    mu: float
    sigma: float
    atom: float = 0.0

    def smooth_quantile(self, s):
        return np.exp(self.mu + self.sigma * ndtri(s))

    def cdf(self, w):
        x = np.asarray(w)
        with np.errstate(divide='ignore', invalid='ignore'):
            smooth = np.where(x > 0, ndtr((np.log(x) - self.mu) / self.sigma), 0.0)
        return (1 - self.atom) * smooth + self.atom * (x >= MIN_WAGE)

    def quantile(self, s):
        if self.atom == 0:
            return self.smooth_quantile(s)
        left = (1 - self.atom) * ndtr((np.log(MIN_WAGE) - self.mu) / self.sigma)
        s = np.asarray(s)
        raw = (s - self.atom * (s > left + self.atom)) / (1 - self.atom)
        return np.where((s >= left) & (s <= left + self.atom), MIN_WAGE,
                        self.smooth_quantile(np.clip(raw, 0, 1)))

    def mean(self):
        return (1 - self.atom) * np.exp(self.mu + self.sigma**2 / 2) + self.atom * MIN_WAGE
