# Lab 08 - A minimal reverse-mode AAD tape: basket Greeks at the cost of a few prices

> **Unit** - [rules/08_aad.md](../../rules/08_aad.md) · deck `Aula/class-08/class-08-aad.pdf`
> **Language** - C++ (tape, engine) + Python (plots) · **Model course** - NYU FRE 6931 (Capriotti) "AD: tangent and adjoint modes", "AAD+MC", "payout regularisation"

## Goal
Write a minimal reverse-mode tape (node arena, operator-overloaded `Number`, adjoint sweep), plug it into the Unit 7 MC engine, and compute **all deltas and vegas of a basket option on up to 500 assets** in one adjoint sweep per path. Verify against finite differences and show that the **adjoint cost ÷ price cost stays flat** as the number of inputs grows while FD cost grows linearly. Later extension (after Unit 12): DV01s and key-rate deltas of the bootstrapped curve by AAD.

## Setup
- C++: `Labs/qlib/include/qlib/aad.hpp` (`qlib::aad::Number`, thread-local tape, `backward`, tape rewind/mark) and `tests/test_aad.cpp` registered with `add_test(NAME aad COMMAND test_aad)`. Template the Unit 7 model/payoff code on the number type so the same source runs with `double` and `Number`.
- Build/test (MinGW g++ from MSYS2 first on `PATH`; `Release` for timings):
  ```
  cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles" -DCMAKE_BUILD_TYPE=Release
  cmake --build Labs/qlib/build
  ctest --test-dir Labs/qlib/build --output-on-failure
  ```
- Python: `Labs/lab-08-aad/lab-08-aad.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory) for the cost plot and tables.
- Reference implementation to read (not copy): Savine's companion code <https://github.com/asavine/CompFinance>.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Synthetic | — | $d$-asset GBM basket, $d\in\{10,20,50,100,200,500\}$, equal weights, flat correlation $\rho=0.3$, per-asset vols on a grid | in code |
| Unit 12 curve (extension) | — | bootstrapped pillars and input quotes | output of Lab 12 |

## Tasks
1. **Tape.** Nodes with up to two parents and local partials; `+ - * /`, `exp`, `log`, `sqrt`, `max` (with the subgradient convention stated). Unit tests: gradients of small closed-form functions vs analytic derivatives; tape size per operation.
2. **Tangent mode check.** A dual-number type (`value, derivative`) for one input at a time; agree with the tape to $10^{-14}$.
3. **Basket call.** Price $e^{-rT}\mathbb E[(\sum_iw_iS^i_T-K)^+]$ by MC with correlated GBM (Cholesky). Per path: record, sweep, accumulate $\bar S_0^i$ and $\bar\sigma_i$, rewind. Output all $d$ deltas and $d$ vegas.
4. **Validation.** Central FD with CRN on the same paths for every input; relative agreement per Greek.
5. **Cost.** Time (i) one price with `double`, (ii) price + adjoint gradient with `Number`, (iii) FD for all $2d$ Greeks. Plot cost ratios vs $d$ on log axes; report tape memory per path (nodes × bytes per node).
6. **Digital basket.** Show that raw AAD gives zero delta; apply call-spread smoothing with $\varepsilon$ on a grid; plot bias and standard error vs $\varepsilon$.
7. **Extension (after Lab 12).** Run the curve bootstrap with `Number` inputs; DV01 and key-rate deltas by AAD (with the implicit function theorem at the Newton solution) vs bump.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Adjoint vs FD Greeks | agreement to $10^{-6}$ (relative, every delta and vega) | FD bump, CRN, paths |
| Cost ratio | adjoint cost ÷ price cost $\le5$ across 10 to 500 inputs, a flat line; FD cost grows linearly in the number of inputs | **hardware**, compiler flags (report them) |
| Tape memory | reported per path for each $d$ | implementation |
| Tests | `ctest` passes | compiler |
| Extension | AAD vs bump DV01s agree to $10^{-6}$ (Unit 12 target) | Lab 12 curve |

## Deliverable
`aad.hpp` + `test_aad.cpp` passing; the notebook with the cost-ratio plot (adjoint and FD vs $d$), the Greek agreement table, tape memory figures and the smoothing bias–variance plot.

## Readings
HE Appendix C.3; GL 7.2; Giles & Glasserman, "Smoking adjoints" (Risk, 2006); Capriotti & Giles survey <https://ar5iv.arxiv.org/html/1107.1831>; Giles AAD review <https://people.maths.ox.ac.uk/gilesm/files/AAD_Review.pdf>; Capriotti FRE 6931 outline (topic order). Missing primary text: Savine (2018), companion code free on GitHub.
