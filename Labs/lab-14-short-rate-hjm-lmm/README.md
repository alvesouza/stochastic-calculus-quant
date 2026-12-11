# Lab 14 - Hull–White tree, LMM Monte Carlo, Bermudan swaptions and rates vega buckets

> **Unit** - [rules/14_short-rate-hjm-lmm.md](../../rules/14_short-rate-hjm-lmm.md) · deck `Aula/class-14/class-14-short-rate-hjm-lmm.pdf`
> **Language** - C++ (`qlib/hull_white.hpp`, `qlib/lmm.hpp`) + Python (calibration driver, plots) · **Model course** - Capriotti, Columbia IEOR E4724; NYU FRE-GY 7851

## Goal
Price rates options with the two workhorse model families on the Lab 12 curve: a Hull–White trinomial tree calibrated to a co-terminal swaption strip, and an LMM Monte Carlo (predictor–corrector) for caps and a Bermudan swaption by Longstaff–Schwartz. Produce the **vega buckets** (expiry × tenor) by bump-and-recalibrate and by AAD (Lab 08).

## Setup
- C++: `Labs/qlib/include/qlib/hull_white.hpp` (x-tree, $j_{\max}$ branching switch, $\alpha_i$ by forward induction, analytic ZCB and ZCB option), `Labs/qlib/include/qlib/lmm.hpp` (forwards, piecewise-constant vols, exponential correlation $\rho_{jk}=e^{-\beta|T_j-T_k|}$ with PCA factor reduction, spot-measure predictor–corrector in log space), reuse `mc.hpp`/`lsm.hpp` (Lab 07) and `aad.hpp` (Lab 08). Tests: `Labs/qlib/tests/test_hull_white.cpp`, `test_lmm.cpp`.
- Python driver: `Labs/lab-14-short-rate-hjm-lmm/lab-14-short-rate-hjm-lmm.ipynb` (point `/lab-init` at this directory) calling `qlib_py`.
- Build: `cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"`, `cmake --build Labs/qlib/build`, `ctest --test-dir Labs/qlib/build --output-on-failure`.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Discount/projection curve | Lab 12 output | OIS curve (and a projection curve) | read `Labs/lab-12-yield-curve-risk-free/data/` outputs |
| Cap and swaption vol grids | **no free source found** | normal or lognormal vols by expiry × tenor | type a textbook grid into `data/vols.csv` with page citation: Pelsser ch. 10, or Jäckel "Calibration to European swaptions" |

## Tasks
1. **Black and Bachelier** caplet/swaption pricers (Python and C++), with implied-vol inversion; check put–call (payer–receiver) parity.
2. **Hull–White analytics**: $B$, $A$, $P(t,T)$, ZB option, Jamshidian swaption.
3. **Trinomial tree** (Pelsser 5.3): build, fit $\alpha_i$ to $P(0,t)$, price ZCBs and ZB options; then European swaptions on the tree.
4. **Calibration**: $(a,\sigma)$ (or piecewise-constant $\sigma(t)$) to a co-terminal swaption strip (e.g. 1Y×9Y, 2Y×8Y, …, 9Y×1Y) by least squares in normal-vol bp.
5. **Bermudan swaption on the tree** (exercise on the co-terminal dates) as a benchmark.
6. **LMM**: semi-annual forwards to 10Y; piecewise-constant vols from caplets; correlation with $\beta$ chosen; 2–3 factors by PCA. Price caplets by MC and compare with Black. Price the Bermudan by LSM (regression on swap rate and annuity; separate pricing paths) → lower bound.
7. **Vega buckets**: bump each swaption vol node 1 bp (normal), recalibrate, reprice the Bermudan → heat map $\partial V/\partial\sigma_{e,t}$; then the same through AAD + implicit function theorem; correlation sensitivity $\partial V/\partial\beta$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| HW tree ZCBs | tree ZCB prices match the analytic formula to $10^{-8}$ | time step, curve interpolation |
| Calibration | calibration RMSE reported in bp of normal vol | vol grid, model flexibility |
| LMM caplets | reprice Black within 2 SE | paths, time step |
| Bermudan | a lower bound by LSM (out-of-sample paths), compared with the HW-tree Bermudan | basis functions |
| Vega buckets | heat map (expiry × tenor) by bump and by AAD; agreement reported | — |
| Tests | `ctest` passes | — |

## Deliverable
`hull_white.hpp`, `lmm.hpp`, tests passing; notebook with calibration fit plot, Bermudan table (tree vs LSM lower bound, with SE), the vega heat map and a paragraph on why the risk concentrates where it does.

## Readings
Pelsser ch. 4, 5 (5.3), 8, 9, 11; Hull 9th Global ch. 29, 31, 32; Shreve II ch. 10 (10.3, 10.4); Baxter–Rennie ch. 5; Jarrow ch. 14–15; Glasserman 3.3, 3.4, 3.6–3.7; Jäckel "Monte Carlo in the BGM/J framework"; Schlögl ch. 8; Henrard ch. 7 (7.9), App. A; Nawalkha–Soto–Beliaeva ch. 8; Carreira–Brostowicz ch. 7.
