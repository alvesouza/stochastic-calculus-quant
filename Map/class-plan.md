---
tags: [map, plan]
date: 2026-12-11
status: self-study
---
# Class Plan: 16 units

Built from the syllabus research ([[.agent/notes/syllabus-research]]) and loaded into [[Aula/COURSE]]. Unit ×
book map: [[rules/99_course_program]]. Books: [[Livros/BOOKS]]. Abbreviations: S-I, S-II (Shreve; SM = solution
manual), AR Arguin, BR Baxter–Rennie, KL Klebaner, ØK Øksendal, KS Karatzas–Shreve, ST Steele, GL Glasserman,
JÄ Jäckel (by section title), HU Hull **9th Global ed.** (SSM = solutions manual), TA Taleb, NA Natenberg,
PA Passarelli, DE Derman–Miller, GA Gatheral, BE Bergomi, WY Wystup, CA Castagna, LI Lipton, HE Henrard,
NW Nawalkha et al., PE Pelsser, JA Jarrow, CB Carreira–Brostowicz, GR Greenberg, KPT Koop–Poirier–Tobias,
HI Hilpisch (by title), DU Duffy, AM Armstrong, SC Schlögl, JO Joshi et al. **Code:** Python labs + C++20 `qlib`.

## Overview

| Unit | Title | Rules | Deck | Lab | Model course |
|---|---|---|---|---|---|
| 01 | Binomial model, American exercise | [[rules/01_binomial-american\|01]] | [[Aula/class-01/class-01-binomial-american.pdf\|deck]] | [[Labs/lab-01-binomial-american/README\|lab]] | E4706 (1)–(2) |
| 02 | Probability, martingales, state prices; implied risk-free rate | [[rules/02_probability-martingales-implied-rate\|02]] | [[Aula/class-02/class-02-probability-martingales-implied-rate.pdf\|deck]] | [[Labs/lab-02-probability-martingales-implied-rate/README\|lab]] | E4706 (2); E4707 T1 |
| 03 | Brownian motion and path construction | [[rules/03_brownian-motion-paths\|03]] | [[Aula/class-03/class-03-brownian-motion-paths.pdf\|deck]] | [[Labs/lab-03-brownian-motion-paths/README\|lab]] | E4707 T2 |
| 04 | Itô integral, Itô–Doeblin formula | [[rules/04_ito-calculus\|04]] | [[Aula/class-04/class-04-ito-calculus.pdf\|deck]] | [[Labs/lab-04-ito-calculus/README\|lab]] | E4707 T2 |
| 05 | SDEs, Feynman–Kac, PDEs, American free boundary | [[rules/05_sdes-pdes-feynman-kac\|05]] | [[Aula/class-05/class-05-sdes-pdes-feynman-kac.pdf\|deck]] | [[Labs/lab-05-sdes-pdes-feynman-kac/README\|lab]] | E4703 (5) |
| 06 | Girsanov, BSM, analytic and higher-order Greeks | [[rules/06_girsanov-bsm-greeks\|06]] | [[Aula/class-06/class-06-girsanov-bsm-greeks.pdf\|deck]] | [[Labs/lab-06-girsanov-bsm-greeks/README\|lab]] | E4707 T3 |
| 07 | Monte Carlo, variance reduction, simulation Greeks, LSM | [[rules/07_monte-carlo-greeks\|07]] | [[Aula/class-07/class-07-monte-carlo-greeks.pdf\|deck]] | [[Labs/lab-07-monte-carlo-greeks/README\|lab]] | E4703 (1)–(4), (6) |
| 08 | AAD | [[rules/08_aad\|08]] | [[Aula/class-08/class-08-aad.pdf\|deck]] | [[Labs/lab-08-aad/README\|lab]] | FRE 6931 |
| 09 | Quasi-Monte Carlo | [[rules/09_quasi-monte-carlo\|09]] | [[Aula/class-09/class-09-quasi-monte-carlo.pdf\|deck]] | [[Labs/lab-09-quasi-monte-carlo/README\|lab]] | E4703 (8); Oxford |
| 10 | Numeraire, FX, quantos; CIP, cupom cambial | [[rules/10_numeraire-fx-quanto\|10]] | [[Aula/class-10/class-10-numeraire-fx-quanto.pdf\|deck]] | [[Labs/lab-10-numeraire-fx-quanto/README\|lab]] | E4707 T4 |
| 11 | FX smile and FX Greeks | [[rules/11_fx-smile-greeks\|11]] | [[Aula/class-11/class-11-fx-smile-greeks.pdf\|deck]] | [[Labs/lab-11-fx-smile-greeks/README\|lab]] | E4707 T4–T5 |
| 12 | Yield curve, risk-free rate, DV01, key-rate deltas | [[rules/12_yield-curve-risk-free\|12]] | [[Aula/class-12/class-12-yield-curve-risk-free.pdf\|deck]] | [[Labs/lab-12-yield-curve-risk-free/README\|lab]] | E4706 (3); E4724 |
| 13 | Term-structure estimation | [[rules/13_term-structure-estimation\|13]] | [[Aula/class-13/class-13-term-structure-estimation.pdf\|deck]] | [[Labs/lab-13-term-structure-estimation/README\|lab]] | E4724 |
| 14 | Short-rate, HJM, LMM; vega buckets | [[rules/14_short-rate-hjm-lmm\|14]] | [[Aula/class-14/class-14-short-rate-hjm-lmm.pdf\|deck]] | [[Labs/lab-14-short-rate-hjm-lmm/README\|lab]] | E4706 (3); E4724 |
| 15 | Local vol, stochastic vol, jumps | [[rules/15_local-stoch-vol-jumps\|15]] | [[Aula/class-15/class-15-local-stoch-vol-jumps.pdf\|deck]] | [[Labs/lab-15-local-stoch-vol-jumps/README\|lab]] | E4707 T5–T6 |
| 16 | Bayesian calibration and filtering (capstone) | [[rules/16_bayesian-capstone\|16]] | [[Aula/class-16/class-16-bayesian-capstone.pdf\|deck]] | [[Labs/lab-16-bayesian-capstone/README\|lab]] | E4703 (7)–(8) |

Weighting (from the model courses' time allocations): stochastic calculus and BS/Greeks get the most time
(Units 3–6), then Monte Carlo (7, 9), then rates (12–14). The learner's special requirements map to units as
follows: Bayesian → 13(d), 16; risk-free rate → 2, 10, 12, 13, 16; rates & FX → 10–14; Greeks → 6, 7, 8, 11, 12, 14;
QMC → 3, 9.

---

## Unit 01: Binomial model and American exercise
- **Goals:** replication; the risk-neutral measure as a pricing device; one- to multi-period; backward induction;
  optimal stopping in a tree; convergence to Black–Scholes.
- **Read:** S-I ch. 1 (The Binomial No-Arbitrage Pricing Model), ch. 4 (American Derivative Securities); BR ch. 2;
  HU ch. 13, 21.1–21.4; Haugh E4706 "Martingale Pricing"; JO ch. 2.
- **Practice:** S-I ch. 1 and 4 exercises (S-I SM); HU ch. 13 problems (SSM).
- **Lab:** set up `qlib` (CMake + CTest), CRR/Jarrow–Rudd tree for European/American calls and puts with dividends.
  Code refs: AM ch. 1–6, SC ch. 3, DU ch. 11–12.

## Unit 02: Probability, martingales, state prices; implied risk-free rate
- **Goals:** σ-algebras as information; conditional expectation as projection; martingales and Radon–Nikodym
  derivatives; state-price densities; parity relations as model-free no-arbitrage.
- **Read:** S-I ch. 2, 3, 5; S-II ch. 1 (incl. 1.6), ch. 2; AR ch. 1, 4; KL ch. 2; ST ch. 2; KS ch. 1; HU ch. 11;
  NA ch. 14–15; PA ch. 6, 9.
- **Practice:** S-I ch. 2–3 and S-II ch. 1–2 exercises (SMs); HU ch. 11 problems (SSM).
- **Lab (Python):** risk-free rate implied by SPX options via put–call-parity regression and box spreads,
  compared with T-bills and compounded SOFR.

## Unit 03: Brownian motion and path construction
- **Goals:** random walk → BM; Gaussian-process view; quadratic variation; Markov property; reflection principle;
  Brownian bridge; Lévy construction.
- **Read:** S-II ch. 3 (3.1–3.7), 4.7; AR ch. 2–3; KL ch. 3; ST ch. 3, 5; KS ch. 2; BR ch. 3; GL 3.1, 6.4.
- **Practice:** S-II ch. 3 exercises (SM); CMU 46-944 homework.
- **Lab (Python → C++):** incremental, Brownian-bridge and PCA path builders behind one interface; feed Unit 9.

## Unit 04: Itô integral and Itô–Doeblin formula
- **Goals:** simple → general integrands; Itô isometry; Itô formula; product rule; Lévy characterisation;
  martingale representation (statement).
- **Read:** S-II ch. 4 (4.1–4.4, 4.6); AR ch. 5–6; ØK ch. 3–4; ST ch. 6–8; KL ch. 4; KS ch. 3; HU ch. 14;
  Haugh E4707 "Stochastic calculus".
- **Practice:** S-II ch. 4 exercises (SM); HU ch. 14 problems.
- **Lab:** Itô vs Stratonovich sums, isometry check; seeded C++ RNG layer (JÄ "Pseudo-random numbers",
  "Non-uniform variates"; DU ch. 26).

## Unit 05: SDEs, Feynman–Kac, PDEs, American free boundary
- **Goals:** existence/uniqueness; GBM, OU, CIR; Euler/Milstein strong and weak orders; generator and Kolmogorov
  equations; Feynman–Kac; finite differences; American put as an LCP.
- **Read:** S-II ch. 6, 8; AR ch. 7–8; ØK ch. 5, 7, 8, 10; ST ch. 9, 11, 15; KS ch. 4–5; GL ch. 6;
  JÄ "Process driven sampling"; HU 21.8; Haugh E4703 "SDEs".
- **Practice:** S-II ch. 6 and 8 exercises (SM).
- **Lab (C++):** Euler/Milstein convergence; Crank–Nicolson BS solver; American put by PSOR/Brennan–Schwartz
  (DU ch. 20–21; SC ch. 5).

## Unit 06: Girsanov, BSM, analytic and higher-order Greeks
- **Goals:** Girsanov; martingale representation and completeness; FTAPs; dividends, forwards vs futures;
  delta, gamma, vega, theta, rho, vanna, volga, charm, speed; discrete-hedging P&L.
- **Read:** S-II ch. 5, 7; AR ch. 9, 10.4–10.6; BR ch. 3–4; ST ch. 10, 12–14; KL ch. 10–11; HU ch. 15, 19;
  TA ch. 7–11; NA ch. 7–9; PA ch. 2, 7, 13; DE ch. 5–7; Haugh E4707 "Black-Scholes and the Volatility Surface".
- **Practice:** S-II ch. 5 exercises (SM); HU ch. 15 and 19 problems (SSM).
- **Lab (C++ + Python):** all Greeks + IV solver + pybind11; delta-hedging experiment, simulated and on SPY.

## Unit 07: Monte Carlo, variance reduction, simulation Greeks, LSM
- **Goals:** CLT error bars; antithetic, control variates, stratification, importance sampling; FD with common
  random numbers; pathwise vs likelihood-ratio estimators; Longstaff–Schwartz.
- **Read:** GL ch. 1, 2, 4, 7 (7.1–7.3), 8 (8.6); JÄ "Variance reduction techniques", "Greeks"; Haugh E4703 notes
  (var. red., Greeks); HI "Monte Carlo Simulation", "Valuation of American Options by Simulation"; HU 21.6–21.7, 27.8.
- **Practice:** Haugh E4703 assignments; GL ch. 7 worked examples.
- **Lab (C++):** templated MC engine; delta/gamma/vega three ways for European, digital and down-and-out; LSM put;
  `std::thread` (AM ch. 9, 20; DU ch. 28–29, 31–32).

## Unit 08: Algorithmic and adjoint differentiation
- **Goals:** computational graphs; tangent vs adjoint; tape and operator overloading; cost theorem; AAD inside MC;
  payoff smoothing; AAD through calibration (implicit function theorem).
- **Read:** HE App. C.3; GL 7.2; Capriotti & Giles survey <https://ar5iv.arxiv.org/html/1107.1831>; Giles AAD review
  <https://people.maths.ox.ac.uk/gilesm/files/AAD_Review.pdf>; Savine (missing; free code on GitHub).
- **Lab (C++):** reverse-mode tape; basket deltas/vegas (50 assets) and curve DV01s vs FD; cost ratio vs inputs.

## Unit 09: Quasi-Monte Carlo
- **Goals:** discrepancy, Koksma–Hlawka; Halton, Sobol, Faure/Niederreiter; lattice rules; Owen scrambling and random
  shifts (RQMC error bars); Brownian bridge/PCA; effective dimension.
- **Read:** GL ch. 5 (5.1–5.5); JÄ "Low-discrepancy numbers", "Path construction"; Oxford QMC slides; Haugh E4703
  "Other Topics".
- **Lab (Python → C++):** Asian (d = 64, 256) and 32-asset basket by MC vs Halton/Sobol × incremental/bridge/PCA,
  32 scrambled replicates; C++ Sobol vs scipy.

## Unit 10: Change of numeraire, FX and quantos; CIP and cupom cambial
- **Goals:** numeraires and forward measures; domestic/foreign measures; CIP; Garman–Kohlhagen; Siegel; quanto drift;
  cross-currency basis.
- **Read:** S-II ch. 9 (9.2–9.4); BR ch. 4, 6; KL ch. 11; HU 5.10, 17.2, 17.5, ch. 28, 30; WY 1.3–1.4 (1.4.2),
  1.7.10; CA ch. 1–2; LI Part I, IV; PE 2.1.3, 2.1.6; CB ch. 5–6; Haugh E4707 "FX, ADRs and Quanto Securities".
- **Practice:** S-II ch. 9 exercises (SM); HU ch. 28, 30 problems (SSM).
- **Lab:** cupom cambial from DOL/DI1/PTAX vs SOFR; GK and quanto pricers checked by MC.

## Unit 11: FX smile and FX Greeks
- **Goals:** spot/forward/premium-adjusted delta; ATM conventions; 25Δ/10Δ RR and BF; strike ↔ delta; Vanna–Volga,
  SABR; vega/vanna/volga of an FX book.
- **Read:** WY 1.4.3, 1.4.6–1.4.10, 1.5.3–1.5.8, 1.6.2, 1.6.5; CA ch. 3, 4, 8; HU 20.2; DE ch. 8–9; CB 2.5.
- **Lab (Python):** smile per tenor from ATM/RR/BF quote sets (WY ch. 1 / CA ch. 4); VV and SABR; bucketed FX Greeks.

## Unit 12: Yield curve, risk-free rate, DV01 and key-rate deltas
- **Goals:** day counts, compounding; bootstrapping; interpolation and its effect on forwards and hedges; OIS
  discounting, multi-curve; BRL DI1 (252, flat-forward); DV01, key-rate deltas, par-to-zero Jacobian.
- **Read:** HU ch. 4, 6, 7, 9 (9.1–9.3), 33; HE ch. 2, 4, 5 (5.6), 6, App. B; NW ch. 2, 9; JA ch. 4; CB ch. 3–4;
  B3 Curves Manual.
- **Practice:** HU ch. 4, 7, 9 problems (SSM).
- **Lab (C++ + Python):** generic bootstrapper; UST, BRL Pré (DI1) and SOFR/€STR curves; DV01 and key-rate deltas by
  bump and AAD.

## Unit 13: Term-structure estimation
- **Goals:** NS/Svensson; Diebold–Li; Vasicek/CIR likelihoods; Kalman filter MLE; P vs Q.
- **Read:** NW ch. 3, 10; JA ch. 5, 17; S-II 6.5, 10.2; KL ch. 12; PE ch. 3; ØK ch. 6; GR ch. 10; KPT ch. 17–18.
- **Lab (Python):** NS/Svensson vs Fed GSW and ANBIMA; Diebold–Li two-step and Kalman; Vasicek/CIR MLE on SOFR,
  €STR, CDI; HW θ(t); Bayesian NS (Gibbs).

## Unit 14: Short-rate, HJM, LMM; caps, floors, swaptions; vega buckets
- **Goals:** Black/Bachelier; HW trees and analytic ZCB options; HJM drift; LMM measures and drifts; calibration;
  Bermudans; vega buckets.
- **Read:** S-II ch. 10 (10.3–10.4); BR ch. 5; HU ch. 29, 31, 32; PE ch. 4, 5 (5.3), 8, 9, 11; JA ch. 14–15;
  GL 3.3, 3.4, 3.6–3.7; JÄ "Monte Carlo in the BGM/J framework"; SC ch. 8; HE ch. 7 (7.9), App. A; NW ch. 8; CB ch. 7.
- **Practice:** S-II ch. 10 exercises (SM); HU ch. 29, 31, 32 problems (SSM).
- **Lab (C++):** HW trinomial tree calibrated to co-terminal swaptions; LMM MC caps and Bermudan (LSM); vega buckets by AAD.

## Unit 15: Local vol, stochastic vol, jumps
- **Goals:** Dupire; Heston (characteristic function, Fourier/COS, simulation); variance swaps; Merton/Bates;
  smile dynamics.
- **Read:** GA ch. 1–3, 5, 11; BE ch. 2, 4–8, 12; DE ch. 14–17, 19–23; S-II ch. 11 (11.7); KL ch. 9; AR 10.9;
  HU ch. 20, 27.1–27.3; HI "Fourier-Based Option Pricing", "Model Calibration", "General Model Framework";
  Haugh E4707 "Local/Stochastic Vol/Jumps".
- **Lab:** Heston/Bates calibration to an SPX snapshot; Dupire surface; C++ Heston MC; LV vs SV barrier.

## Unit 16: Capstone: Bayesian calibration and filtering
- **Goals:** Bayesian diffusion inference; MH and Gibbs; diagnostics; bootstrap particle filter; PMMH; posterior
  predictive pricing.
- **Read:** GR ch. 5–7, 10; KPT ch. 11 (11.3), 14, 17; ØK ch. 6; Haugh E4703 "MCMC and Bayesian Modeling" + SSRN
  3759243; JO ch. 3, 5 (final review).
- **Practice:** GR ch. 5–7 exercises; KPT ch. 11 and 14 exercises (worked solutions in the book).
- **Lab:** Bayesian Vasicek/CIR on SOFR/€STR/CDI; SV with particle filter + PMMH on S&P 500; Bayesian Heston →
  barrier credible interval; `qlib` packaged with CI.
