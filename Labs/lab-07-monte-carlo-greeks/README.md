# Lab 07 - A templated Monte Carlo engine: variance reduction, FD/pathwise/LR Greeks, Longstaff–Schwartz

> **Unit** - [rules/07_monte-carlo-greeks.md](../../rules/07_monte-carlo-greeks.md) · deck `Aula/class-07/class-07-monte-carlo-greeks.pdf`
> **Language** - C++ (engine) + Python (tables, plots) · **Model course** - Columbia IEOR E4703 (Haugh) blocks (2)–(4) and (6) "Greeks via MC"; NYU FRE 6931 (Capriotti) "risk in MC"

## Goal
Build a policy-based MC engine (payoff × model × path generator × estimator), multithreaded with `std::thread`, and use it to compare **three families of simulation Greeks** — bump-and-revalue (with and without common random numbers), pathwise, likelihood ratio — for delta, gamma and vega of a European call, a digital call and a down-and-out call. Price an American put by Longstaff–Schwartz.

## Setup
- C++: `Labs/qlib/include/qlib/mc.hpp` (engine, running-statistics accumulator, chunked threading) and `Labs/qlib/include/qlib/lsm.hpp`; tests `tests/test_mc.cpp`, `tests/test_lsm.cpp` registered with `add_test`. Reuse `paths.hpp` (Lab 03), `rng.hpp` (Lab 04), `black_scholes.hpp` (control variate and reference values), `fd_pde.hpp` (Lab 05 American put reference).
- Build/test (MinGW g++ from MSYS2 first on `PATH`; build `Release` for timings):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles" -DCMAKE_BUILD_TYPE=Release
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```
- Python: `Labs/lab-07-monte-carlo-greeks/lab-07-monte-carlo-greeks.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory) for the tables and plots (via `qlib_py` from Lab 06, or CSV output).

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Synthetic | — | GBM, $S_0=K=100$, $\sigma=0.2$, $r=0.03$, $T=1$; barrier $B=90$ monitored on 50 dates | in code |

## Tasks
1. **Engine.** `run_mc<Model, Payoff, Paths, Stat>(...)` returning mean, standard error and path count; chunked parallelism with one seeded stream per chunk; result independent of the thread count (test it).
2. **Variance reduction.** For the call and an arithmetic Asian: plain, antithetic, control variate ($S_T$; geometric Asian for the Asian), stratified terminal value, importance sampling for a deep-OTM call. Report variance-reduction factors.
3. **Greeks, three ways.** For each payoff × Greek (delta, gamma, vega):
   - FD central bump **without CRN** and **with CRN**, for $h\in\{10^{-1},10^{-2},10^{-3},10^{-4}\}\cdot S_0$;
   - **pathwise** (delta, vega; gamma only where it exists);
   - **likelihood ratio** (scores from the rule file; for the barrier, product of per-step transition scores).
   Reference values: analytic BS for call and digital; for the barrier, a high-accuracy run or the continuous-barrier formula with the discrete-monitoring correction (Unit 3).
4. **Table.** For each estimator × payoff × Greek: bias vs reference, variance per path, CPU time per path, and **work-normalised RMSE** (RMSE at a fixed CPU budget).
5. **Longstaff–Schwartz.** American put, 50 exercise dates, basis $\{1,S,S^2\}$ and Laguerre; fit the rule on one set of paths, price on an independent set; compare with the Unit 5 PDE price.
6. **Scaling.** Speed-up vs threads $1,2,4,\dots$ up to the core count.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Estimator table | complete for every estimator × payoff × Greek, with the expected pattern: pathwise fails (zero/biased) for the digital, LR has the highest variance, FD without CRN blows up as $h\to0$ | paths, seed |
| LSM put | within 2 standard errors of the Unit 5 PDE price | basis, paths, exercise dates |
| Parallel speed-up | $\ge0.7\times$ number of cores | **hardware** (report CPU model, cores, compiler flags) |
| Thread-count independence | identical results for 1 and $k$ threads (test) | chunking scheme |
| Tests | `ctest` passes | compiler |

## Deliverable
`mc.hpp`, `lsm.hpp` and tests passing; the notebook with the variance-reduction table, the Greeks table, plots of FD variance vs $h$ (with/without CRN), the LSM comparison and the speed-up curve with the hardware stated.

## Readings
GL ch. 1–2, ch. 4, ch. 7 (7.1–7.3), ch. 8 (8.6); JÄ "Variance reduction techniques" and "Greeks"; Haugh E4703 notes (variance reduction; Estimating the Greeks); HI "Monte Carlo Simulation" and "Valuation of American Options by Simulation"; HU 21.6–21.7, 27.8; AM ch. 9 and ch. 20; DU ch. 28–29, 31–32.
