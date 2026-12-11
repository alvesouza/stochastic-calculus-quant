# Lab 03 - Brownian paths three ways: incremental, Brownian bridge, PCA

> **Unit** - [rules/03_brownian-motion-paths.md](../../rules/03_brownian-motion-paths.md) · deck `Aula/class-03/class-03-brownian-motion-paths.pdf`
> **Language** - Python first, then C++ · **Model course** - Columbia IEOR E4707 (Haugh) T2; E4703 block (1); NYU FRE-GY 6233 weeks 1–2

## Goal
Implement three path builders behind one `PathGenerator` interface — incremental (equivalently Cholesky of $\min(s,t)$), **Brownian bridge** and **PCA** — and check each against theory: covariance, quadratic variation, the reflection-principle maximum, and how much variance the first $k$ normals carry. These builders are reused unchanged in Unit 7 (MC) and Unit 9 (QMC).

## Setup
- Python: `Labs/lab-03-brownian-motion-paths/lab-03-brownian-motion-paths.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory).
- C++: `Labs/qlib/include/qlib/paths.hpp` (`PathGenerator` with `Incremental`, `BrownianBridge`, `Pca`) and `Labs/qlib/tests/test_paths.cpp`, registered with `add_test(NAME paths COMMAND test_paths)`.
- Build/test (MinGW g++ from MSYS2 first on `PATH`):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```
- The Unit 4 RNG (`rng.hpp`) is not ready yet: in C++ use `std::mt19937_64` + `std::normal_distribution` for now, or feed normals generated in Python.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Synthetic | — | standard normals, $T=1$, $n=2^m$ steps | `numpy.random.default_rng(seed)` |

## Tasks
1. **Builders.** `incremental(Z, dt)`, `bridge(Z, T)` (dyadic order: $W_T$, then $W_{T/2}$, …), `pca(Z, A)` with $AA^\top=C$, $C_{ij}=\min(t_i,t_j)$; also implement the closed-form eigenpairs from GL 3.1 and check them against `numpy.linalg.eigh`.
2. **Covariance check.** With $10^6$ paths and $n=16$, compare the empirical covariance matrix with $\min(t_i,t_j)$ for all three builders (entry-wise relative error).
3. **Quadratic variation.** For one long path and $n\in\{2^4,\dots,2^{16}\}$, compute $\sum(\Delta W)^2$; over many paths estimate $\mathbb E|QV_n-T|$ and fit its slope against $n$ on log-log axes.
4. **Running maximum.** Estimate $\mathbb P(\max_kW_{t_k}>a)$ for $a=1$, $T=1$ on grids $n=16,64,256$. Compare with $2(1-\Phi(a/\sqrt T))$ raw and with the discrete-monitoring correction (barrier shifted by $0.5826\sqrt{\Delta t}$, GL 6.4).
5. **Variance captured.** For $n=64$ and $n=256$ plot the share of $\sum_i\mathrm{Var}(W_{t_i})$ explained by the first $k$ normals for incremental, bridge and PCA (PCA: $\sum_{j\le k}\lambda_j/\sum_j\lambda_j$; bridge and incremental: compute from the columns of their linear maps $W=AZ$).
6. **Port to C++.** Same three builders in `paths.hpp`; the test checks that, for a fixed matrix of normals, C++ and the Python reference agree to $10^{-12}$, and that each builder's implied $A$ satisfies $AA^\top=C$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Empirical covariance | within 1% of $\min(s,t)$ (all entries, all three builders) | $10^6$ paths, seed |
| Realised QV error | falls as $n^{-1/2}$ (fitted slope $\approx-0.5$) | number of paths per $n$ |
| Running maximum | simulated $\mathbb P(\max W>a)$ within 3 standard errors of $2(1-\Phi(a/\sqrt T))$ after the discrete-monitoring correction | grid $n$, paths |
| Variance-captured plot | PCA curve on top, bridge close below, incremental far below for small $k$ | none |
| C++ tests | `ctest` passes; $AA^\top=C$ to $10^{-12}$ | compiler |

## Deliverable
The notebook (four figures: covariance error heat map, QV slope, maximum probability vs $n$ with and without correction, variance captured vs $k$), `paths.hpp` + `test_paths.cpp` passing.

## Readings
S-II ch. 3 (3.1–3.7) and 4.7; GL 3.1 and 6.4; AR ch. 2–3; KL ch. 3; ST ch. 3 and ch. 5; KS ch. 2; BR ch. 3.
