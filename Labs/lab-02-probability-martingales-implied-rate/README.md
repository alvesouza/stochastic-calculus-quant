# Lab 02 - The risk-free rate implied by SPX options (put–call parity and box spreads)

> **Unit** - [rules/02_probability-martingales-implied-rate.md](../../rules/02_probability-martingales-implied-rate.md) · deck `Aula/class-02/class-02-probability-martingales-implied-rate.pdf`
> **Language** - Python · **Model course** - Columbia IEOR E4706 (Haugh) block (2), martingale pricing and no-arbitrage

## Goal
Estimate, from one snapshot of SPX European option quotes, the **discount factor $D(T)$, the forward $F(T)$ and the implied risk-free zero rate $r_T$ for every expiry**, with standard errors. Cross-check with **box-spread rates**, then compare the implied curve with US Treasury bill/par yields and with compounded SOFR, reporting spreads in basis points.

## Setup
- Notebook `Labs/lab-02-probability-martingales-implied-rate/lab-02-probability-martingales-implied-rate.ipynb` (`/lab-init` defaults to `Notebooks/<slug>/`; point it at this directory).
- Cached data in `Labs/lab-02-probability-martingales-implied-rate/data/` (snapshot CSV with its timestamp, plus `/lab-data` caches).
- Packages: numpy, pandas, scipy, statsmodels, matplotlib (`Labs/requirements.txt`); `yfinance` only if you use it for the snapshot.

## Data
| Source | URL | What | How to fetch |
|---|---|---|---|
| Cboe delayed quotes, SPX | <https://www.cboe.com/delayed_quotes/spx/quote_table> | bid/ask for calls and puts, all strikes, several expiries (one snapshot) | manual download/export; save as `data/spx_chain_<date>.csv` with the snapshot time |
| yfinance (alternative) | <https://pypi.org/project/yfinance/> | same chain via `Ticker("^SPX").option_chain(expiry)` | snapshot to CSV; check the quote times |
| US Treasury daily par yields | <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve> | 1M–1Y bill/par yields on the snapshot date | CSV download, or `/lab-data` FRED `DGS1MO`, `DGS3MO`, `DGS6MO`, `DGS1` |
| NY Fed SOFR | <https://www.newyorkfed.org/markets/reference-rates/sofr>; API docs <https://markets.newyorkfed.org/static/docs/markets-api.html> | daily SOFR fixings (and the published SOFR averages) | NY Fed API, or `/lab-data` FRED `SOFR` |

**No free historical option database was verified**: this lab uses one snapshot. Record the snapshot time and treat the result as a single cross-section.

## Tasks
1. **Clean the chain.** Keep SPX (European, cash-settled) contracts only; drop zero bids, crossed or one-sided quotes and very wide spreads. Use mids $m=\tfrac12(b+a)$ and weights $w=1/(a-b)^2$. Compute $T$ in years (ACT/365) to the settlement time of the contract (AM vs PM settlement).
2. **Parity regression per expiry.** Pair calls and puts by strike, regress $C-P$ on $K$ by WLS: $C_i-P_i=\alpha-\beta K_i+\varepsilon_i$. Report $\hat D=\hat\beta$, $\hat F=\hat\alpha/\hat\beta$, $\hat r_T=-\ln\hat D/T$ and $\mathrm{se}(\hat r_T)\approx\mathrm{se}(\hat\beta)/(\hat\beta T)$. Restrict to a band of strikes around $\hat F$ and show the result is stable to the band.
3. **Box spreads.** For strike pairs $K_1<K_2$ near the money compute $B$ and $r^{\text{box}}_T=-\ln\bigl(B/(K_2-K_1)\bigr)/T$ using mids, and the band of rates implied by crossing bid/ask (worst-case buy and sell prices).
4. **Benchmarks.** Convert T-bill/par yields and SOFR to continuously compounded ACT/365. For SOFR, compound the daily fixings over a past window of length $T$ (backward-looking) and also note the forward-looking alternative (SOFR futures, not provided free here).
5. **Curve and spreads.** Plot $\hat r_T$ with $\pm2$ se bars, box rates and the Treasury curve against $T$. Tabulate spreads in bp: implied − T-bill and implied − SOFR, per expiry.
6. **Sanity check.** For each expiry, compare $\hat F$ with the bid/ask band of the synthetic forward $C-P+K\hat D$ at the strike nearest the money.

## Measurable target
| Check | Pass if | Depends on |
|---|---|---|
| Implied zero curve by expiry | every expiry has $\hat r_T$ with a reported standard error | snapshot quality, strikes kept |
| Spread table | spreads vs T-bills and vs SOFR reported in bp for every expiry | benchmark dates matching the snapshot date |
| Forward sanity check | implied $\hat F$ lies inside the bid/ask band of the synthetic forward | snapshot synchronicity |
| Robustness | $\hat r_T$ changes by less than its own 2 se when the strike band is halved | number of liquid strikes |

## Deliverable
The notebook, the cached snapshot CSV, a figure of the implied curve vs benchmarks, and a short paragraph interpreting the spreads (funding/margin in the box rate, T-bill convenience yield, SOFR repo collateral).

## Readings
S-I ch. 2, 3 and 5; S-II ch. 1 (incl. 1.6) and ch. 2; AR ch. 1 and ch. 4 (4.2); KL ch. 2; ST ch. 2; HU ch. 11; NA ch. 14–15; PA ch. 6 and ch. 9.
