# Lab 10 - Covered interest parity, the cupom cambial, Garman–Kohlhagen and quantos

> **Unit** - [rules/10_numeraire-fx-quanto.md](../../rules/10_numeraire-fx-quanto.md) · deck `Aula/class-10/class-10-numeraire-fx-quanto.pdf`
> **Language** - Python (CIP data work) + C++ (`qlib/fx.hpp`) · **Model course** - Haugh IEOR E4707 T4 (FX, ADRs, quantos); NYU FRE-GY 7301 week 3 (IRP, cross-currency swaps)

## Goal
(a) Estimate an **implied risk-free dollar rate** from FX markets: the onshore USD rate in Brazil (cupom cambial) from B3 DOL futures, the DI1 curve and PTAX, compared with SOFR; and, if forward points can be found, the EUR/USD cross-currency basis. (b) Build and verify the FX pricers: Garman–Kohlhagen with domestic and foreign rho, and quanto forward/call checked by Monte Carlo under the domestic measure.

## Setup
- Notebook: `Labs/lab-10-numeraire-fx-quanto/lab-10-numeraire-fx-quanto.ipynb` (point `/lab-init` at this directory; its default is `Notebooks/<slug>/`). Cached data in `data/` via `/lab-data`.
- C++: `Labs/qlib/include/qlib/fx.hpp` (reuses `qlib::black_scholes` with $q=r_f$), `Labs/qlib/tests/test_fx.cpp`; expose `garman_kohlhagen` and `quanto_call` through `qlib_py` (`Labs/qlib/python/bindings.cpp`).
- Build: `cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"`, `cmake --build Labs/qlib/build`, `ctest --test-dir Labs/qlib/build --output-on-failure`.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| B3 DOL and DI1 settlements | Curves Manual: <https://www.b3.com.br/data/files/DF/86/34/95/4F58A8103234E0A8AC094EA8/Curves%20Manual.pdf>; history via `rb3`: <https://mirror.linux.duke.edu/cran/web/packages/rb3/vignettes/Fetching-historical-future-rates.html> | daily settlement prices per maturity | `rb3` is an R package: export CSVs once into `data/` (or download B3 settlement files by hand); record the source in `data/PROVENANCE.md` |
| BCB SGS: PTAX, CDI | <https://www3.bcb.gov.br/sgspub/> | PTAX sell rate, CDI daily | `/lab-data` (BCB SGS); series codes **to be confirmed at download time** |
| NY Fed SOFR | <https://www.newyorkfed.org/markets/reference-rates/sofr>, API <https://markets.newyorkfed.org/static/docs/markets-api.html> | SOFR daily, SOFR averages | `/lab-data` (FRED series `SOFR`) or the NY Fed API |
| FRED EUR/USD spot | <https://fred.stlouisfed.org> | `DEXUSEU` (USD per EUR, noon NY) | `/lab-data` |
| ECB €STR | <https://data.ecb.europa.eu/data/data-categories/financial-markets-and-interest-rates/euro-money-market/euro-short-term-rate-data> | €STR daily | `/lab-data` or the ECB Data Portal CSV |
| EUR/USD forward points | **free source unverified** | 3M/1Y forward points | if none is found, do the BRL part only and say so |

## Tasks
1. **Conventions table.** For each rate used, write compounding and day count (SOFR ACT/360 compounded; €STR ACT/360; CDI and DI1 business/252; cupom linear ACT/360) and the B3 holiday calendar used for $du$.
2. **DI1 → Pré discount factors** at each DOL expiry (reuse the flat-forward-252 interpolation of Lab 12, or a temporary log-linear version).
3. **Cupom cambial.** For each date and the first two DOL maturities,
   $c=\big(S(1+r_{\text{pre}})^{du/252}/F_{\text{DOL}}-1\big)\,360/dc$, using the PTAX convention defined in Carreira–Brostowicz ch. 6 (state "clean" vs "dirty").
4. **Spread series.** Build the time series of $c-\text{SOFR}_{\text{term-matched}}$ in bp (compound SOFR over the same window, or use the NY Fed SOFR averages). Plot it and annotate stress episodes you can date from the data.
5. **EUR/USD basis (optional, if forward points are available).** Implied USD rate from spot, forward and €STR; basis $b$ in bp with a stated sign convention.
6. **Garman–Kohlhagen in C++.** Price and Greeks (spot delta, gamma, vega, theta, domestic rho, foreign rho $=-TX\Delta$). Test every Greek against a central finite difference, and price against a domestic-measure MC (`std::mt19937_64`, $10^6$ paths) — the MC reports price ± SE.
7. **Quanto.** Quanto forward $F^Q=S_0e^{(r_f-q-\rho\sigma_S\sigma_X)T}$ and quanto call. MC check that does *not* use the drift formula: under $\mathbb Q^d$ simulate the two domestic-traded assets, $X$ (drift $r_d-r_f$) and $Y=XS$ (the foreign stock in domestic currency, drift $r_d-q$, volatility from $\sigma_S,\sigma_X,\rho$), set $S_T=Y_T/X_T$, and recover $\mathbb E^d[S_T]/F_S=\exp(-\rho\sigma_S\sigma_XT)$.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Cupom series | time series of **cupom − SOFR spread in bp**, with commentary on convertibility and country risk (CB ch. 6) | B3/BCB data availability |
| GK vs MC | GK price and Greeks match MC within 2 SE | seed, path count |
| GK Greeks vs FD | analytic = central FD to $10^{-6}$ relative (`ctest`) | — |
| Quanto adjustment | $\exp(-\rho\sigma_S\sigma_XT)$ recovered by MC to 3 significant figures | path count (choose it so the SE allows 3 s.f.) |
| EUR/USD basis | done with a cited free source, or reported as "skipped: no free forward-point source" | data |

## Deliverable
Notebook with the cupom and spread plots and a conventions table; `fx.hpp` + `test_fx.cpp` passing; a short note (half a page) explaining one dated episode in the cupom − SOFR spread using CB ch. 6.

## Readings
Shreve II ch. 9 (9.2–9.4); Hull 9th Global 5.10, 17.2, 17.5, ch. 28, ch. 30; Wystup 1.3–1.4, 1.7.10; Castagna ch. 1–2; Carreira–Brostowicz ch. 5–6; Baxter–Rennie ch. 4, 6; Klebaner ch. 11; Pelsser 2.1.3, 2.1.6; Haugh E4707 "FX, ADRs and Quanto Securities".
