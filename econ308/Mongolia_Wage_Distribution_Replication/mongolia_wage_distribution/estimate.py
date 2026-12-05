"""Calibrate quantile restrictions at reported payroll cutoffs; no pseudo workers."""
from dataclasses import dataclass
import numpy as np
from scipy.optimize import minimize_scalar, nnls
from scipy.special import ndtri
from model import CUTS, MIN_WAGE, SearchModel, Lognormal, bases


@dataclass
class Fit:
    model: object
    mse: float


def best_on_grid(objective, grid):
    """Evaluate boundaries and all grid-local basins, then polish each basin."""
    grid = np.asarray(grid)
    loss = np.array([objective(x) for x in grid])
    if np.all(loss == loss[0]):
        return grid[0]
    candidates = [(loss[0], grid[0]), (loss[-1], grid[-1])]
    for i in range(1, len(grid) - 1):
        if loss[i] <= loss[i - 1] and loss[i] <= loss[i + 1]:
            opt = minimize_scalar(objective, bounds=(grid[i - 1], grid[i + 1]),
                                  method="bounded", options={"xatol": 2e-9})
            candidates.extend([(loss[i], grid[i]), (opt.fun, opt.x)])
    return min(candidates)[1]


def fit_model(ranks, family, cuts=CUTS, fixed_k=None, fixed_atom=0.0, xi=0.):
    ranks, cuts = np.asarray(ranks), np.asarray(cuts)
    if np.any(np.diff(ranks) <= 0) or len(ranks) != len(cuts):
        raise ValueError("Require strictly increasing empirical CDFs at supplied cutoffs")
    adj = (ranks - fixed_atom * (cuts >= MIN_WAGE)) / (1 - fixed_atom)
    if np.any(np.diff(adj) <= 0) or np.min(adj) <= 0 or np.max(adj) >= 1:
        raise ValueError("Incompatible floor-bracket mass")

    if family == "lognormal":
        scores = ndtri(adj)
        def at_sigma(sigma):
            col = np.exp(sigma * scores)
            scale = col.dot(cuts) / col.dot(col)
            residual = cuts - scale * col
            return Fit(Lognormal(np.log(scale), sigma, fixed_atom), np.mean(residual**2))
        sigma = best_on_grid(lambda x: at_sigma(x).mse, np.linspace(0.01, 3, 70))
        return at_sigma(sigma)
    if family not in ("homogeneous", "heterogeneous"):
        raise ValueError(f"Unknown family {family}")

    def at_k(k):
        h, d = bases(adj, k, xi)
        columns = [np.ones_like(h), h]
        if family == "heterogeneous":
            columns.append(d)
        matrix = np.column_stack(columns)
        coef, norm = nnls(matrix, cuts)
        d_spread = coef[2] if len(coef) > 2 else 0.0
        return Fit(SearchModel(k, coef[0], coef[1], d_spread, fixed_atom, xi), norm**2 / len(cuts))

    if fixed_k is not None:
        return at_k(fixed_k)
    # Include the analytic k -> 0 closure; search log(1+k) through k=10,000.
    grid = np.r_[0.0, np.log1p(np.geomspace(1e-4, 1e4, 100))]
    v = best_on_grid(lambda x: at_k(np.expm1(x)).mse, grid)
    return at_k(np.expm1(v))


def fit_atom(ranks, family, fixed_k=None):
    max_mass = (ranks[1] - ranks[0]) * (1 - 1e-8)
    def loss(atom):
        return fit_model(ranks, family, fixed_k=fixed_k, fixed_atom=atom).mse
    atom = best_on_grid(loss, np.linspace(0, max_mass, 23))
    return fit_model(ranks, family, fixed_k=fixed_k, fixed_atom=atom)


def probabilities(model, cuts=CUTS):
    return np.diff(np.r_[0.0, model.cdf(cuts), 1.0])
