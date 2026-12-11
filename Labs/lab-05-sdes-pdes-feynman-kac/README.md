# Lab 05 - SDE discretisation orders and finite-difference PDEs (Crank–Nicolson, American put)

> **Unit** - [rules/05_sdes-pdes-feynman-kac.md](../../rules/05_sdes-pdes-feynman-kac.md) · deck `Aula/class-05/class-05-sdes-pdes-feynman-kac.pdf`
> **Language** - C++ (engines, tests) + Python (plots, slope fits) · **Model course** - NYU FRE-GY 6233 weeks 6 and 9; Columbia IEOR E4703 (Haugh) block (5)

## Goal
(a) Implement Euler and Milstein for GBM and CIR (full truncation) and **measure** strong and weak convergence orders. (b) Solve the Black–Scholes PDE by Crank–Nicolson and the American put as a linear complementarity problem (PSOR and Brennan–Schwartz); match the Unit 1 tree.

## Setup
- C++: `Labs/qlib/include/qlib/sde.hpp` (Euler, Milstein, CIR full truncation) and `Labs/qlib/include/qlib/fd_pde.hpp` (Thomas solver, Crank–Nicolson with Rannacher start, PSOR, Brennan–Schwartz); tests `tests/test_sde.cpp`, `tests/test_fd_pde.cpp`, each registered with `add_test`.
- Build/test (MinGW g++ from MSYS2 first on `PATH`):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```
- Python: `Labs/lab-05-sdes-pdes-feynman-kac/lab-05-sdes-pdes-feynman-kac.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory) reads CSV output of the C++ runs and fits slopes. Normals come from `rng.hpp` (Lab 04).

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Synthetic | — | GBM ($\mu,\sigma$), CIR ($\kappa,\theta,\sigma$, with and without the Feller condition), BS put parameters | in code |

## Tasks
1. **Strong order.** GBM with exact solution: simulate the finest grid ($2^{10}$ steps), aggregate increments to coarser grids on the same paths, compute $\mathbb E|X_T-\hat X_T|$ for Euler and Milstein at $h=T/2^\ell$.
2. **Weak order.** Compute $|\mathbb E[\hat X_T]-S_0e^{\mu T}|$ and a call-payoff weak error; use enough paths (or a Richardson pair) that MC error is well below the bias.
3. **CIR.** Euler with full truncation; Milstein variant; compare $\mathbb E[r_T]$ with the exact mean $\theta+(r_0-\theta)e^{-\kappa T}$ and the bond price $\mathbb E[e^{-\int r}]$ with the CIR closed form; repeat with $2\kappa\theta<\sigma^2$.
4. **Crank–Nicolson.** European put in $x=\ln S$, uniform grid, two Rannacher (implicit) start steps; error vs `qlib::black_scholes` on grids $(M,N)=(50,50)\to(1600,1600)$ refined together.
5. **American put.** PSOR (tolerance and $\omega$ reported) and Brennan–Schwartz on the same grid; record the exercise boundary $S^*(t)$; compare price and boundary with `qlib::crr(..., American, ...)` at $N=5000$ (Lab 01).
6. **Slopes.** Fit log-log slopes in Python for every error series; plot with reference lines.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Strong slope | Euler $\approx0.5$, Milstein $\approx1.0$ (fitted) | paths, same-path coupling |
| Weak slope | Euler $\approx1.0$ (fitted) | MC error well below bias |
| CN error | $O(\Delta t^2+\Delta S^2)$ on a log-log plot (slope $\approx-2$ when both are refined together) | Rannacher start, strike placement |
| American put | PDE price matches the Unit 1 tree to $10^{-3}$ | grid size, $S_{\max}$ |
| Tests | `ctest` passes | compiler |

## Deliverable
`sde.hpp`, `fd_pde.hpp` and their tests passing; the notebook with the four convergence plots, the CIR table and the exercise-boundary plot (PDE vs tree).

## Readings
S-II ch. 6 and ch. 8; AR ch. 7 (7.4) and ch. 8; ØK ch. 5, 7, 8, 10; ST ch. 9, 11, 15; KS ch. 4–5; GL ch. 6; JÄ "Process driven sampling"; HU 21.8; DU ch. 20–21; SC ch. 5.
