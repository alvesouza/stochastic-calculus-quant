# Lab 09 - Quasi-Monte Carlo: Halton, Sobol, scrambling, bridge/PCA and effective dimension

> **Unit** - [rules/09_quasi-monte-carlo.md](../../rules/09_quasi-monte-carlo.md) · deck `Aula/class-09/class-09-quasi-monte-carlo.pdf`
> **Language** - Python (`scipy.stats.qmc`), then C++ (`qlib/sobol.hpp`) · **Model course** - Haugh IEOR E4703 block (8) (QMC/LDS); Oxford QMC lectures (Giles/Reisinger)

## Goal
Measure, not assume, how much QMC beats MC for path-dependent payoffs. Compare plain MC, Halton, Sobol and **scrambled** Sobol (randomised QMC with honest error bars), each with three path constructions (incremental, **Brownian bridge**, **PCA**), and explain the differences through the **effective dimension**. Then port the Sobol generator to C++ and prove it equals scipy bit for bit.

## Setup
- Notebook: `Labs/lab-09-quasi-monte-carlo/lab-09-quasi-monte-carlo.ipynb` (`/lab-init` creates projects under `Notebooks/<slug>/` by default; point it at this directory).
- Reuse the three path builders from Lab 03 (`PathGenerator`: incremental/Cholesky, bridge, PCA) and the BS pricer from `qlib` (via `qlib_py`, Lab 06) for control values.
- C++: add `Labs/qlib/include/qlib/sobol.hpp` and `Labs/qlib/tests/test_sobol.cpp`; register the test in `Labs/qlib/CMakeLists.txt`. Export the reference points from scipy to `Labs/qlib/tests/data/sobol_ref.csv` (unscrambled, `scramble=False`, first $2^{10}$ points in $d=32$).
- Build (MSYS2 MinGW g++ first on `PATH`):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| none (synthetic GBM) | — | $S_0=100$, $r=0.03$, $\sigma=0.2$, $T=1$ | — |
| Joe–Kuo direction numbers | <https://web.maths.unsw.edu.au/~fkuo/sobol/> (Kuo's page, URL not re-checked in this build; scipy ships the same Joe–Kuo table) | primitive polynomials and initial $m_{j,k}$ | download `new-joe-kuo-6.21201` once into `Labs/qlib/tests/data/` (or read scipy's table) |

## Tasks
1. **Point sets.** Plot pairwise projections $(x_j,x_{j+1})$ for $j=1,2,29,30$ with $N=1024$: i.i.d. uniforms, Halton (unscrambled and scrambled, `qmc.Halton`), Sobol (unscrambled, Owen-scrambled). Compute `qmc.discrepancy` (centred $L_2$) for each in $d=2,8,32$.
2. **Payoffs.** (a) Arithmetic-average Asian call, monitored at $d=64$ and $d=256$ dates, strike 100; (b) a 32-asset basket call (equal weights, pairwise correlation 0.3, Cholesky factor); (c) the geometric-average Asian (closed form) as a control/benchmark; (d) a digital on the Asian average to show the effect of a discontinuity.
3. **Estimators.** For $N=2^{8},\dots,2^{16}$: plain MC; Halton (scrambled); Sobol+incremental; Sobol+Brownian bridge; Sobol+PCA. For every randomised method use **$R=32$ independent replicates** (different seeds) and report $\bar I\pm t_{31,0.975}\,s/\sqrt{32}$.
4. **Convergence.** RMSE vs $N$ against the reference (the geometric Asian has an exact price; for the arithmetic Asian and the basket use a long RQMC run, reported with its own error bar). Fit log-log slopes by OLS.
5. **Variance-reduction factor.** $\text{VRF}=\widehat{\text{Var}}_{\text{MC}}/\widehat{\text{Var}}_{\text{RQMC}}$ at each $N$, and a work-normalised version (divide by measured wall time per path; PCA costs $O(d^2)$).
6. **Effective dimension.** For the $d=64$ Asian under each construction, estimate the share of variance carried by the first $k$ coordinates: (i) PCA eigenvalue shares; (ii) truncation-dimension estimate with the first-order/closed-set Sobol' indices (Jansen or Saltelli estimator) on coordinates $1..k$; report $d_T$ at $p=0.99$.
7. **C++ port.** Gray-code Sobol in `qlib::Sobol` reading Joe–Kuo direction numbers; test that the first $2^{10}$ points in $d=32$ (including the initial point $0$, which scipy's unscrambled sequence returns first) equal scipy's unscrambled points bit for bit (compare `uint32` integers, not doubles). Add a digital-shift randomisation and check its mean over replicates.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| MC slope | fitted log-log RMSE slope ≈ $-0.5$ | seed, $N$ range |
| RQMC + bridge/PCA slope | steeper than MC, around $-0.8$ to $-1$, **reported as fitted** (Asian $d=64,256$; basket) | payoff smoothness, $d$ |
| RQMC error bars | each reported with $R=32$ replicates; true value inside the 95% t-interval for the geometric Asian at every $N$ | seeds |
| VRF table | table of VRF (raw and work-normalised) for each method × payoff × $N$ | CPU (timings) |
| Effective dimension | share of variance in the first $k$ coordinates reported for incremental, bridge and PCA | — |
| C++ Sobol | first $2^{10}$ points in $d=32$ equal scipy unscrambled points bit for bit; `ctest` passes | scipy version (direction-number table) |

## Deliverable
The notebook (runs top to bottom offline), `sobol.hpp` + `test_sobol.cpp` passing in CTest, and a one-page summary: the convergence plot, the VRF table, the effective-dimension table, and two sentences on why the digital behaves differently.

## Readings
Glasserman ch. 5 (5.1–5.5) and 3.1; Jäckel "Low-discrepancy numbers" and "Path construction" (in "Variance reduction techniques"); Oxford QMC lectures (links in the rule file); Haugh E4703 "Other Topics" slides.
