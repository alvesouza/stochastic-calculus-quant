# Lab 15 - Heston and Bates calibration by Fourier, a Dupire surface, and LV-vs-SV model risk on a barrier

> **Unit** - [rules/15_local-stoch-vol-jumps.md](../../rules/15_local-stoch-vol-jumps.md) · deck `Aula/class-15/class-15-local-stoch-vol-jumps.pdf`
> **Language** - Python (Fourier pricing, calibration, Dupire) + C++ (`qlib/heston.hpp`, MC) · **Model course** - Haugh IEOR E4707 T5–T6; NYU FRE-GY 6233 weeks 12–13

## Goal
Calibrate Heston and Bates to one SPX smile snapshot by Fourier pricing, extract a Dupire local-vol surface from the same smile, simulate Heston in C++, and price one barrier option under LV and under SV with the **same vanillas**: the price difference is a model-risk number.

## Setup
- Notebook: `Labs/lab-15-local-stoch-vol-jumps/lab-15-local-stoch-vol-jumps.ipynb` (point `/lab-init` at this directory; default `Notebooks/<slug>/`). Snapshot saved once to `data/` and never refetched.
- C++: `Labs/qlib/include/qlib/heston.hpp` (full-truncation Euler; QE only if Andersen 2008 is added), local-vol MC step in `Labs/qlib/include/qlib/local_vol.hpp` (bilinear interpolation of $\sigma_{\text{loc}}(S,t)$ on a grid passed from Python), barrier payoff reusing `mc.hpp`; tests `Labs/qlib/tests/test_heston.cpp`. Bindings through `qlib_py`.
- Build: `cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"`, `cmake --build Labs/qlib/build`, `ctest --test-dir Labs/qlib/build --output-on-failure`.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| SPX (or SPY) option chain, one snapshot | Cboe delayed quotes (<https://www.cboe.com/delayed_quotes/>, URL not re-checked in this build), or `yfinance` | bid/ask by strike and expiry | snapshot only, saved to `data/chain_<date>.csv`; **no free historical option database was verified** |
| Forward and discount factor per expiry | Lab 02 (implied rate from put–call parity) | $F(T)$, $D(T)$ | reuse Lab 02 code on the same snapshot |
| SOFR (sanity check of the implied rate) | FRED <https://fred.stlouisfed.org> (`SOFR`) | overnight rate | `/lab-data` |

## Tasks
1. **Clean the snapshot.** Mid prices, drop zero bids and very wide quotes; forwards and discount factors per expiry from put–call parity (Lab 02); implied vols from OTM options (`qlib_py` implied-vol solver, Lab 06).
2. **Heston pricer.** Characteristic function in the little-trap form; Carr–Madan (or COS) pricer; validate: $\xi\to0$ limit equals BS with $\sigma^2=\theta=v_0$; COS vs Carr–Madan vs numerical integration agree.
3. **Calibration** of $(v_0,\kappa,\theta,\xi,\rho)$ by least squares in implied vol (or vega-weighted price errors), several expiries jointly; then **Bates** (add $\lambda,\mu_J,\delta$). Report RMSE in vol points per expiry and parameter values; comment on the short-expiry fit with and without jumps.
4. **Dupire surface.** Fit a smooth arbitrage-free parametrisation of total implied variance per expiry (e.g. SVI; check calendar and butterfly conditions), interpolate in $T$, compute $\sigma_{\text{loc}}$ with the total-variance formula on a grid; flag cells where the denominator is non-positive.
5. **Heston MC in C++.** Full-truncation Euler; compare vanilla prices with the Fourier prices at several step sizes; report bias vs $\Delta t$.
6. **Model risk.** Price a down-and-out call (barrier below spot, daily monitoring) under (i) the Dupire LV and (ii) the calibrated Heston, after checking that both reprice the vanillas used; report the difference with MC error bars. Optional: variance-swap strike from the option strip vs Heston $K_{\text{var}}$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Calibration | RMSE in vol points reported per expiry (Heston and Bates) | snapshot quality |
| Fourier vs MC | Heston Fourier and MC prices agree within 2 SE | paths, $\Delta t$ (bias reported) |
| BS limit | Heston with $\xi\to0$ matches BS to $10^{-6}$ | integration accuracy |
| Dupire | local-vol surface plotted; arbitrage violations counted and reported | smile parametrisation |
| Model risk | LV-vs-SV barrier price difference reported as a model-risk number, with SEs | barrier level, monitoring |

## Deliverable
Notebook with calibrated parameter tables, smile-fit plots per expiry, the local-vol surface heat map, the bias table for the MC, and the barrier comparison; `heston.hpp`, `local_vol.hpp` and tests passing.

## Readings
Gatheral ch. 1–3, 5, 11; Bergomi ch. 2, 4–8, 12; Derman–Miller–Park ch. 14–17, 19–23; Shreve II ch. 11 (11.7); Klebaner ch. 9; Arguin 10.9; Hull 9th Global ch. 20, 27.1–27.3; Hilpisch "Fourier-Based Option Pricing", "Model Calibration", "General Model Framework"; Haugh E4707 "Local/Stochastic Vol/Jumps".
