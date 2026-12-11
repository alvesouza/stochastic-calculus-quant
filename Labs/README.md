# Labs

Sixteen labs, one per unit. Each `lab-NN-<slug>/README.md` states the goal, data source (with URL), tasks, a
**pass/fail numeric target** and the deliverable. Two layers:

- **C++ library `qlib/`** (C++20, CMake, CTest; header-only to start): grows unit by unit. From Unit 6 it is
  also a Python module (`qlib_py`, pybind11), so notebooks can call the C++ pricers.
- **Python research layer**: one Jupyter notebook per lab for data, estimation, plots and Bayesian work.

## Index

| Lab | Unit | Language | C++ added to `qlib/` | Target (short) |
|---|---|---|---|---|
| [01](lab-01-binomial-american/README.md) | Binomial model, American exercise | C++ | `binomial.hpp` | European within 1e-3 of BS at N=2000; O(1/N) convergence plot; exercise boundary |
| [02](lab-02-probability-martingales-implied-rate/README.md) | Martingales; **implied risk-free rate** | Python | — | implied zero curve from SPX parity/boxes with SEs; spreads in bp vs T-bills and SOFR |
| [03](lab-03-brownian-motion-paths/README.md) | Brownian motion, path construction | Python → C++ | `paths.hpp` | covariance within 1% of $\min(s,t)$; QV error $\propto n^{-1/2}$; reflection-principle check within 3 SE |
| [04](lab-04-ito-calculus/README.md) | Itô calculus | Python + C++ | `rng.hpp` | Itô–Stratonovich gap vs $T/2$; isometry error < 1% at $10^6$ paths; reproducible RNG streams |
| [05](lab-05-sdes-pdes-feynman-kac/README.md) | SDEs, PDEs, Feynman–Kac | C++ | `sde.hpp`, `fd_pde.hpp` | strong/weak slopes (Euler ≈ 0.5/1.0, Milstein ≈ 1.0); CN error $O(\Delta t^2+\Delta S^2)$; American put vs tree to 1e-3 |
| [06](lab-06-girsanov-bsm-greeks/README.md) | BSM; **analytic and higher-order Greeks** | C++ + Python | extends `black_scholes.hpp`; `python/bindings.cpp` | every Greek vs central FD to 1e-6; hedging P&L std slope $-1/2 \pm 0.05$; IV round trip 1e-10 |
| [07](lab-07-monte-carlo-greeks/README.md) | MC; **FD+CRN, pathwise, likelihood-ratio Greeks**; LSM | C++ | `mc.hpp`, `lsm.hpp` | variance/RMSE table per estimator × payoff; LSM within 2 SE of PDE; speed-up ≥ 0.7 × cores |
| [08](lab-08-aad/README.md) | **AAD Greeks** | C++ | `aad.hpp` | adjoint vs FD to 1e-6; adjoint/price cost ≤ 5, flat from 10 to 500 inputs |
| [09](lab-09-quasi-monte-carlo/README.md) | **QMC: Halton, Sobol, scrambling, bridge/PCA, RQMC error bars** | Python → C++ | `sobol.hpp` | RMSE slopes (MC ≈ −0.5, RQMC+bridge/PCA steeper); effective dimension; C++ Sobol = scipy bit for bit |
| [10](lab-10-numeraire-fx-quanto/README.md) | Numeraire, **FX, quanto, CIP / cupom cambial** | Python + C++ | `fx.hpp` | cupom − SOFR spread in bp; GK vs MC within 2 SE; quanto factor to 3 s.f. |
| [11](lab-11-fx-smile-greeks/README.md) | **FX smile, RR/BF, FX vega/vanna/volga** | Python | — | strike-from-delta round trip 1e-10; strangle repricing < 0.01 vol pt; no butterfly arbitrage |
| [12](lab-12-yield-curve-risk-free/README.md) | **Yield curve, risk-free rate, DV01, key-rate deltas** | C++ + Python | `curve.hpp` | instruments reprice < 0.01 bp; key-rate sum = DV01 within 0.5%; AAD vs bump 1e-6; DI1 vs B3 < 0.1 bp |
| [13](lab-13-term-structure-estimation/README.md) | **NS/Svensson, Diebold–Li, Vasicek/CIR by MLE and Kalman** | Python | — | RMSE vs GSW; forecast RMSE vs random walk (Diebold–Mariano); Kalman vs brute-force likelihood to 1e-8 |
| [14](lab-14-short-rate-hjm-lmm/README.md) | **HW tree, LMM, caps/swaptions, vega buckets** | C++ | `hull_white.hpp`, `lmm.hpp` | HW tree vs analytic ZCB 1e-8; caplets vs Black within 2 SE; vega-bucket heat map |
| [15](lab-15-local-stoch-vol-jumps/README.md) | Local vol, Heston, jumps | Python + C++ | `heston.hpp` | calibration RMSE in vol pts; Fourier vs MC within 2 SE; LV vs SV barrier gap |
| [16](lab-16-bayesian-capstone/README.md) | **Bayesian calibration, particle filter, PMMH** | Python + C++ | likelihood kernels in `qlib_py`; pip packaging | R-hat < 1.01, ESS > 400; PF log-lik variance ≈ 1; 90% predictive coverage |

## Build the C++ library

Requirements: CMake ≥ 3.20 and a C++20 compiler. On this machine: MSYS2 MinGW-w64 g++ (put
`D:\Programas\msys64\mingw64\bin` **first** on `PATH`, ahead of Git's own `mingw64`, or the compiler's helper
programs fail silently); CMake is not installed system-wide, `python -m pip install cmake` into a venv works.

```bash
cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
cmake --build Labs/qlib/build
ctest --test-dir Labs/qlib/build --output-on-failure
```

Current content: `include/qlib/black_scholes.hpp` (price, delta, gamma, vega, theta, rho for calls and puts,
with dividend/foreign yield $q$) and `tests/test_black_scholes.cpp` (put–call parity to 1e-12; every Greek against
a central finite difference to 1e-6). Verified 2026-12-11 with g++ 15.2.0 (MSYS2) and CMake 4.5.1: build OK,
1/1 test passed. Each later lab adds one header and one test registered with `add_test` in `qlib/CMakeLists.txt`.
`build/` is gitignored.

## Python environment

```bash
python -m venv .venv && .venv/Scripts/activate        # Windows; source .venv/bin/activate elsewhere
python -m pip install -r Labs/requirements.txt
```

`requirements.txt` explains the PPL choice (NumPyro over PyMC). Notebooks live in their lab directory as
`lab-NN-<slug>.ipynb`; data are cached in `lab-NN-<slug>/data/`.

## Project commands for the Python labs

`/lab`, `/lab-init` and `/lab-data` apply to the Python notebooks (not to the C++ part):

- `/lab-init lab-NN-<slug>`: scaffold the notebook (the command defaults to `Notebooks/<slug>/`; point it at the lab
  directory).
- `/lab-data`: fetch and cache **FRED** series (SOFR, DGS*, DEXUSEU, DEXBZUS, SP500) and **BCB SGS** series (CDI,
  Selic, PTAX; codes confirmed at download time) with provenance, so notebooks run offline.
- `/lab`: plan, write, run and verify a full notebook against an independent path.

Data that `/lab-data` does not cover (Treasury par yields, NY Fed SOFR API, ECB €STR, Fed GSW, B3 DI1 settlements,
option snapshots) are downloaded by the notebook's own data cell into `data/`, with the URL and date recorded.
