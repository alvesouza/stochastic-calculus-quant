# Lab 12 - Curve bootstrapping (Treasury, BRL DI1, SOFR/€STR OIS) and curve risk: DV01, key-rate deltas, AAD

> **Unit** - [rules/12_yield-curve-risk-free.md](../../rules/12_yield-curve-risk-free.md) · deck `Aula/class-12/class-12-yield-curve-risk-free.pdf`
> **Language** - C++ (`qlib/curve.hpp`) + Python (data, plots) · **Model course** - Capriotti, Columbia IEOR E4724; Columbia MATH GR5260 (yield-curve construction lab); NYU FRE-GY 7851

## Goal
Build a generic curve bootstrapper with pluggable interpolation, use it to estimate three **risk-free(-ish) curves** — the US Treasury zero curve, the BRL Pré curve from B3 DI1 settlements, and a SOFR/€STR OIS curve — and compute curve risk (parallel DV01, bucketed key-rate deltas, par-to-zero Jacobian transform) by bump-and-rebuild and by AAD (Lab 08).

## Setup
- C++: `Labs/qlib/include/qlib/curve.hpp` (instrument → residual → Newton on pillars; interpolation `LogLinear`, `FlatForward252`, `MonotoneConvex`), `Labs/qlib/include/qlib/calendar.hpp` (business-day count with a holiday list loaded from CSV), `Labs/qlib/tests/test_curve.cpp`. Expose `bootstrap`, `df`, `forward` and the Jacobian through `qlib_py`.
- Notebook: `Labs/lab-12-yield-curve-risk-free/lab-12-yield-curve-risk-free.ipynb` (point `/lab-init` at this directory). Data cached in `data/` via `/lab-data`.
- Build: `cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"`, `cmake --build Labs/qlib/build`, `ctest --test-dir Labs/qlib/build --output-on-failure`.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| US Treasury Daily Par Yield Curve Rates | <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve> | par yields 1M–30Y | Treasury CSV, or `/lab-data` with FRED `DGS1MO`…`DGS30` (H.15 constant-maturity yields) as an alternative |
| B3 DI1 settlements + DI x Pré reference curve | Curves Manual <https://www.b3.com.br/data/files/DF/86/34/95/4F58A8103234E0A8AC094EA8/Curves%20Manual.pdf>; `rb3` <https://mirror.linux.duke.edu/cran/web/packages/rb3/vignettes/Fetching-historical-future-rates.html> | DI1 PU/rates per maturity; B3's published DI x Pré vertices | export once via `rb3` (R) or B3 files into `data/`; record provenance |
| B3/ANBIMA holiday calendar | ANBIMA holiday list (URL to confirm) | Brazilian national holidays for $du$ | CSV in `data/holidays_br.csv` |
| SOFR / €STR fixings | NY Fed <https://www.newyorkfed.org/markets/reference-rates/sofr> (API <https://markets.newyorkfed.org/static/docs/markets-api.html>); ECB <https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/index.en.html> | overnight fixings | `/lab-data` (FRED `SOFR`; ECB portal for €STR) |
| CDI | BCB SGS <https://www3.bcb.gov.br/sgspub/> | CDI daily | `/lab-data`; series code **to be confirmed at download time** |
| OIS swap quotes | **free source unverified** | SOFR/€STR OIS par rates | fallback: curve shapes of Henrard 5.13 examples |

## Tasks
1. **Conventions** (`calendar.hpp`, tests): ACT/360, ACT/365F, 30/360, business/252 with the B3 calendar; compounding conversions. Unit-test $du$ for a few known DI1 maturities against B3's published values.
2. **Bootstrapper.** `Curve` with pillars and unknowns (log DFs); residual per instrument (deposit, OIS swap, par bond, DI1 future); Newton with a finite-difference Jacobian first, AAD Jacobian later. Stop at $|R|<10^{-12}$ in rate units.
3. **Treasury zero curve** from par yields on one date (state the compounding basis you assume after reading Treasury's methodology), under all three interpolations; plot zero and instantaneous forward curves.
4. **BRL Pré curve** from DI1 settlements with flat-forward-252; compare the vertices with B3's DI x Pré curve for the same date.
5. **OIS curve** from SOFR (and €STR) fixings for the short end plus OIS quotes if a free source is found; otherwise reproduce a Henrard 5.13 example shape and say so.
6. **Risk** for a test portfolio (a 10Y par swap, a 5Y bond, a DI1 position): parallel DV01; key-rate deltas by bumping each input quote 1 bp and re-bootstrapping; $\nabla_zV$ by AAD (Lab 08 tape) and $\nabla_qV=J^{-\top}\nabla_zV$; hedge notionals in the curve instruments.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Repricing | every input instrument reprices to < 0.01 bp | — |
| Interpolation | forward-curve plots under three interpolations | date chosen |
| Key rates | key-rate deltas sum to parallel DV01 within 0.5% | bump size, interpolation |
| AAD vs bump | agreement to $10^{-6}$ (relative) | — |
| DI1 curve | reproduces the B3 DI x Pré vertices to < 0.1 bp | holiday calendar, B3 file for the same date |
| Tests | `ctest` passes (conventions, repricing, Jacobian vs FD) | — |

## Deliverable
`curve.hpp`, `calendar.hpp`, tests passing; notebook with the three curves, forward plots, the key-rate table (bump vs AAD side by side) and hedge notionals; a paragraph on which interpolation you would use for each curve and why (locality of hedges, forward smoothness).

## Readings
Henrard ch. 2, 4, 5 (5.6, 5.13), 6, App. B, App. C.3; Hull 9th Global ch. 4 (4.5, 4.6, 4.8–4.9), 6, 7, 9 (9.1–9.3), 33; Nawalkha–Soto–Beliaeva ch. 2, 9; Jarrow ch. 4; Carreira–Brostowicz ch. 3–4; B3 Curves Manual.
