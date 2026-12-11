# Radioactive decay simulation and statistical analysis

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![NumPy](https://img.shields.io/badge/NumPy-1.24+-013243)
![SciPy](https://img.shields.io/badge/SciPy-1.10+-8caae6)
![pandas](https://img.shields.io/badge/pandas-2.0+-150458)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
[![License](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey)](LICENSE)

This project simulates a radioactive-decay counting experiment and fits the
decay law to the counts with uncertainties, using NumPy, SciPy and pandas.

## Motivation

Detector counts, for example from radioactive decay or photon counting,
follow Poisson statistics: they are discrete and their noise depends on the
count. This project simulates such an experiment and shows the analysis in
four steps: simulate, fit, quantify the uncertainty, plot.

## Method

- Exponential decay law `N(t) = N0 * exp(-λt)`
- Counts are drawn from a Poisson distribution.
- Nonlinear curve fitting with `scipy.optimize.curve_fit`, with per-point
  uncertainties `σ ≈ √N`
- Error propagation (decay constant → half-life uncertainty)
- A single documented script with a fixed random seed.

## Results

Fitting simulated data (ground truth λ = 0.05) recovers:

| Parameter | Fitted value |
|---|---|
| N₀ | 1007.4 ± 11.0 |
| λ (decay constant, per time unit) | 0.05075 ± 0.00051 |
| Half-life (time units) | 13.66 ± 0.14 |

![Decay fit](plots/decay_fit.png)

## How to run

```bash
pip install -r requirements.txt
python src/decay_analysis.py
```

Outputs: `data/simulated_decay_counts.csv`, `plots/decay_fit.png`, `results_summary.txt`

## Project structure

```
├── src/decay_analysis.py     # Main analysis script
├── decay_analysis.py         # duplicate of src/decay_analysis.py
├── data/                     # Generated simulated dataset
├── plots/                    # Output visualizations
├── results_summary.txt       # Fit results summary
├── requirements.txt
└── LICENSE
```

## Possible extensions

- Compare Maximum Likelihood Estimation vs. least-squares fitting
- Add background count rate as an extra fit parameter
- Bayesian parameter estimation with MCMC (e.g. `emcee`)

## Dependencies

Python, NumPy (Poisson sampling and the decay model), SciPy
(`curve_fit` with measurement-dependent uncertainties), pandas (dataset
export) and Matplotlib (the fit figure).

## About

Part of a portfolio written while moving from experimental physics research
to applied data science. More projects: [github.com/JeelSwami](https://github.com/JeelSwami).
