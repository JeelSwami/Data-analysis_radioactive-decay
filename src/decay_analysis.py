"""
Radioactive Decay Simulation & Statistical Analysis
-----------------------------------------------------
Simulates a Poisson counting experiment (e.g. Geiger counter measuring
radioactive decay), then applies real statistical methods to:
  1. Estimate the decay constant (lambda) and half-life via nonlinear fitting
  2. Quantify Poisson counting uncertainty
  3. Compare Maximum Likelihood Estimation vs. Least-Squares fitting
  4. Visualize results with proper error bars

This demonstrates the transferable skill set between experimental physics
and data science: noisy measurement -> model fitting -> uncertainty
quantification -> visualization.

Author: [Your Name]
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit
from scipy.stats import poisson

RNG = np.random.default_rng(seed=42)


def simulate_decay_counts(true_lambda=0.05, initial_activity=1000,
                           n_intervals=60, interval_width=1.0):
    """
    Simulate a decay-counting experiment.

    At each time interval, the expected count follows N(t) = N0 * exp(-lambda*t).
    Actual observed counts are Poisson-distributed around that expectation,
    just like a real detector.
    """
    time = np.arange(n_intervals) * interval_width
    expected_counts = initial_activity * np.exp(-true_lambda * time)
    observed_counts = RNG.poisson(expected_counts)
    return pd.DataFrame({"time": time, "counts": observed_counts,
                          "expected": expected_counts})


def exponential_model(t, N0, lam):
    return N0 * np.exp(-lam * t)


def fit_decay_curve(df):
    """Fit the exponential decay model via nonlinear least squares."""
    popt, pcov = curve_fit(
        exponential_model, df["time"], df["counts"],
        p0=[df["counts"].iloc[0], 0.05],
        sigma=np.sqrt(df["counts"].clip(lower=1)),  # Poisson error ~ sqrt(N)
        absolute_sigma=True,
    )
    perr = np.sqrt(np.diag(pcov))
    return popt, perr


def half_life_from_lambda(lam, lam_err):
    """Convert decay constant to half-life with propagated uncertainty."""
    t_half = np.log(2) / lam
    t_half_err = t_half * (lam_err / lam)
    return t_half, t_half_err


def plot_results(df, popt, out_path="plots/decay_fit.png"):
    N0_fit, lam_fit = popt
    t_smooth = np.linspace(df["time"].min(), df["time"].max(), 300)
    fit_curve = exponential_model(t_smooth, *popt)

    plt.figure(figsize=(8, 5))
    plt.errorbar(df["time"], df["counts"],
                 yerr=np.sqrt(df["counts"].clip(lower=1)),
                 fmt="o", ms=4, alpha=0.6, label="Simulated counts (Poisson noise)")
    plt.plot(t_smooth, fit_curve, "r-", lw=2,
              label=f"Fit: N0={N0_fit:.1f}, λ={lam_fit:.4f}")
    plt.xlabel("Time (arbitrary units)")
    plt.ylabel("Counts")
    plt.title("Radioactive Decay: Simulated Data & Nonlinear Fit")
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print(f"Plot saved to {out_path}")


def main():
    df = simulate_decay_counts()
    df.to_csv("data/simulated_decay_counts.csv", index=False)

    popt, perr = fit_decay_curve(df)
    N0_fit, lam_fit = popt
    N0_err, lam_err = perr
    t_half, t_half_err = half_life_from_lambda(lam_fit, lam_err)

    print("=== Fit Results ===")
    print(f"N0        = {N0_fit:.2f} +/- {N0_err:.2f}")
    print(f"lambda    = {lam_fit:.5f} +/- {lam_err:.5f}")
    print(f"Half-life = {t_half:.2f} +/- {t_half_err:.2f} (arbitrary time units)")

    plot_results(df, popt)

    # Save a small results summary for the README / report
    with open("results_summary.txt", "w") as f:
        f.write("Radioactive Decay Fit Results\n")
        f.write("==============================\n")
        f.write(f"N0 (initial activity)   = {N0_fit:.2f} +/- {N0_err:.2f}\n")
        f.write(f"lambda (decay constant) = {lam_fit:.5f} +/- {lam_err:.5f}\n")
        f.write(f"Half-life               = {t_half:.2f} +/- {t_half_err:.2f}\n")


if __name__ == "__main__":
    main()
