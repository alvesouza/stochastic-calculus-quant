# Lab 13 - Estimating the term structure: NS/Svensson, Diebold–Li with the Kalman filter, Vasicek/CIR MLE, Hull–White fit, Bayesian NS

> **Unit** - [rules/13_term-structure-estimation.md](../../rules/13_term-structure-estimation.md) · deck `Aula/class-13/class-13-term-structure-estimation.pdf`
> **Language** - Python · **Model course** - Capriotti, Columbia IEOR E4724 (short-rate calibration); Haugh E4703 block (8) (filtering)

## Goal
Estimate the risk-free term structure statistically, cross-section and time series: fit NS/Svensson daily and benchmark against published Svensson curves; forecast yields with Diebold–Li (two-step and Kalman one-step) and test the forecasts against a random walk; estimate Vasicek and CIR by exact MLE on overnight rates (SOFR, €STR, CDI) with standard errors; fit Hull–White $\theta(t)$ to the Lab 12 curve; and put posterior bands on the NS factors with a Gibbs sampler.

## Setup
- Notebook: `Labs/lab-13-term-structure-estimation/lab-13-term-structure-estimation.ipynb` (point `/lab-init` at this directory; default is `Notebooks/<slug>/`). Data cached in `data/` via `/lab-data`; analysis cells read only from `data/`.
- Packages: numpy, scipy (`optimize`, `stats.ncx2`), pandas, statsmodels (HAC variance for Diebold–Mariano), numpyro/arviz optional for the Bayesian part (a hand-written Gibbs sampler is required).

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| US Treasury par yields | <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve> | daily par yields 1M–30Y | Treasury CSV, or `/lab-data` (FRED `DGS*`) |
| Fed Board GSW nominal curve | <https://www.federalreserve.gov/data/nominal-yield-curve.htm> | daily Svensson parameters (BETA0–3, TAU1–2) and fitted yields since 1961 | CSV download; **check the data's last date** (the page has shown "Last Update: November 05, 2019") |
| ANBIMA ETTJ | methodology: <https://www.anbima.com.br/data/files/9A/F4/E3/1F/4805B710B0F024B7882BA2A8/est-termo_metodologia_v2021.pdf> | Svensson parameters for the BRL curve | **direct download of daily parameters unverified**; skip the ANBIMA benchmark if not found and say so |
| SOFR | FRED <https://fred.stlouisfed.org> (`SOFR`); NY Fed <https://www.newyorkfed.org/markets/reference-rates/sofr> | daily overnight rate | `/lab-data` |
| €STR | ECB Data Portal <https://data.ecb.europa.eu/data/data-categories/financial-markets-and-interest-rates/euro-money-market/euro-short-term-rate-data> | daily overnight rate | `/lab-data` or portal CSV |
| CDI | BCB SGS <https://www3.bcb.gov.br/sgspub/> | daily CDI | `/lab-data`; series code **to be confirmed at download time** |

## Tasks
1. **NS and Svensson fits.** Convert Treasury par yields to zero yields with the Lab 12 bootstrapper, then fit NS and Svensson each day (profile $\lambda$ on a grid, linear least squares for $\beta$). Compare with GSW fitted zero yields over the overlap: in-sample RMSE in bp by maturity.
2. **Diebold–Li two-step.** Monthly end-of-month zero yields at fixed maturities; $\lambda=0.0609$ with maturities in months, as in Diebold–Li (2006); OLS for $\beta_t$; AR(1) per factor (and VAR(1)); 1-, 6-, 12-month-ahead forecasts on a rolling or expanding window.
3. **Diebold–Li one-step.** State space with VAR(1) factors and diagonal $H$; Kalman filter log-likelihood maximised numerically; smoothed factors vs two-step factors.
4. **Kalman correctness.** On a small sample ($n\le20$, 3 maturities) compute the brute-force Gaussian log-likelihood of the stacked observation vector (full covariance from the model) and compare with the filter.
5. **Forecast evaluation.** Out-of-sample RMSE vs a random walk per maturity and horizon; Diebold–Mariano test with Newey–West variance ($h-1$ lags).
6. **Vasicek and CIR by exact MLE** on SOFR, €STR and CDI (daily, $\Delta=1/252$ or $1/360$ — state it). Asymptotic SEs from the inverse Hessian (or delta method for the AR(1) mapping). Note where CIR fails (negative €STR history).
7. **Hull–White $\theta(t)$** from the Lab 12 curve (smooth interpolator or fitted Svensson); plot $\theta(t)$ and check that tree/analytic ZCB prices reproduce the curve.
8. **Bayesian NS.** Gibbs sampler for the factor VAR given $\lambda$: $\beta_{1:n}$ (FFBS or per-date regression), VAR coefficients (normal), covariance blocks (inverse-Wishart / inverse-gamma). 90% posterior bands for the three factors; convergence diagnostics as in Unit 16.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| NS/Svensson fit | in-sample fitting RMSE in bp against GSW reported by maturity | GSW data coverage |
| Forecasts | **out-of-sample forecast RMSE vs random walk** per maturity/horizon, with the Diebold–Mariano statistic and p-value reported | window choice |
| Short-rate MLE | Vasicek/CIR parameter estimates with asymptotic SEs for each series | sample period |
| Kalman | filter log-likelihood equals brute-force Gaussian likelihood on a small sample to $10^{-8}$ | — |
| Bayesian NS | posterior bands for the NS factors; split $\hat R<1.01$ | chain length |

## Deliverable
Notebook; a table of fit RMSEs; the forecast table with DM tests; the short-rate parameter table (estimate, SE) for SOFR/€STR/CDI; the $\theta(t)$ plot; the factor posterior bands plot; a paragraph on $\mathbb P$ vs $\mathbb Q$: which of your estimates could be used for pricing and which not.

## Readings
Nawalkha–Soto–Beliaeva ch. 3, 10; Jarrow ch. 5, 17; Shreve II 6.5, 10.2; Klebaner ch. 12; Pelsser ch. 3; Øksendal ch. 6; Greenberg ch. 7–8, 10; Koop–Poirier–Tobias ch. 17–18; Diebold & Li (2006) (not on disk).
