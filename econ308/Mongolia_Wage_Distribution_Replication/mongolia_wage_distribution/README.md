# On-the-job search and the Mongolian wage distribution

This package reproduces the course project’s two structural fits and eight finished figures. The target is the survey-weighted distribution of nominal monthly main-job monetary pay among ordinary employees aged 25–54 whose employer pays social insurance. Training uses 5,937 interviews in 2025 Q1–Q3. Validation uses 2,066 Q4 interviews. Reported figures describe interviews at a date, with survey weights. They are conditional on the sample definition.

## Reproduce on your own computer

Use Python 3.11 or later and run these commands in the top folder of the extracted project. Pass the path to your own original Stata person file. A fully pinned working environment is in `requirements.txt`. On Windows replace `python` with `py` if needed.

```sh
python -m pip install -r requirements.txt
python run.py --lfs "/path/to/lfs_2025_mon(1).dta" --out output
python distributions.py --lfs "/path/to/lfs_2025_mon(1).dta" --out distribution_results
python parameter_intervals.py --lfs "/path/to/lfs_2025_mon(1).dta" --out distribution_results/tables
python checks/verify.py
python checks/verify_distributions.py --out distribution_results
```

For example, a Windows input path is `"C:\Users\Student\Downloads\lfs_2025_mon(1).dta"`. The Stata file’s SHA-256 is `149a10b405224589158080c63e926a405786e8b0e4c98d955e9a66687da33c72`. Its 203-column extract is narrower than the NSO’s documented 244-column file. Individual respondent records are excluded from this package. `output/simulated_wages.csv.gz` and `distribution_results/synthetic_comparison.csv.gz` contain model draws. Other survey results are aggregates.

With **only this package**, redraw every figure and check the saved results:

```sh
python distribution_figures.py --out distribution_results
python checks/verify.py
python checks/verify_distributions.py --out distribution_results
```

`run.py` rebuilds the original published-payroll exercise, the 2025 structural fits, alternative fits, panel diagnostics, simulations and 399 bootstrap draws. `--bootstrap 0` requests a quicker run that omits bootstrap work. `distributions.py` independently reads the Stata input and fits both wage models. It constructs all eight publication figures, performance metrics and the productivity sensitivity experiment. Seeds are 5302025 for the paired stationary draws, 314159 for the earlier simulation checks and 271828 for the geographic bootstrap.

## Contents

| Location | Contents |
| --- | --- |
| `distribution_results/figures` | Each of the eight figures as 320-dpi PNG and vector PDF. |
| `distribution_results/Mongolia_Wage_Distribution_Figures.pdf` | All figures in presentation order. |
| `distribution_results/tables/empirical_q4_ecdf.csv` | Each distinct observed wage and its aggregated survey probability. This is the full weighted empirical distribution. |
| `distribution_results/tables/bracket_shares.csv` | Actual Q4 employee shares, raw band counts and predictions for the identical intervals. |
| `distribution_results/tables/{performance,sector_validation}.csv` | Observed and predicted descriptive statistics, distribution losses, group fit and support diagnostics. Population SD uses the survey-weighted distribution. |
| `distribution_results/tables/{quantiles,cdf,lorenz}.csv` | Numerical figure data. Wage columns labeled `mnt` use MNT. Probabilities and population shares are on 0–1. |
| `distribution_results/tables/{parameter_audit,tenure_objectives,wage_estimation_moments}.csv` | Per-month rates, fitted schedules, numerical objective values and all original and extended training moments. `I_million_mnt` is the expected gain in discounted value, in million MNT. |
| `distribution_results/tables/bootstrap_parameter_intervals.csv` | Estimates and 95% percentile intervals for both models, all wage schedules, supports and employment shares. `parameter_intervals.py` refits 399 geographically stratified PSU resamples. Imposed parameters are flagged. |
| `distribution_results/tables/{sensitivity_primitives,sensitivity_scores,sensitivity_quantiles}.csv` | Every parameter and score when both within-sector productivity scales change; each reservation wage is solved again. |
| `distribution_results/tables/{sample_flow,provenance,bracket_boundary_sensitivity,static_simulation_check}.csv` | Data audit, rounding diagnostics and verification. |
| `output` | Reproduced tables, alternative fits, PSU resamples, linked-interview checks, public payroll analysis and first simulation from the original study. Monetary results here generally use **millions** of MNT. |
| `data` | Published 2024 payroll counts, Q4 2025 national unemployment context and links to source documentation. |
| `model.py`, `estimate.py`, `survey.py` | Equilibrium schedules, conditional minimum distance, survey selection, weighted CDFs and month-coarsened stock-tenure likelihood. |
| `experiments.py`, `bootstrap.py` | Closure scenarios, duration checks, simulations and paired survey uncertainty. |
| `checks` | Independent tests of the structural equations and saved numerical distributions. |
| `manuscript/completed_study.tex` | Full editable study with mathematical and distribution appendices. Run `tectonic completed_study.tex` from this directory, or use a standard LaTeX installation with `pdflatex`. |
| `slides` | Full slide-by-slide script, questions, exact transcribed exhibit values, and text in JSON for reuse. |

Forecast scores in the original output use 8,192 midpoint ranks. `w1_integrated_mnt` in the new results integrates at every empirical and numerical model knot. `quantile_rmse_full_mnt` integrates the squared quantile discrepancy across 0–1 and then takes the square root. `quantile_rmse_p01_to_p99_mnt` instead weights the 99 integer percentiles equally. Weighted shares are right-closed through 5 million, with a final open upper group. `performance.csv` contains training, Q4, and Q4 PSUs absent from the earlier waves. Unemployment in `data/unemployment_q4_2025.csv` and in the structural parameter audit has different denominators. It was never targeted by either wage estimator.
