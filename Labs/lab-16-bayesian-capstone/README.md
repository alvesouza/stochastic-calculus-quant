# Lab 16 - Capstone: Bayesian short-rate and SV models, particle filtering, Bayesian Heston, and packaging `qlib`

> **Unit** - [rules/16_bayesian-capstone.md](../../rules/16_bayesian-capstone.md) · deck `Aula/class-16/class-16-bayesian-capstone.pdf`
> **Language** - Python (NumPy samplers, NumPyro, ArviZ) + C++ likelihood kernels through `qlib_py` · **Model course** - Haugh IEOR E4703 blocks (7) MCMC and (8) particle filtering

## Goal
Replace point estimates with posteriors and carry parameter uncertainty into prices. (a) **Bayesian Vasicek/CIR** on SOFR, €STR and CDI, compared with the Lab 13 MLE; (b) a **stochastic-volatility model on S&P 500 returns** with a bootstrap particle filter and PMMH; (c) **Bayesian Heston** from the Lab 15 smile, pushed through a barrier price. Finally, make `qlib` a pip-installable extension with CI.

## Setup
- Notebook: `Labs/lab-16-bayesian-capstone/lab-16-bayesian-capstone.ipynb` (point `/lab-init` at this directory; default `Notebooks/<slug>/`). Data in `data/` via `/lab-data`.
- PPL: **NumPyro** (the course's choice, see `Labs/requirements.txt`): JAX autodiff lets NUTS run through a `jax.numpy` Heston/Fourier pricer. Hand-written MH, Gibbs and the particle filter are in NumPy; diagnostics with **ArviZ** (`az.from_numpyro`, `az.summary`, `az.rhat`, `az.ess`).
- C++ kernels: Vasicek/CIR log-likelihoods (exact and Euler) and the SV bootstrap filter in `Labs/qlib/include/qlib/likelihood.hpp`, exposed in `Labs/qlib/python/bindings.cpp`; tests check them against the NumPy versions to $10^{-12}$.
- Packaging: `Labs/qlib/pyproject.toml` with **scikit-build-core** + pybind11 so `pip install ./Labs/qlib` builds the extension; a CI workflow that builds, runs `ctest` and a Python smoke test (write it under `Labs/qlib/ci/` as a template; wiring it into `.github/` is the user's call, since `.github/` is generated).

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| SOFR | FRED <https://fred.stlouisfed.org> (`SOFR`); NY Fed <https://www.newyorkfed.org/markets/reference-rates/sofr> | daily overnight rate | `/lab-data` |
| €STR | ECB Data Portal <https://data.ecb.europa.eu/data/data-categories/financial-markets-and-interest-rates/euro-money-market/euro-short-term-rate-data> | daily overnight rate | `/lab-data` or portal CSV |
| CDI | BCB SGS <https://www3.bcb.gov.br/sgspub/> | daily CDI | `/lab-data`; series code **to be confirmed at download time** |
| S&P 500 index | FRED (`SP500`) | daily close (FRED's history is limited to a recent window; check the start date) | `/lab-data` |
| SPX smile snapshot | Lab 15 `data/` | implied vols by strike/expiry | reuse |

## Tasks
1. **Bayesian Vasicek** (exact AR(1) form): Gibbs sampler (normal / inverse-gamma) written by hand; same model in NumPyro with NUTS. Posteriors of $(\kappa,\theta,\sigma)$ per series; posterior predictive of the 1-year-ahead rate (simulate forward from each draw).
2. **Bayesian CIR**: random-walk MH on $(\ln\kappa,\ln\theta,\ln\sigma)$ with the exact non-central $\chi^2$ likelihood (C++ kernel via `qlib_py`) and, for comparison, the Euler likelihood; skip €STR or use a shifted model where rates were negative.
3. **Compare with Lab 13 MLE**: posterior mean vs MLE in units of posterior SD.
4. **SV model on S&P 500 returns**: bootstrap particle filter (systematic resampling, log-weights); choose $N$ by the tuning rule (variance of $\ln\hat p$ ≈ 1 at a pilot parameter, measured over 50 repeated filter runs); PMMH on $(\mu,\phi,\sigma_\eta)$ with the current likelihood estimate cached; plot filtered volatility with bands.
5. **Posterior-predictive check**: for a hold-out window (last 250 days), the 90% predictive interval of returns (SV) and of the short rate (Vasicek/CIR); report empirical coverage.
6. **Bayesian Heston**: NUTS over $(\kappa,\theta,\xi,\rho,v_0,s)$ with the likelihood $\sigma_i^{\text{mkt}}\sim N(\sigma_i^{\text{model}}(\theta),s^2)$, pricer in `jax.numpy` (little-trap CF + fixed-node quadrature + a differentiable implied-vol inversion or a price-space likelihood with vega scaling). Push 500+ posterior draws through the Lab 15 barrier (C++ MC) → credible interval; compare with the point-calibrated price.
7. **Packaging**: `pip install ./Labs/qlib` in a fresh venv, `import qlib_py`, run the BS parity check from Python; CI template runs build + `ctest` + the Python smoke test.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Convergence | split $\hat R<1.01$ and ESS $>400$ for all parameters (every model) | chain length, parametrisation |
| Agreement with MLE | posterior means within 2 posterior SD of the Unit 13 MLE | prior, sample |
| Particle filter | log-likelihood variance ≈ 1 at the chosen $N$ (tuning rule), measured over repeated runs | $N$, data length |
| Predictive coverage | 90% posterior-predictive coverage on the hold-out window, reported | hold-out period |
| Bayesian Heston | **barrier price credible interval** reported against the point-calibrated price | smile snapshot, MC paths |
| Packaging | `pip install ./Labs/qlib` succeeds in a clean venv; `ctest` and the Python smoke test pass | compiler (MSYS2 MinGW g++) |

## Deliverable
Notebook; ArviZ summary tables and trace/rank plots for each model; the filtered-volatility plot; the coverage table; the barrier credible-interval plot; `likelihood.hpp`, bindings, `pyproject.toml`, CI template; a one-page capstone note: what parameter uncertainty does to prices and hedges in this course's models.

## Readings
Greenberg ch. 5–7, 10; Koop–Poirier–Tobias ch. 11 (11.3), 14, 17; Øksendal ch. 6; Haugh E4703 "MCMC and Bayesian Modeling" and SSRN 3759243; Joshi–Denson–Downes ch. 3, 5 (review).
