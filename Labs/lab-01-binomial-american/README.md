# Lab 01 - Binomial trees, American exercise, and the `qlib` skeleton

> **Unit** - [rules/01_binomial-american.md](../../rules/01_binomial-american.md) · deck `Aula/class-01/class-01-binomial-american.pdf`
> **Language** - C++ (engine, tests) + Python (plots) · **Model course** - Columbia IEOR E4706 (Haugh) blocks (1)–(2)

## Goal
Set up the course's C++ pricing library `qlib` (CMake, CTest) and add a recombining-tree engine (CRR and Jarrow–Rudd) for European and American calls and puts, with continuous and discrete dividends. Show convergence to Black–Scholes and draw the American-put exercise boundary.

## Setup
- Add `Labs/qlib/include/qlib/binomial.hpp` and `Labs/qlib/tests/test_binomial.cpp`; register the test in `Labs/qlib/CMakeLists.txt`:
  ```cmake
  add_executable(test_binomial tests/test_binomial.cpp)
  target_link_libraries(test_binomial PRIVATE qlib)
  add_test(NAME binomial COMMAND test_binomial)
  ```
- Build and test (MinGW g++ from MSYS2 first on `PATH`; CMake ≥ 3.20):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```
- Plots: a small notebook `Labs/lab-01-binomial-american/lab-01-binomial-american.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory). Either call a tiny CLI that prints CSV, or re-implement the tree in NumPy (rule file snippet) and compare outputs.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Synthetic | — | $S_0,K,r,q,\sigma,T$ grids | in code |
| FRED SP500 (optional demo) | <https://fred.stlouisfed.org/series/SP500> | one spot level for a realistic example | `/lab-data` FRED `SP500`, cached to `data/` |

## Tasks
1. Implement `qlib::crr(OptionType, Exercise, BSInputs, N)` and `qlib::jarrow_rudd(...)` with in-place backward induction ($O(N^2)$ time, $O(N)$ memory). Assert $0<\tilde p<1$.
2. Add the American max at every node. Add a proportional dividend at a given date and a known cash dividend via the "$S-\mathrm{PV}(D)$" tree (HU ch. 21).
3. Unit tests: (a) European tree vs `qlib::black_scholes` at $N=2000$; (b) American call = European call when $q=0$, $r>0$; (c) American put $\ge$ European put and $\ge$ intrinsic; (d) put–call parity of the European tree prices to round-off.
4. Convergence study: European call error vs $N\in\{10,\dots,5000\}$ for CRR and JR; log-log plot; show the odd/even oscillation and the effect of averaging $N$ and $N+1$.
5. Exercise boundary: for each time step record the largest node where exercising is optimal; plot $S^*(t)$ for $N=1000$ and two volatilities.
6. Delta and gamma from the first two tree levels (no re-pricing); compare with BS analytic values.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| European tree vs BS, $N=2000$ | absolute error $<10^{-3}$ | parameters ($S=K=100$, $\sigma=0.2$, $T=1$ suggested) |
| Convergence plot | log-log slope of the error envelope $\approx-1$ ($O(1/N)$), odd/even oscillation visible | none (deterministic) |
| American-put boundary | monotone increasing in $t$, tending to $K$ at expiry | grid size $N$ |
| Unit tests | `ctest` reports 100% passed | compiler (C++20) |

## Deliverable
`binomial.hpp` + `test_binomial.cpp` passing in `ctest`; the notebook with the convergence plot, the boundary plot and a short paragraph on why the oscillation occurs.

## Readings
S-I ch. 1 and ch. 4 (with the S-I Solution Manual); BR ch. 2; HU ch. 13 and 21.1–21.4; JO ch. 2; C++: AM ch. 1–6, SC ch. 3, DU ch. 11–12.
