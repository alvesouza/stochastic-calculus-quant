# Lab 04 - Itô vs Stratonovich, the Itô isometry, and a reproducible RNG layer

> **Unit** - [rules/04_ito-calculus.md](../../rules/04_ito-calculus.md) · deck `Aula/class-04/class-04-ito-calculus.pdf`
> **Language** - Python (part a) + C++ (part b) · **Model course** - Columbia IEOR E4707 (Haugh) T2; NYU FRE-GY 6233 week 3

## Goal
(a) Verify numerically $\int_0^TW\,dW=\tfrac12(W_T^2-T)$ and the Itô isometry, and show that left-point (Itô) and midpoint (Stratonovich) Riemann sums converge to different limits. (b) Give `qlib` a seeded, reproducible random-number layer: `std::mt19937_64` uniforms mapped to normals by an inverse CDF, one uniform per normal (required later for QMC and common random numbers).

## Setup
- Python: `Labs/lab-04-ito-calculus/lab-04-ito-calculus.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory).
- C++: `Labs/qlib/include/qlib/rng.hpp` (`qlib::inv_norm`, `qlib::NormalStream`) and `Labs/qlib/tests/test_rng.cpp`, registered with `add_test(NAME rng COMMAND test_rng)`.
- Build/test (MinGW g++ from MSYS2 first on `PATH`):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Synthetic | — | Brownian increments; $T\in\{0.5,1,2,4\}$ | `numpy.random.default_rng(seed)` |

## Tasks
1. **Itô vs Stratonovich.** For $T\in\{0.5,1,2,4\}$ and $n\in\{10,100,1000\}$ steps, compute the left-point sum $\sum W_{t_j}\Delta W_j$ and the midpoint sum $\sum\tfrac12(W_{t_j}+W_{t_{j+1}})\Delta W_j$ on the same paths. Tabulate the mean gap against $T/2$ and the pathwise error of the Itô sum against $\tfrac12(W_T^2-T)$.
2. **Isometry.** For $\Delta_t=W_t$ and for $\Delta_t=\sin(W_t)$, compare $\mathbb E[(\int\Delta\,dW)^2]$ with $\mathbb E\int\Delta^2dt$ at $10^6$ paths; report relative errors with MC standard errors.
3. **Martingale check.** Show that the Itô sum has mean $\approx0$ for every $T$ and the Stratonovich sum has mean $\approx T/2$.
4. **Inverse normal (C++).** Implement `inv_norm(u)` (rational approximation plus one Halley refinement step). Test: $\Phi(\texttt{inv\_norm}(u))=u$ to near machine precision on a grid of $u\in(10^{-12},1-10^{-12})$, using `qlib::norm_cdf` from `black_scholes.hpp`.
5. **Stream (C++).** `NormalStream(seed)`: uniforms in the open interval $(0,1)$ from the top 53 bits; one uniform → one normal. Tests: (i) the first $10^6$ normals of seed 42 have mean, variance, skewness and kurtosis within 4 standard errors of $0,1,0,3$; (ii) a Kolmogorov–Smirnov statistic below the 1% critical value; (iii) two streams with the same seed are bitwise identical; (iv) the stream is identical across Debug/Release builds.
6. **Cross-check from Python.** Dump the first 1000 normals for seed 42 to CSV and run `scipy.stats.kstest` on a longer dump.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Itô–Stratonovich gap table | mean gap matches $T/2$ within 3 MC standard errors for every $T$ | paths, $n$ |
| Isometry | relative error below 1% at $10^6$ paths | seed, integrand |
| RNG moments and KS | moments within 4 se; KS below the 1% critical value | seed |
| Reproducibility | bitwise-identical streams from a fixed seed (test passes in `ctest`) | compiler flags must not enable `-ffast-math` |

## Deliverable
The notebook (gap table, isometry table, histogram of the two sums), `rng.hpp` + `test_rng.cpp` passing.

## Readings
S-II ch. 4 (4.1–4.4, 4.6) with the S-II Solution Manual ch. 4; AR ch. 5–6; ØK ch. 3–4; ST ch. 6–8; KL ch. 4; KS ch. 3; HU ch. 14; JÄ "Pseudo-random numbers" and "Non-uniform variates"; DU ch. 26.
