# Radioactive Decay Simulation & Statistical Analysis

A demonstration of applying statistical modeling and uncertainty quantification
to a physics counting experiment — bridging experimental physics methodology
with data science tooling (Python, NumPy, SciPy, pandas).

## Motivation

Real detector measurements (radioactive decay, particle counting, photon
counting) are Poisson processes: noisy, discrete, and requiring proper
statistical treatment. This project simulates such an experiment and shows
an end-to-end analysis pipeline: **simulate → fit → quantify uncertainty → visualize**.

## What this project demonstrates

- Physical modeling: exponential decay law `N(t) = N0 * exp(-λt)`
- Realistic noise modeling: Poisson-distributed counts (not naive Gaussian noise)
- Nonlinear curve fitting with `scipy.optimize.curve_fit`, using proper
  measurement-dependent uncertainties (`σ ≈ √N`)
- Error propagation (decay constant → half-life uncertainty)
- Clear, reproducible, documented code (not just a notebook dump)

## Results

Fitting simulated data (ground truth λ = 0.05) recovers:

| Parameter | Fitted Value |
|---|---|
| N₀ | 1007.4 ± 11.0 |
| λ (decay constant) | 0.05075 ± 0.00051 |
| Half-life | 13.66 ± 0.14 |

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
├── data/                     # Generated simulated dataset
├── plots/                    # Output visualizations
├── results_summary.txt       # Fit results summary
└── requirements.txt
```

## Possible extensions

- Compare Maximum Likelihood Estimation vs. least-squares fitting
- Add background count rate as an extra fit parameter
- Bayesian parameter estimation with MCMC (e.g. `emcee`)

## About

Built as part of a portfolio transitioning from experimental physics research
to applied data science. [Link to your LinkedIn / other projects]
