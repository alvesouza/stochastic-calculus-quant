# Lab 11 - Building an FX smile from ATM/RR/BF quotes and an FX Greeks report

> **Unit** - [rules/11_fx-smile-greeks.md](../../rules/11_fx-smile-greeks.md) · deck `Aula/class-11/class-11-fx-smile-greeks.pdf`
> **Language** - Python (calls `qlib_py` for Garman–Kohlhagen) · **Model course** - Haugh IEOR E4707 T3–T4; NYU FRE-GY 7301 week 6 (FX options and risk reversals)

## Goal
Turn interbank FX vol quotes (ATM, 25Δ and 10Δ risk reversals and butterflies, per tenor) into a full, arbitrage-checked smile that **reprices the market strangle**, under every delta and ATM convention; then compute a bucketed **vega / vanna / volga** risk report for a small FX option book.

## Setup
- Notebook: `Labs/lab-11-fx-smile-greeks/lab-11-fx-smile-greeks.ipynb` (point `/lab-init` at this directory; its default is `Notebooks/<slug>/`).
- Needs Lab 10's `qlib_py.garman_kohlhagen` (or a NumPy GK for cross-checking).
- Quote sets typed into `data/quotes.csv` with columns `pair, tenor, T, spot, rd, rf, atm, rr25, bf25, rr10, bf10, delta_type (spot|forward), premium_adjusted (0|1), atm_type (fwd|dns)` and a `source` column citing book, chapter and page.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Wystup ch. 1 worked market examples | book on disk (`Livros/`) | ATM/RR/BF quote sets with conventions | type by hand into `data/quotes.csv`; cite page |
| Castagna ch. 4 worked examples | book on disk (`Livros/`) | EUR/USD quote sets, market strangle examples | same |
| FX vol quotes from a live feed | **no free source found** | — | not used |
| Spot and rates for a current USD/BRL or EUR/USD illustration (optional) | FRED <https://fred.stlouisfed.org> (`DEXUSEU`, `DEXBZUS`), SOFR/€STR (Lab 10), CDI (BCB SGS) | spot and deposit rates | `/lab-data` |

## Tasks
1. **Delta toolkit.** Functions for spot, forward, premium-adjusted spot and premium-adjusted forward delta, calls and puts; strike-from-delta for each (closed form where it exists, bracketed Brent on the right branch for premium-adjusted calls); ATM strike for ATM-forward and DNS (both delta types).
2. **Round trips.** On a grid of $\Delta\in\{0.05,0.10,0.25,0.40\}$, $\sigma\in[5\%,40\%]$, $T\in[1\text{w},5\text{y}]$: delta → strike → delta for every convention.
3. **Market strangle.** For each tenor: compute $K^{ms}_C,K^{ms}_P$ and the market-strangle price at the single vol $\sigma_{\text{ATM}}+\text{BF}^{\text{mkt}}_{25}$.
4. **Smile calibration.** Find smile parameters such that (i) ATM vol is returned at the ATM strike, (ii) $\sigma_{25C}-\sigma_{25P}=\text{RR}_{25}$ at the smile's own 25Δ strikes, (iii) the market strangle is repriced; same with 10Δ quotes. Do it for **Vanna–Volga** (pivots at 25Δ/ATM/25Δ) and for **SABR** ($\beta=1$; fit $\alpha,\rho,\nu$). Compare with the Malz-type quadratic in delta, which ignores (iii).
5. **Arbitrage check.** Density $g(K)=e^{r_dT}\partial_{KK}C$ on a fine strike grid from 1Δ put to 1Δ call; flag negative regions (typically far wings).
6. **Greeks report.** Book: long 1M 25Δ RR, short 3M ATM straddle, long 1Y 10Δ butterfly (choose notionals). Compute per-option vega, vanna, volga (analytic, checked by FD). Then **bucketed vega**: re-calibrate the smile after bumping each quote (ATM, RR25, BF25, RR10, BF10) at each tenor by 0.1 vol point and reprice; report $\partial V/\partial q$ per tenor × quote, and check that the sum over buckets matches a parallel bump of all ATM vols plus unchanged RR/BF.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Strike-from-delta solver | round-trips to $10^{-10}$ for all conventions on the grid | — |
| Market strangle | repricing error < 0.01 vol pt for every tenor (VV and SABR) | quote set |
| No butterfly arbitrage | implied density non-negative on the reported strike range (DE ch. 9), or the negative region is reported and excluded | wing extrapolation |
| Greeks | analytic vega/vanna/volga = FD to $10^{-6}$ relative | — |
| Bucket report | bucketed vega/vanna/volga table for the sample book; bucket sum within 1% of the parallel bump | bump size |

## Deliverable
Notebook; `data/quotes.csv` with page-cited sources; plots of the smile per tenor in strike and in delta (VV, SABR, Malz); the bucketed risk table with a three-sentence reading (which quote drives the book's risk, and why).

## Readings
Wystup 1.4.3, 1.4.6, 1.4.7–1.4.10, 1.5.3–1.5.8, 1.6.2, 1.6.5; Castagna ch. 3, 4, 8; Hull 9th Global 20.2; Derman–Miller–Park ch. 8–9; Carreira–Brostowicz 2.5.
