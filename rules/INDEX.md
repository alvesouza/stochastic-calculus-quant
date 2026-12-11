# Rule index

Grep this file to find the right pack. **Do not read packs to find a rule** — that is
the expensive path this index exists to avoid.

Packs are self-contained: every rule states its own mechanism and carries no citation,
so nothing here depends on an external library. Optional provenance for a curious
reader lives in `docs/09-bibliography.md` and is never required to apply a rule.

## Contract

| Pack | Covers | Skill |
|---|---|---|
| `core.md` | Tier 0: context budget, plan/verify, gates, scope | — |

## Engineering

| Pack | Covers | Skill |
|---|---|---|
| `context.md` | Retrieval ladder, graph/symbol tooling, cache hygiene | `/ctx` |
| `model-routing.md` | Model + effort selection, delegation over switching | `/route` |
| `codebase-work.md` | Reuse, refactor scope, minimal diff, doc comments, conventions | `/codebase` |
| `performance.md` | Measure-first, allocation, batching, async | `/plan-guard` |
| `testing.md` | Test shape, determinism, property tests, fixtures | — |

## Languages

| Pack | Covers | Skill |
|---|---|---|
| `lang-c-cpp.md` | C / C++ | `/langpack` |
| `lang-python.md` | Python | `/langpack` |

## Domain

| Pack | Covers | Skill |
|---|---|---|
| `quant-research.md` | Point-in-time data, backtests, costs, promotion gates | `/quant` |
| `econometrics.md` | Time series, unit roots, cointegration, GARCH | `/econ` |

## Course content

Course rule files (tier-2, loaded on demand; not governance packs).

| File | Covers |
|---|---|
| `00_estilo_avaliacao.md` | Assessment style: exercise lists, mock exams and grading |
| `01_binomial-american.md` | Unit 01 - No-arbitrage in discrete time: the binomial model and American exercise |
| `02_probability-martingales-implied-rate.md` | Unit 02 - Probability on coin-toss and general spaces; conditional expectation, martingales, state prices; the implied risk-free rate |
| `03_brownian-motion-paths.md` | Unit 03 - Brownian motion and path construction |
| `04_ito-calculus.md` | Unit 04 - The Itô integral and the Itô–Doeblin formula (one and several dimensions) |
| `05_sdes-pdes-feynman-kac.md` | Unit 05 - SDEs, discretisation, Markov property, Feynman–Kac, PDEs and the American free boundary |
| `06_girsanov-bsm-greeks.md` | Unit 06 - Risk-neutral pricing, Girsanov, Black–Scholes–Merton and analytic, higher-order Greeks |
| `07_monte-carlo-greeks.md` | Unit 07 - Monte Carlo pricing, variance reduction and simulation Greeks (FD, pathwise, likelihood ratio); Longstaff–Schwartz |
| `08_aad.md` | Unit 08 - Algorithmic and adjoint differentiation (AAD) |
| `09_quasi-monte-carlo.md` | Unit 09 - Quasi-Monte Carlo |
| `10_numeraire-fx-quanto.md` | Unit 10 - Change of numeraire, FX and quantos (covered interest parity and the cupom cambial) |
| `11_fx-smile-greeks.md` | Unit 11 - The FX volatility smile and FX Greeks |
| `12_yield-curve-risk-free.md` | Unit 12 - Yield-curve construction and the risk-free rate: bootstrapping, multi-curve, OIS/SOFR/€STR/CDI, DV01 and key-rate deltas |
| `13_term-structure-estimation.md` | Unit 13 - Term-structure estimation: Nelson–Siegel/Svensson, Diebold–Li, and Vasicek/CIR/Hull–White by MLE and Kalman filter |
| `14_short-rate-hjm-lmm.md` | Unit 14 - Short-rate, HJM and LMM models; caps, floors, swaptions; rates vega buckets |
| `15_local-stoch-vol-jumps.md` | Unit 15 - Local volatility, stochastic volatility and jumps |
| `16_bayesian-capstone.md` | Unit 16 - Capstone: Bayesian calibration and filtering (MCMC, particle filters) plus library integration |
| `99_course_program.md` | Course programme: Stochastic Calculus for Quantitative Finance and Derivatives (quant-dev track) |

## Rule citation

Rules are cited `<pack-id>#<number>` — e.g. `outbox-cdc#1`, `quant-ml#3`. Use the
citation in review comments, commit messages, and code comments where a non-obvious
constraint needs a reference.

## Editing

Use `/rulesmith`. One pack per change. `python tools/sync_rules.py` after every edit.
Never edit `CLAUDE.md`, `AGENTS.md`, or `.github/**` by hand — they are generated.
