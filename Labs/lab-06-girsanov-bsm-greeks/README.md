# Lab 06 - Analytic and higher-order Greeks, implied volatility, pybind11, and discrete delta hedging

> **Unit** - [rules/06_girsanov-bsm-greeks.md](../../rules/06_girsanov-bsm-greeks.md) · deck `Aula/class-06/class-06-girsanov-bsm-greeks.pdf`
> **Language** - C++ (pricer, Greeks, IV, bindings) + Python (hedging experiment) · **Model course** - Columbia IEOR E4707 (Haugh) T3 "Black–Scholes, Greeks, vol surface"

## Goal
Complete the analytic Black–Scholes module: **all first-order Greeks (delta, gamma, vega, theta, rho) and the higher-order Greeks vanna, volga, charm and speed**, a Newton/Brent implied-volatility solver, and Python bindings (`qlib_py`). Then run a delta-hedging experiment at rebalancing frequencies $N=1\dots252$ under simulated GBM and once on a historical S&P 500 path, and measure how hedging error scales with $N$.

## Setup
- Extend `Labs/qlib/include/qlib/black_scholes.hpp` (already has price, delta, gamma, vega, theta, rho with dividend yield $q$): add `black_scholes_higher(...)` returning vanna, volga, charm, speed, and `implied_vol(...)`. Extend `tests/test_black_scholes.cpp` (it already checks parity and first-order Greeks against central FD).
- Bindings: `Labs/qlib/python/bindings.cpp` with `PYBIND11_MODULE(qlib_py, m)`; in `CMakeLists.txt`, behind `option(QLIB_PYTHON "build bindings" OFF)`:
  ```cmake
  find_package(pybind11 CONFIG REQUIRED)   # -Dpybind11_DIR=$(python -m pybind11 --cmakedir)
  pybind11_add_module(qlib_py python/bindings.cpp)
  target_link_libraries(qlib_py PRIVATE qlib)
  ```
  The extension must be built with a compiler ABI-compatible with your Python: for python.org CPython on Windows that is MSVC (Build Tools, `-G "Visual Studio 17 2022"`), not MinGW; the C++ tests can stay on MinGW.
- Build/test (MinGW g++ from MSYS2 first on `PATH` for the tests):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```
- Python: `Labs/lab-06-girsanov-bsm-greeks/lab-06-girsanov-bsm-greeks.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory).

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| FRED SP500 | <https://fred.stlouisfed.org/series/SP500> | daily index level (one year for the historical hedge) | `/lab-data` FRED `SP500` → `data/` |
| yfinance SPY (alternative) | <https://pypi.org/project/yfinance/> | daily SPY closes | download once, cache CSV |
| Synthetic GBM | — | $10^4$ paths per frequency | `numpy.random.default_rng(seed)` |

## Tasks
1. **Higher-order Greeks.** Implement vanna, volga, charm, speed (formulas in the rule file, with $q$). Tests: each against a central FD of the corresponding lower-order analytic Greek (vanna = $\partial\Delta/\partial\sigma$, volga = $\partial\mathcal V/\partial\sigma$, charm = $-\partial\Delta/\partial T$, speed = $\partial\Gamma/\partial S$), bump scaled to $S\sigma\sqrt T$, over ITM/ATM/OTM, short/long $T$, $q\ne0$.
2. **Implied vol.** Newton from the Brenner–Subrahmanyam-type ATM start, with a Brent fallback on $[10^{-6},5]$ when vega is tiny or Newton leaves the bracket. Round-trip test over a grid of strikes $K/F\in[0.5,2]$ and maturities.
3. **Bindings.** Expose price, all Greeks and `implied_vol` to Python; check from Python against a NumPy/SciPy implementation.
4. **Greek surfaces.** Plot delta, gamma, vega, vanna, volga, charm against $S$ and $T$; annotate where gamma and vega peak.
5. **Hedging experiment (GBM).** Sell one ATM call at $\sigma_I=\sigma_R$, delta-hedge at $N\in\{1,2,4,\dots,252\}$ rebalances, self-financing at rate $r$; record final P&L per path. Fit $\log\mathrm{sd}(\text{P\&L})$ on $\log N$. Repeat with $\sigma_R\ne\sigma_I$ and show the mean P&L $\approx\tfrac12\int\Gamma S^2(\sigma_R^2-\sigma_I^2)dt$.
6. **Historical path.** Hedge a one-year call on the FRED SP500 path (daily rebalancing) with $\sigma_I$ set to the trailing realised volatility; decompose the P&L into gamma–theta and vega pieces.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Analytic vs FD, every Greek (first and higher order) | relative error $<10^{-6}$ | bump choice; double precision |
| IV round trip | recovered $\sigma$ within $10^{-10}$ | strike/maturity grid (exclude prices below $\sim10^{-12}$) |
| Hedging-error scaling | fitted slope of $\log\mathrm{sd}$ on $\log N$ within $-0.5\pm0.05$ (DE ch. 6) | paths per $N$, seed |
| Tests | `ctest` passes; bindings import and agree with SciPy | compiler/Python ABI |

## Deliverable
Extended `black_scholes.hpp` + tests passing; `python/bindings.cpp`; the notebook with the Greek surfaces, the hedging-error log-log plot and the historical P&L decomposition.

## Readings
S-II ch. 5 and ch. 7; AR ch. 9 and ch. 10 (10.4–10.6); BR ch. 3–4; ST ch. 10, 12–14; KL ch. 10–11; HU ch. 15 and ch. 19 (with the Student Solutions Manual); TA ch. 7–11; NA ch. 7–9; PA ch. 2, 7, 13; DE ch. 5–7; DU Appendix 2.
