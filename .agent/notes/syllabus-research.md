# Syllabus research: Stochastic Calculus for Quantitative Finance and Derivatives (quant-dev track)

Prepared 2026-12-11. Everything below was checked against a fetched web page, a downloaded syllabus PDF, or the
book files in `D:/Documents/Git/Github/stochastic-calculus-quant/Livros/`. Where a detail could not be confirmed,
the text says **unverified**.

---

## 0. Findings about the books on disk (read first)

The chapter numbers in Section 3 come from the bookmarks or contents pages of the files in `Livros/`. Pulling them
out turned up five problems:

1. **Hull on disk is the 9th edition (Global Edition), not the 10th.** The title page of
   `John C Hull - Options, Futures, and Other Derivatives-Pearson (2018).pdf` reads "NINTH EDITION / GLOBAL EDITION",
   © Pearson 2018, "adapted from the United States edition ... 9th Edition". Its Chapter 9 is "OIS discounting,
   credit issues, and funding costs", Chapter 31 is "Models of the short rate" and Chapter 32 is
   "HJM, LMM, and multiple zero curves". In the 10th edition (Pearson catalog), Chapter 9 is "XVAs", Chapter 32 is
   "No-arbitrage models of the short rate" and Chapter 33 is "HJM, LMM, and multiple zero curves"
   (<https://pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000008765/9780134472089>).
   The Student Solutions Manual on disk (Pearson 2014) follows the **9th** edition's chapter list, so it matches the
   Hull file on disk. **All Hull chapter numbers below are for the 9th Global edition on disk.**
2. **The "quasi-monte carlo methods" PDF is not a QMC textbook.** `quasi-monte carlo methods in Stochastic.pdf`
   (22 pp.) is the paper by W. Franz, K. Göggelmann, M. Schellhorn and P. Winker, *Quasi-Monte Carlo Methods in
   Stochastic Simulations: An Application to Fiscal Policy Simulations using an Aggregate Disequilibrium Model of the
   West German Economy* (ZEW Mannheim). It shows QMC used in a macro model and is no help for Koksma–Hlawka,
   Sobol/Owen scrambling, Brownian bridge or effective dimension. The QMC unit therefore leans on Glasserman ch. 5,
   Jäckel's "Low-discrepancy numbers" and "Path construction" sections, and the free Oxford slides (Section 4).
3. **Taleb, *Dynamic Hedging*, and Lipton, *Mathematical Methods for FX*, are image-only scans** with no text layer or
   bookmarks. Taleb's chapter numbers come from the Wiley/bookseller listing (Part II "Measuring Option Risks":
   ch. 7 "Adapting Black-Scholes-Merton: The Delta", ch. 8 "Gamma and Shadow Gamma", ch. 9 "Vega and the Volatility
   Surface", ch. 10 "Theta and Minor Greeks", ch. 11 "The Greeks and Their Behavior"). Lipton's structure comes from a
   library catalogue record: Part I ch. 1 FX markets; Part II ch. 2–4 probability and discrete- and continuous-time
   "stochastic engines"; Part III ch. 5–6 single- and multi-period markets; Part IV from ch. 7 on, continuous-time
   models (European options, deviations from Black–Scholes, American, path-dependent). **The Lipton chapter numbers
   after 7 are unverified.**
4. **Shreve I on disk has no bookmarks.** Its six chapter titles come from the Shreve I Solution Manual on disk:
   1 The Binomial No-Arbitrage Pricing Model; 2 Probability Theory on Coin Toss Space; 3 State Prices;
   4 American Derivative Securities; 5 Random Walk; 6 Interest-Rate-Dependent Assets.
5. Every book on your list is in `Livros/`. One extra file is there that you did not list:
   **Halls-Moore, *C++ for Quantitative Finance*** (it has no bookmarks and is not used below). Duffy on disk is the
   2nd edition (Wiley 2018, 32 chapters). Øksendal on disk is the 6th edition, sixth corrected printing (2013).

---

## 1. Primary model courses (verified) and why

### 1.1 Primary: Martin Haugh's Columbia IEOR sequence (E4706 → E4707 → E4703)

These three courses come from one instructor and have public notes, numbered assignments and syllabi with time
allocations. Taken together, they cover almost all of your required content, Bayesian/MCMC and QMC included. That
makes them the best Ivy League skeleton available. **Caveat:** these are the instructor's last-taught versions
(2016, 2013 and 2017). Columbia still runs the courses under other instructors. For example, Wenpin Tang is listed on
the Fall 2024 E4706 V01 section (<https://doc.sis.columbia.edu/subj/IEOR/E4706-20243-V01>), and no current syllabus is
public.

| Course | Verified facts | Schedule (from the logistics PDF) |
|---|---|---|
| **IEOR E4706 Foundations of Financial Engineering**, Fall 2016, M. Haugh (TA Brian Ward). Page: <https://martin-haugh.github.io/teaching/foundations-fe>; syllabus: <https://martin-haugh.github.io/files/FoundationsFE/Syllabus-FoundationsFE_2016.pdf> | Flipped format. About 10 assignments (Assign1–Assign10 PDFs on the page). Grading: assignments 20%, midterm 35%, final 45%. Reference text: Luenberger *Investment Science* 2nd ed. | (1) forwards, swaps, futures, options, put–call parity, binomial: 1.5 wk; (2) martingale pricing in discrete time (numeraires, EMMs, FTAPs): 2 wk; (3) term-structure lattice models (Ho–Lee, BDT, calibration): 1 wk; (4) mean-variance/CAPM: 1 wk; (5) intro stochastic calculus: 1 wk; (6) Black–Scholes, Greeks, vol surface: 1.5 wk; (7) discrete-time credit: 1.5 wk; (8) real options: 1 wk; (9) other topics: 1.5 wk |
| **IEOR E4707 Financial Engineering: Continuous-Time Models**, Fall 2013, M. Haugh, TR 10:10–11:25, 303 Mudd. Page: <https://martin-haugh.github.io/teaching/cts-time-models>; logistics: <https://martin-haugh.github.io/files/ContinuousFE/IEOR_E4707_Logistics_2013.pdf> | Prereqs: E4701 and E4706. References: Back *A Course in Derivative Securities*, **Shreve II**, Cvitanić–Zapatero. About 10 assignments drawn from the exercises in the notes. Grading 20/35/45. Notes: [Martingale pricing](https://martin-haugh.github.io/files/ContinuousFE/MartingalePricingDiscreteModels.pdf), [Stochastic calculus](https://martin-haugh.github.io/files/ContinuousFE/stochastic_calculus.pdf), [BS & vol surface](https://martin-haugh.github.io/files/ContinuousFE/BlackScholesCtsTime.pdf), [FX, ADRs, quantos](https://martin-haugh.github.io/files/ContinuousFE/FX_Quanto.pdf), [Local/stoch vol/jumps](https://martin-haugh.github.io/files/ContinuousFE/LocalStochasticJumps.pdf) | T1 discrete-time martingale pricing: 2.5 lectures; T2 stochastic calculus: 2.5; T3 Black–Scholes, Greeks, vol surface: 3; T4 FX options, ADRs, quantos: 2; T5 local and stochastic vol: 2; T6 jump-diffusions: 1 |
| **IEOR E4703 Monte-Carlo Simulation**, Spring 2017, M. Haugh (TA E. Lelo de Larrea Andrade), TR 11:40–12:55. Page: <https://martin-haugh.github.io/teaching/monte-carlo>; logistics: <https://martin-haugh.github.io/files/MonteCarlo/IEOR-E703-Logistics-2017.pdf> | 8 assignments ([Assign1](https://martin-haugh.github.io/files/MonteCarlo/Assign1_2017.pdf) … [Assign8](https://martin-haugh.github.io/files/MonteCarlo/Assign8_2017.pdf)). Grading 20/35/45. References: Ross *Simulation*, Robert–Casella, **Glasserman**, Brandimarte. Notes: [RV generation](https://martin-haugh.github.io/files/MonteCarlo/MCS_Generate_RVars.pdf), [Output analysis](https://martin-haugh.github.io/files/MonteCarlo/MCS_Output_Analysis.pdf), [Var. red. basic](https://martin-haugh.github.io/files/MonteCarlo/MCS_Var_Red_Basic.pdf), [Var. red. advanced](https://martin-haugh.github.io/files/MonteCarlo/MCS_Var_Red_Advanced.pdf), [SDEs](https://martin-haugh.github.io/files/MonteCarlo/MCS_SDEs.pdf), [**Greeks**](https://martin-haugh.github.io/files/MonteCarlo/MCS_Greeks.pdf), [**MCMC & Bayesian**](https://martin-haugh.github.io/files/MonteCarlo/MCMC_Bayes.pdf) (extended tutorial: SSRN 3759243, <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3759243>), [Misc. slides](https://martin-haugh.github.io/files/MonteCarlo/MCS_Miscellany_MasterSlides.pdf) | (1) generating RVs and processes: 1.5 wk; (2) output analysis: 0.5; (3) basic variance reduction: 2; (4) importance and stratified sampling: 2; (5) SDE simulation and multilevel: 1; (6) **Greeks via MC**: 1; (7) **MCMC (MH, Gibbs)**: 2.5; (8) other: duality, **QMC/LDS**, optimisation, coupling from the past, **particle filtering**: 2 |

**Why these were chosen.** (a) Ivy League, with public notes, assignment PDFs and syllabi giving time allocations.
(b) E4707 is the only verified Ivy syllabus with a dedicated FX/quanto block. (c) E4703 is the only verified Ivy
syllabus covering MC Greeks, MCMC/Bayesian, QMC and particle filtering in one course, which are four of your
special requirements. (d) E4707 lists Shreve II as its reference, so it fits your on-disk spine.

### 1.2 Secondary models (verified) used to fill gaps

| Course | What is verified | Used for |
|---|---|---|
| **NYU Tandon FRE-GY 6233 Stochastic Calculus and Option Pricing**, Spring 2026, Agnes Tourin. Syllabus: <https://engineering.nyu.edu/sites/default/files/2025-11/Syllabus6233Spring26.docx%20%283%29.pdf> | A dated **week-by-week** schedule mapped to **Shreve II chapters**. Wk1–2 information, BM (ch. 2–3); wk3 Itô (ch. 4); wk4 BS (ch. 4); wk5 martingale approach (ch. 5); wk6 PDE approach (ch. 6); wk7 Asian options (ch. 7); wk8 midterm; wk9 American option by finite differences; wk10–11 multidimensional models (ch. 5, 9); wk12–13 jump-diffusion (ch. 11); wk15 final. Texts: Shreve II and Björk *Arbitrage Theory in Continuous Time*. 11 weekly homeworks, at least 2 of them coding. Grading: videos 10%, homework 30%, midterm 30%, final 30% | Pacing of the theory track against Shreve II (not Ivy, but the most recent dated schedule found) |
| **NYU Tandon FRE 6931 Algorithmic Differentiation and Adjoint Methods in Finance**, Spring 2022, **Luca Capriotti**, Thu 6:10–8:40, Jan 27–Mar 17. Syllabus: <https://engineering.nyu.edu/sites/default/files/2022-01/syllabus%20%284%29.pdf> | Outline: MC and discretisation; risk in MC (FD, likelihood ratio, pathwise, algebraic adjoints); AD (computational graphs, tangent and adjoint modes, "Smoking adjoints" for the LMM, operator overloading vs source transformation); AAD+MC (correlation Greeks, CCR, Longstaff–Schwartz and AAD, second-order Greeks, payout regularisation); AAD+PDE; AAD and calibration (implicit function theorem, short-rate and default-intensity calibration) | The AAD unit (Unit 8) |
| **Columbia MATH GR5030 Numerical Methods in Finance**, Fall 2026, **Luca Capriotti** (<https://doc.sis.columbia.edu/subj/MATH/G5030-20263-001/>); also Spring 2025 sec. 002, MW 5:25–6:40, 326 Uris | Catalog: numerical PDE methods, free-boundary problems, numerical SDEs, RNG, MC path integrals, American/path-dependent/barrier options. **No syllabus is public, so AAD content is unverified** | Ivy anchor for the numerical-methods units |
| **Columbia IEOR E4724 Topics in QF: Term Structures & Credit Models**, Fall 2025, Luca Capriotti (<http://doc.sis.columbia.edu/subj/IEOR/E4724-20253-001/>) | Description: IR derivatives, HJM, short-rate models for rates and default intensities with practical calibration; credit derivatives; **AAD for IR/credit risk**. No week-by-week schedule | Ivy anchor for Units 12–14 |
| **Columbia MATH GR5260 Programming for Quantitative & Computational Finance**, Spring 2023, Ka Yi Ng. Syllabus: <https://www.math.columbia.edu/~kyn/GR5260%20syllabus%20spring%202023.pdf> | Each class has a theory session followed by a hands-on Python lab. Use cases include **yield-curve construction**, valuation, MC, VaR and historical vol. References include **Hull 10th** and Glasserman. Grading: assignments 40%, exam 1 20%, exam 2 30%, participation 10% | Theory-plus-lab format for every unit |
| **CMU MSCF 46-944 Stochastic Calculus for Finance I**, Fall 2022, Gautam Iyer. Page: <https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/944-scalc-finance1>; lectures: <https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/944-scalc-finance1/lectures.html> | 12 lectures (2022-10-20 to 2022-12-05). The lecture page has dates but **no topic list**. Six homeworks with the lowest dropped; [HW PDF](https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/944-scalc-finance1/pdfs/hw.pdf); midterm 25%, final 60%. Text: Shreve I and II. A 2019 note says the course covers about the first five chapters of Shreve. Notes: [ch1–4 PDF](https://www.math.cmu.edu/~gautam/sj/teaching/2021-22/944-scalc-finance1/pdfs/notes.pdf). Exams 2019–2022 are public. Shreve is now Emeritus (<https://www.cmu.edu/mscf/people/faculty/shreve>) | Exam-style problems for Units 3–6 |
| **Cornell ORIE 5600 / 5610** (rosters: <https://classes.cornell.edu/browse/roster/FA26/class/ORIE/5600>, <https://classes.cornell.edu/browse/roster/SP25/class/ORIE/5610>) | 5600, Fall 2026 (Aug 24–Dec 7), A. Minca: BS, BM, martingales, Itô, Feynman–Kac, Girsanov. 5610, Spring 2025, A. Minca: equities/FX/fixed income, local and stochastic vol, Heston, PDE methods, change of numeraire, stopping times, HJM. **Both rosters say "Syllabi: none"** | Topic checklist only |
| **MIT 18.S096 Topics in Mathematics with Applications in Finance**, Fall 2013 (Kempthorne, C. Lee, Strela, Xia). Calendar: <https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/calendar/> | The full 26-session calendar was verified (e.g., S17 Stochastic Processes II, S18 Itō Calculus, S19 BS/risk-neutral valuation, S21 SDEs, S23 Quanto Credit Hedging, S24 HJM). Its successor is **18.642, Fall 2024** (<https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/pages/calendar/>), with 5 psets and a final paper (only search snippets were seen) | Pairing math lectures with practitioner lectures |
| **NYU Courant Stochastic Calculus** (J. Goodman). 2019 details: <https://math.nyu.edu/~goodman/teaching/StochCalc2019/details.html>; 2022: <https://math.nyu.edu/~goodman/teaching/StochCalc2022/StochasticCalculus.html> | Modules: BM (heat PDE, method of images, simulation); Itô calculus (Feynman–Kac); diffusions (generator, coupling, simulation); change of measure (likelihood ratios, **importance sampling**, Girsanov, rare events). 2022: second half of Fall, Mon 7:10–9:00, homework 50%, final 50%. No dated schedule | The simulation-first angle in Units 3–5 |
| **Oxford (M. Giles / C. Reisinger) QMC lectures**: <https://people.maths.ox.ac.uk/gilesm/mc/mc/lec13.pdf>, <https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8563>, <https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8564> | Low-discrepancy sequences, **Koksma–Hlawka**, rank-1 lattices, Sobol, **randomised QMC** (digital XOR scrambling), **Brownian bridge vs PCA vs Cholesky**, dominant dimensions | The QMC unit (non-Ivy, but the best free QMC-in-finance lectures found) |

### 1.3 Requested courses that could not be used (with reasons)

- **Columbia MATH GR5010** exists: Fall 2026, Mikhail Smirnov, MW 7:40–8:55 pm
  (<https://doc.sis.columbia.edu/sel/MATH_Fall2026.html>). **No current syllabus is public.** An older dated W4071
  schedule (Smirnov; Hull and Grinold–Kahn; year not stated) is at <https://www.math.columbia.edu/~smirnov/W4071_2012.htm>.
- **Columbia MATH GR5030 is "Numerical Methods in Finance", not "Stochastic Methods".** The MAFN stochastic-methods
  course is **STAT GR5265** (prereq STAT GR5264). No current GR5265 syllabus was found.
- **Princeton ORF 526**: a Fall 2023 syllabus exists (Liza Rebrova, <https://erebrova.github.io/ORF526_Syllabus.pdf>).
  The **Fall 2026** offering is "Probability for Modern Machine Learning" with **no measure theory**
  (<https://hanin.princeton.edu/prob-ml/>), so it does not fit. **ORF 527 / ORF 535**: no syllabus found. ORF 535
  appears only in old or secondary listings, as "Financial Risk Management".
- **Penn**: no current stochastic-calculus-for-finance syllabus found. The only finds are Wharton FNCE 922 (Fall 2004,
  Cuoco; Duffie text, Steele and Karatzas–Shreve as references,
  <https://finance.wharton.upenn.edu/coursepages/2004Fall/cuoco2-fnce922-fall04.pdf>) and Math 530 (2012).
- **Columbia IEOR E4732 Computational Methods** (Fourier, FD for PDE/PIDE, MC, calibration and filtering): the
  Spring 2026 section page now reads "Section removed". Hirsa as its instructor is **unverified**.
- **Baruch MFE** (<https://mfe.baruch.cuny.edu/curriculum/>): MTH 9831 (Kosygina), MTH 9821 (Stefanica) and MTH 9815
  are listed. **No syllabi are public.** Baruch's page for A. Lesniewski lists "Interest Rate and Credit Models"
  (Spring 2019) according to a search snippet; the page did not render when fetched.
- **NYU Courant MATH-GA 2048** is "Scientific Computing in Finance" (Lindsey/Sonthonnax). No syllabus found.
- **Rates and FX syllabi outside the Ivy League** (both verified): NYU Tandon FRE-GY 7851 Interest Rate Derivatives,
  7 weeks, Yanwen Shang (<https://engineering.nyu.edu/sites/default/files/2024-01/FRE-GY7851-Shang.pdf>), and
  FRE-GY 7301 FX Market (Dehnad/Mehrzad; wk 3 covers IRP and cross-currency swaps, wk 6 FX options and risk reversals,
  <https://engineering.nyu.edu/sites/default/files/2024-11/Foreign_Exchange_Syllabus_Dec_2023_KD_KM_v1.docx.pdf>).
  Both are thin. The rates and FX units below are built mainly from the books.

---

## 2. Data sources (verified pages)

| Source | URL | Used in |
|---|---|---|
| US Treasury Daily Par Yield Curve Rates | <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve> | U2, U12, U13 |
| Fed Board GSW nominal curve (daily Svensson/Nelson–Siegel parameters since 1961; CSV; a staff research product said to be updated weekly, although the page shows "Last Update: November 05, 2019", so check the data's last date before relying on it) | <https://www.federalreserve.gov/data/nominal-yield-curve.htm> | U13 (benchmark for NS/Svensson fits) |
| NY Fed SOFR (page plus Markets Data API) | <https://www.newyorkfed.org/markets/reference-rates/sofr>, API: <https://markets.newyorkfed.org/static/docs/markets-api.html> | U2, U12, U13, U15 |
| ECB €STR (page; history on ECB Data Portal) | <https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/index.en.html>, <https://data.ecb.europa.eu/data/data-categories/financial-markets-and-interest-rates/euro-money-market/euro-short-term-rate-data> | U10, U13, U15 |
| FRED (e.g., SOFR, DGS series, DEXUSEU, DEXBZUS, SP500) | <https://fred.stlouisfed.org> | most labs |
| B3 DI1 settlements and curve methodology (DI x Pré curve from DI1 settlements, flat-forward 252) | Curves Manual: <https://www.b3.com.br/data/files/DF/86/34/95/4F58A8103234E0A8AC094EA8/Curves%20Manual.pdf>; bulk history through the `rb3` package: <https://mirror.linux.duke.edu/cran/web/packages/rb3/vignettes/Fetching-historical-future-rates.html> | U10, U12 |
| ANBIMA ETTJ (Svensson) methodology | <https://www.anbima.com.br/data/files/9A/F4/E3/1F/4805B710B0F024B7882BA2A8/est-termo_metodologia_v2021.pdf> | U12, U13 (benchmark). **The direct download path for daily parameters is unverified.** |
| BCB SGS (CDI, Selic, PTAX) | <https://www3.bcb.gov.br/sgspub/> (series codes to be confirmed at download time) | U10, U13, U15 |
| Option chains (SPX/SPY), needed for implied-rate and smile labs | Snapshot only, through Cboe delayed quotes or `yfinance`. **No free historical option database was verified.** | U2, U6, U15 |
| FX vol quotes (ATM/RR/BF) | **No free source found.** Use the worked market examples in Wystup ch. 1 and Castagna ch. 4 | U11 |
| Cap/swaption vols | **No free source found.** Use textbook data (Pelsser ch. 10, Jäckel "Calibration to European swaptions") | U14 |

---

## 3. Proposed merged syllabus: 16 units, two tracks woven together

**T** = theory track (proofs, exercises, solution manuals). **Q** = quant-dev track, built in two layers:
- **Python research layer** (`Labs/`): notebooks for data, estimation, plots and Bayesian work.
- **C++ library** (`qlib`, grown unit by unit): CMake, unit tests, a header-light design (Armstrong ch. 5–6, 10;
  Schlögl ch. 1–2; Duffy ch. 1–2, 9), with pybind11 bindings so Python can call it from Unit 6 onward.

Every lab has a **pass/fail numeric target**. Book abbreviations: S-I and S-II (Shreve I and II, plus SM = solution
manual), BR (Baxter–Rennie), AR (Arguin), KL (Klebaner), ØK (Øksendal), KS (Karatzas–Shreve), ST (Steele),
GL (Glasserman), JÄ (Jäckel, chapters by title since the book numbers none), HU (Hull 9th Global on disk; SSM = its
solutions manual), GA (Gatheral), BE (Bergomi), DE (Derman et al.), TA (Taleb), NA (Natenberg), PA (Passarelli),
WY (Wystup), CA (Castagna), LI (Lipton), HE (Henrard), NW (Nawalkha et al.), PE (Pelsser), JA (Jarrow),
CB (Carreira–Brostowicz), GR (Greenberg), KPT (Koop–Poirier–Tobias), HI (Hilpisch, chapters by title), DU (Duffy),
AM (Armstrong), SC (Schlögl), JO (Joshi et al.). Haugh notes are linked in Section 1.1.

### Unit 1: No-arbitrage in discrete time: the binomial model and American exercise
- **Goals:** replication; risk-neutral measure as a pricing device; one-period → multi-period; backward induction;
  optimal stopping in a tree; convergence to Black–Scholes.
- **T readings:** S-I ch. 1 (Binomial No-Arbitrage Pricing Model) and ch. 4 (American Derivative Securities), with
  S-I SM; BR ch. 2 (Discrete processes); HU ch. 13 (Binomial trees) and ch. 21.1–21.4; Haugh E4706 notes "Martingale
  Pricing"; JO ch. 2 (option pricing questions).
- **Q lab (C++):** set up `qlib` (CMake, test runner; AM ch. 1–6) and a CRR/Jarrow–Rudd tree engine for European and
  American calls and puts with dividends (SC ch. 3; DU ch. 11–12). Data: none (synthetic), plus one SPY spot or
  vol snapshot as a demo.
- **Measurable output:** European price within 1e-3 of Black–Scholes at N=2000; a log-log convergence plot showing
  O(1/N) with odd/even oscillation; an American-put early-exercise boundary plot; unit tests pass in CI.

### Unit 2: Probability on coin-toss and general spaces; conditional expectation, martingales, state prices. *Implied risk-free rate*
- **Goals:** σ-algebras as information; conditional expectation as projection; martingales and Radon–Nikodym
  derivatives; state-price densities; parity relations as model-free no-arbitrage.
- **T readings:** S-I ch. 2 (Probability Theory on Coin Toss Space), ch. 3 (State Prices) and ch. 5 (Random Walk);
  S-II ch. 1 (General Probability Theory, incl. 1.6 Change of Measure) and ch. 2 (Information and Conditioning);
  AR ch. 1 and ch. 4 (Martingales; 4.2 conditional expectation as projection); KL ch. 2; ST ch. 2; KS ch. 1 (advanced
  reference). Parity and boxes: HU ch. 11 (Properties of stock options; put–call parity); NA ch. 14 (Synthetics) and
  ch. 15 (Option Arbitrage); PA ch. 6 (Put-Call Parity and Synthetics) and ch. 9 ("Building a Box").
- **Q lab (Python):** **estimate the risk-free rate implied by SPX options.** (a) A put–call-parity regression
  C − P = D(T)·(F − K) across strikes for each expiry gives a discount factor and forward. (b) Box-spread rates from
  pairs of strikes. (c) Compare with Treasury bill/par yields (Treasury site) and compounded SOFR (NY Fed API). Data:
  Cboe/yfinance snapshot of SPX European options; Treasury; NY Fed.
- **Measurable output:** an implied zero curve (by expiry) with standard errors; a table of **spreads in bp** against
  T-bills and SOFR; a sanity check that the implied forward lies within the bid/ask band.

### Unit 3: Brownian motion and path construction
- **Goals:** scaled random walks → BM; Gaussian-process view; quadratic variation; Markov property; reflection
  principle and first-passage times; **Brownian bridge**; Lévy construction.
- **T readings:** S-II ch. 3 (Brownian Motion, 3.1–3.7) and 4.7 (Brownian Bridge); AR ch. 2 (Gaussian Processes) and
  ch. 3 (Properties of BM); KL ch. 3; ST ch. 3 and ch. 5 (Richness of Paths); KS ch. 2; BR ch. 3; GL 3.1 (Brownian
  Motion: random walk, Brownian bridge and PCA constructions).
- **Q lab (Python → C++):** implement three path builders (incremental/Cholesky, **Brownian bridge**, **PCA**) behind
  one `PathGenerator` interface. Check them against theory. Data: none. *These builders feed straight into the QMC unit.*
- **Measurable output:** empirical covariance within 1% of min(s,t); realised QV error falling as n^{-1/2};
  P(max W > a) from simulation within 3 standard errors of 2(1 − Φ(a/√T)) (with a correction for discrete
  monitoring, GL 6.4); plots of the variance captured by the first k PCA vs bridge components.

### Unit 4: The Itô integral and the Itô–Doeblin formula (one and several dimensions)
- **Goals:** simple → general integrands; Itô isometry; Itô formula; product rule; Lévy characterisation; martingale
  representation (statement).
- **T readings:** S-II ch. 4 (4.1–4.4, 4.6) with S-II SM ch. 4; AR ch. 5 (Itô Calculus) and ch. 6 (Multivariate Itô
  Calculus); ØK ch. 3 (Itô Integrals) and ch. 4 (Itô Formula and Martingale Representation); ST ch. 6–8; KL ch. 4;
  KS ch. 3 (advanced); HU ch. 14 (Wiener processes and Itô's lemma).
- **Q lab (Python, plus C++ RNG layer):** (a) check ∫W dW = (W_T² − T)/2 and the Itô isometry numerically; show
  left-point (Itô) and midpoint (Stratonovich) Riemann sums converging to different limits. (b) C++: a seeded,
  reproducible RNG layer (`std::mt19937_64` plus inverse-normal; JÄ "Pseudo-random numbers", "Non-uniform variates";
  DU ch. 26).
- **Measurable output:** a table of the Itô–Stratonovich gap against T/2; isometry error below 1% at 10⁶ paths;
  RNG passes basic moment and KS tests, with bitwise-identical streams from a fixed seed.

### Unit 5: SDEs, discretisation, Markov property, Feynman–Kac, PDEs and the American free boundary
- **Goals:** existence and uniqueness; GBM, OU and CIR solutions; Euler and Milstein strong/weak orders; generator
  and Kolmogorov equations; Feynman–Kac; finite differences for Black–Scholes; American put as a free-boundary or
  linear-complementarity problem.
- **T readings:** S-II ch. 6 (Connections with PDEs) and ch. 8 (American Derivative Securities); AR ch. 7 (Itô
  Processes and SDEs; 7.4 numerical simulation) and ch. 8 (Markov Property; Kolmogorov; Feynman–Kac); ØK ch. 5, 7, 8
  and ch. 10 (optimal stopping); ST ch. 9, 11 and 15 (Feynman–Kac Connection); KS ch. 4–5 (advanced); GL ch. 6
  (Discretization Methods); JÄ "Process driven sampling" (strong vs weak convergence; Euler/Milstein); HU ch. 21.8
  (finite differences).
- **Q lab (C++):** (a) Euler and Milstein for GBM and CIR (full truncation), with strong and weak errors measured.
  (b) A Crank–Nicolson solver for Black–Scholes and an American put solved by PSOR or Brennan–Schwartz (DU ch. 20–21;
  SC ch. 5). Data: none.
- **Measurable output:** fitted convergence slopes (strong: Euler ≈ 0.5, Milstein ≈ 1.0; weak: Euler ≈ 1.0);
  Crank–Nicolson price error O(Δt² + ΔS²) on a log-log plot; American put matching the Unit 1 tree to 1e-3.

### Unit 6: Risk-neutral pricing, Girsanov, Black–Scholes–Merton and analytic, higher-order Greeks
- **Goals:** Girsanov; martingale representation and completeness; the FTAPs; dividends, forwards vs futures;
  closed-form Greeks (delta, gamma, vega, theta, rho, **vanna, volga, charm, speed**); discrete-hedging P&L.
- **T readings:** S-II ch. 5 (Risk-Neutral Pricing) and ch. 7 (Exotic Options); AR ch. 9 (Change of Probability) and
  ch. 10 (10.4 BS; **10.5 Greeks**; 10.6 risk-neutral pricing); BR ch. 3–4; ST ch. 10, 12–14; KL ch. 10–11;
  HU ch. 15 (BSM) and **ch. 19 (The Greek letters)**, with SSM; **TA ch. 7–11 (Delta; Gamma and Shadow Gamma; Vega
  and the Volatility Surface; Theta and Minor Greeks; Greeks' behaviour)**; NA ch. 7 and 9 (Risk Measurement I and
  II), ch. 8 (Dynamic Hedging); PA ch. 2 (Greek Philosophy), ch. 7 (Rho), ch. 13 (Gamma scalping); DE ch. 5–7 (P&L of
  hedged options; discrete hedging; transaction costs); Haugh E4707 "Black-Scholes and the Volatility Surface".
- **Q lab (C++ + Python):** analytic BS module with all first- and second-order Greeks plus speed and charm, a
  Newton/Brent implied-vol solver (DU Appendix 2) and pybind11 bindings. A Python experiment then delta-hedges at
  frequencies N = 1…252 under simulated GBM, and once on a historical SPY path. Data: FRED SP500 or yfinance SPY.
- **Measurable output:** every analytic Greek matches central finite differences to 1e-6 relative error; the std of
  hedging P&L scales as N^{-1/2} (fitted slope within ±0.05; DE ch. 6); IV solver round-trips to 1e-10.

### Unit 7: Monte Carlo pricing, variance reduction and simulation Greeks (FD, pathwise, likelihood ratio). Longstaff–Schwartz
- **Goals:** CLT error bars; antithetic, control-variate, stratified and importance sampling; **bump-and-revalue with
  common random numbers**; **pathwise** vs **likelihood-ratio** estimators (smooth vs discontinuous payoffs); LSM for
  Americans.
- **T readings:** GL ch. 1, 2, ch. 4 (Variance Reduction), **ch. 7 (Estimating Sensitivities: 7.1 FD, 7.2 pathwise,
  7.3 likelihood ratio)** and ch. 8 (American Options; 8.6 regression); JÄ "Variance reduction techniques" and
  **"Greeks"** (FD with path recycling, pathwise, likelihood ratio); Haugh E4703 notes (var. red.; **Estimating the
  Greeks**); HI "Monte Carlo Simulation" and "Valuation of American Options by Simulation"; AM ch. 9 (MC pricing in
  C++); DU ch. 31–32; HU ch. 21.6–21.7, 27.8.
- **Q lab (C++):** a templated MC engine (payoff × model × path generator × estimator) with delta, gamma and vega for
  European, digital and down-and-out options computed three ways (FD+CRN, pathwise, LR), plus a Longstaff–Schwartz
  American put. Multithreaded with `std::thread` (AM ch. 20; DU ch. 28–29).
- **Measurable output:** a table of variance per path and work-normalised RMSE for each estimator × payoff
  (expectations: pathwise fails for the digital, LR has the highest variance, FD without CRN blows up as h → 0);
  LSM put within 2 SE of the Unit 5 PDE price; parallel speed-up ≥ 0.7 × cores.

### Unit 8: Algorithmic and adjoint differentiation (AAD)
- **Goals:** computational graphs; tangent vs adjoint mode; tape and operator overloading; cost theorem (the adjoint
  costs about 4× the primal, independent of the number of inputs); AAD inside MC (pathwise + adjoint, "Smoking
  adjoints"); payoff smoothing for digitals; AAD through calibration via the implicit function theorem.
- **T readings:** **HE Appendix C.3 (Algorithmic differentiation)**; GL 7.2 (pathwise, which is what AAD
  differentiates); Capriotti FRE 6931 outline (Section 1.2) as the topic order. Primary text **not on disk**: Savine
  2018 (Section 4). Free papers to add to `Leituras/`: Giles & Glasserman, "Smoking adjoints" (Risk 2006), and
  Capriotti & Giles survey <https://ar5iv.arxiv.org/html/1107.1831>; Giles AAD review
  <https://people.maths.ox.ac.uk/gilesm/files/AAD_Review.pdf>.
- **Q lab (C++):** a minimal reverse-mode tape (node arena, operator-overloaded `Number`, adjoint sweep) plugged into
  the Unit 7 engine. Compute all deltas and vegas of a 50-asset basket option, and DV01s of the Unit 12 curve.
  Compare with FD.
- **Measurable output:** adjoint Greeks match FD to 1e-6; **adjoint cost ÷ price cost ≤ 5** across 10 to 500 inputs
  (a flat line) while FD cost grows linearly; tape memory per path reported.

### Unit 9: Quasi-Monte Carlo
- **Goals:** discrepancy and the **Koksma–Hlawka** inequality; Halton, Sobol (direction numbers), Faure/Niederreiter;
  lattice rules; **Owen scrambling** and random shifts (**randomised QMC** and its error estimates from independent
  replicates); **Brownian bridge / PCA** to concentrate variance; **effective dimension** (truncation/superposition,
  ANOVA).
- **T readings:** **GL ch. 5 (5.1 General Principles; 5.2 Low-Discrepancy Sequences; 5.3 Lattice Rules; 5.4
  Randomized QMC; 5.5 The Finance Setting)**; **JÄ "Low-discrepancy numbers"** (Discrepancy, Halton, Sobol',
  Niederreiter, pairwise projections, empirical discrepancies) and the **"Path construction"** section of "Variance
  reduction techniques"; Haugh E4703 "Other Topics" slides; Oxford QMC slides (Section 1.2); free Owen QMC chapters
  (Section 4). (The on-disk "quasi-monte carlo" PDF covers an econometric application only; see Section 0.)
- **Q lab (Python with `scipy.stats.qmc`, then C++):** price an arithmetic Asian (d = 64, 256) and a 32-asset basket by
  MC, Sobol+incremental, Sobol+Brownian bridge and Sobol+PCA, each **scrambled with 32 independent replicates**.
  Estimate truncation effective dimension from ANOVA variance shares. Port the Sobol generator to C++ with Joe–Kuo
  direction numbers and test it against scipy.
- **Measurable output:** log-log RMSE vs N (MC slope ≈ −0.5; RQMC + bridge/PCA steeper, around −0.8 to −1, reported
  as fitted); a variance-reduction factor table; the effective dimension (share of variance in the first k
  coordinates) for each construction; the C++ Sobol points equal scipy's unscrambled points bit for bit.

### Unit 10: Change of numeraire, FX and quantos. *Covered interest parity and the Brazilian "cupom cambial"*
- **Goals:** numeraires and forward measures; foreign/domestic measures; CIP; Garman–Kohlhagen; Siegel; quanto drift
  adjustment; cross-currency basis.
- **T readings:** S-II ch. 9 (Change of Numeraire: 9.2 numeraire, **9.3 foreign and domestic risk-neutral
  measures**, 9.4 forward measures); BR ch. 4 (Pricing market securities) and ch. 6 (Bigger models); KL ch. 11 (Stock
  and FX Options); HU 5.10 (currency forwards/futures), 17.2 and 17.5 (currency options), ch. 28 (Martingales and
  measures), ch. 30 (Convexity, timing, **quanto** adjustments); WY 1.3–1.4 (currency options; BS valuation; **1.4.2
  A Note on the Forward**) and **1.7.10 Quanto Options**; CA ch. 1 (FX market) and ch. 2 (pricing models); LI Part I
  ch. 1 and Part IV (chapters after 7 unverified); PE 2.1.3 (change of numeraire) and 2.1.6 (FX options);
  **CB ch. 5 (FX in Brazil; DOL) and ch. 6 (USD onshore rates: DDI, FRC, cupom curve calibration)**; Haugh E4707
  "FX, ADRs and Quanto Securities".
- **Q lab (Python + C++):** (a) **CIP lab:** USD/BRL onshore implied dollar rate (cupom cambial) from B3 DOL futures,
  the DI1 curve and PTAX, compared with SOFR (NY Fed). Also EUR/USD implied basis from spot (FRED DEXUSEU), SOFR and
  €STR, if forward points are available. **The free EUR/USD forward-point source is unverified;** otherwise do BRL
  only. (b) **C++:** Garman–Kohlhagen pricer with domestic and foreign rho; a quanto-forward and quanto-call pricer
  checked by MC under the domestic measure.
- **Measurable output:** a time series of the **cupom − SOFR spread in bp** with commentary on convertibility and
  country risk (CB ch. 6); GK price and Greeks matching MC within 2 SE; quanto adjustment exp(−ρσ_Sσ_X T) recovered
  by MC to 3 significant figures.

### Unit 11: The FX volatility smile and FX Greeks
- **Goals:** spot vs forward delta, premium-adjusted delta; ATM conventions (ATM-fwd, delta-neutral straddle);
  **25Δ/10Δ risk reversals and butterflies** (market vs smile strangle); strike ↔ delta inversion; Vanna–Volga and
  SABR/Malz-type interpolation; vega/vanna/volga risk of an FX book.
- **T readings:** **WY 1.4.3 (Vanilla Greeks), 1.4.6 (Quotation Conventions), 1.4.7–1.4.10 (Strike/Volatility in
  terms of delta; Greeks in terms of deltas), 1.5.3–1.5.8 (Volatility smile; ATM interpolation; smile conventions;
  ATM definition; pillar interpolation), 1.6.2 Risk Reversal, 1.6.5 Butterfly**; **CA ch. 3 (Dynamic Hedging and
  Volatility Trading), ch. 4 (The Volatility Surface), ch. 8 (Risk Management Tools)**; HU 20.2 (smile for foreign
  currency options); DE ch. 8–9 (smile facts; no-arbitrage bounds); CB 2.5 ("The 3 Ts in FX option pricing").
- **Q lab (Python):** build a full EUR/USD or USD/BRL smile per tenor from ATM/RR25/BF25/RR10/BF10 quotes, handling
  all delta conventions; fit Vanna–Volga and SABR; reprice the market strangle. Data: **worked quote sets from WY
  ch. 1 / CA ch. 4** (no free FX vol feed found).
- **Measurable output:** strike-from-delta solver round-trips to 1e-10; market-strangle repricing error < 0.01 vol
  pt; no butterfly arbitrage (non-negative implied density, DE ch. 9); a bucketed vega/vanna/volga report for a sample
  book.

### Unit 12: Yield-curve construction and the risk-free rate: bootstrapping, multi-curve, OIS/SOFR/€STR/CDI, DV01 and key-rate deltas
- **Goals:** day counts and compounding; bootstrapping deposits, futures and swaps; interpolation choices and their
  effect on forwards and hedges; OIS discounting and multi-curve (discount vs projection curves); the BRL DI1 curve
  (business-day 252 compounding, flat-forward); **DV01, bucketed key-rate deltas, Jacobian/par-to-zero risk
  transformation**.
- **T readings:** HU ch. 4 (Interest rates: 4.5 Treasury zero rates, 4.6 forward rates, 4.8–4.9 duration/convexity),
  ch. 6 (Interest rate futures), ch. 7 (Swaps), **ch. 9 (OIS discounting, credit issues, funding costs: 9.1 the
  risk-free rate, 9.2 OIS rate, 9.3 OIS discounting)**, ch. 33 (Swaps revisited); **HE ch. 2 (Multi-curve
  Foundations), ch. 4 (Interpolation), ch. 5 (Curve Calibration: 5.6 root-finding and Jacobian), ch. 6 (OIS,
  compounded coupons, portfolio hedging), Appendix B (Conventions)**; NW ch. 2 and **ch. 9 (Key Rate Durations)**;
  JA ch. 4 (Term Structure); **CB ch. 3 (BRL rates; DI1; "my first numéraire"), ch. 4 (zero curve, smoothing,
  sensitivities, P&L attribution)**; B3 Curves Manual.
- **Q lab (C++ + Python):** a generic bootstrapper (instrument → residual → Newton on pillars) with pluggable
  interpolation (linear-on-log-DF, flat-forward-252, monotone convex). Build (a) the US Treasury zero curve from par
  yields, (b) the **BRL Pré curve from B3 DI1 settlements**, and (c) a SOFR/€STR OIS curve from published fixings
  plus any free swap quotes (**a free OIS swap-quote source is unverified**; fallback is the curve shapes in
  HE ch. 5.13 examples). Risk: DV01 and key-rate deltas by bump and by AAD (Unit 8).
- **Measurable output:** every input instrument reprices to < 0.01 bp; forward-curve plots under three
  interpolations; key-rate deltas summing to parallel DV01 within 0.5%; AAD vs bump agreement to 1e-6; the DI1
  curve reproducing the B3 DI x Pré vertices to < 0.1 bp.

### Unit 13: Term-structure estimation: Nelson–Siegel/Svensson, Diebold–Li, and Vasicek/CIR/Hull–White by MLE and Kalman filter
- **Goals:** parametric curves; Diebold–Li dynamic NS (AR factors, forecasting); affine short-rate likelihoods
  (Vasicek Gaussian, CIR non-central χ²); state-space form, Kalman filter MLE and smoother; P- vs Q-parameters and the
  market price of risk.
- **T readings:** **NW ch. 3 (Estimation of the Term Structure)** and ch. 10 (PCA); **JA ch. 17 (Parameter
  Estimation)** and ch. 5 (Evolution of the Term Structure); S-II 6.5 (Interest Rate Models) and 10.2 (Affine-Yield
  Models); KL ch. 12 (Bonds, Rates, and Options); PE ch. 3 (Vasicek methodology); **ØK ch. 6 (The Filtering Problem,
  i.e. Kalman–Bucy)**; GR ch. 10 (Time Series); KPT ch. 17–18 (Stationary and nonstationary time series models). The
  Diebold–Li paper itself is not on disk (Section 4).
- **Q lab (Python):** (a) NS and Svensson fits to daily Treasury par yields, benchmarked against the **Fed GSW
  Svensson** yields and **ANBIMA ETTJ**. (b) Diebold–Li two-step and one-step (Kalman) estimation with 1/6/12-month
  forecasts. (c) Vasicek and CIR by exact MLE on SOFR, €STR and CDI (BCB SGS); Hull–White θ(t) fitted to the
  Unit 12 curve. (d) Bayesian NS: Gibbs sampler for the factor VAR (GR ch. 7–8).
- **Measurable output:** in-sample fitting RMSE in bp against GSW; **out-of-sample forecast RMSE vs random walk**
  (Diebold–Mariano test reported); Vasicek/CIR parameter estimates with asymptotic SEs; Kalman log-likelihood
  matching a brute-force Gaussian likelihood on a small sample to 1e-8; posterior bands for NS factors.

### Unit 14: Short-rate, HJM and LMM models; caps, floors, swaptions; rates vega buckets
- **Goals:** Black/Bachelier for caplets and swaptions; Hull–White trees and analytic ZCB options; HJM drift
  condition; LMM under terminal and spot measures; drift approximations; calibration to caps and swaptions; Bermudan
  swaptions; **vega buckets** and correlation risk.
- **T readings:** S-II ch. 10 (Term-Structure Models: 10.3 HJM, 10.4 Forward LIBOR Model); BR ch. 5 (Interest rates);
  HU ch. 29 (Standard market models), ch. 31 (Models of the short rate), **ch. 32 (HJM, LMM, and multiple zero
  curves)**; **PE ch. 4 (Forward-risk-adjusted measure), ch. 5 (Hull–White model: 5.3 trinomial tree), ch. 8 (LIBOR
  and Swap Market Models), ch. 9 (Markov-Functional), ch. 11 (Convexity Correction)**; JA ch. 14 (Swaps, Caps, Floors,
  and Swaptions) and ch. 15 (Exotics); GL 3.3 (Gaussian short rate), 3.4 (square-root diffusions), 3.6–3.7 (forward
  rate models); JÄ "Monte Carlo in the BGM/J framework" (factorisation, Bermudan swaptions, calibration to European
  swaptions, predictor–corrector); SC ch. 8 (HJM in C++); HE ch. 7 (Options and spread modelling; 7.9 LMM on multiple
  curves) and Appendix A (Gaussian HJM); NW ch. 8 (Hedging with swaps and IR options using the LMM); CB ch. 7 (IDI
  options, DI future options).
- **Q lab (C++):** a Hull–White trinomial tree (PE 5.3) on the Unit 12 curve, calibrated to a co-terminal swaption
  strip; an LMM Monte Carlo (predictor–corrector) pricing caps and a Bermudan swaption by LSM; vega buckets by AAD
  (Unit 8). Data: Unit 12 curve; textbook vol grids (no free vol source).
- **Measurable output:** HW tree ZCB prices match the analytic formula to 1e-8; calibration RMSE in bp of normal vol;
  LMM caplets reprice Black to within 2 SE; a Bermudan price lower bound (LSM); a vega-bucket heat map
  (expiry × tenor).

### Unit 15: Local volatility, stochastic volatility and jumps
- **Goals:** Dupire; Heston (characteristic function, Fourier/COS pricing, QE or full-truncation simulation);
  forward variance and variance swaps; Merton and Bates jumps; smile dynamics (sticky strike/delta); vanna–volga
  intuition from SV.
- **T readings:** **GA ch. 1–3, ch. 5 (Adding Jumps), ch. 11 (Volatility Derivatives)**; **BE ch. 2 (Local
  volatility), ch. 4–8 (SV intro; variance swaps; Heston; forward variance models; smile of SV models), ch. 12
  (LSV)**; DE ch. 14–17 (LV), ch. 19–21 (SV), ch. 22–23 (jump-diffusion); S-II ch. 11 (Jump Processes; 11.7 call in a
  jump model); KL ch. 9 (Pure Jump Processes); AR 10.9 (SV models); HU ch. 20 and 27.1–27.3; HI "Fourier-Based Option
  Pricing", "Model Calibration", "General Model Framework"; Haugh E4707 "Local/Stochastic Vol/Jumps".
- **Q lab (Python + C++):** calibrate Heston and Bates by Fourier pricing to one SPX smile snapshot (HI "Model
  Calibration"); extract a Dupire surface; simulate Heston in C++ (full-truncation Euler; QE if Andersen 2008 is
  added) and price a barrier under LV vs SV with the same vanillas.
- **Measurable output:** calibration RMSE in vol points; Fourier vs MC agreement within 2 SE; LV-vs-SV barrier price
  difference reported as a model-risk number.

### Unit 16: Capstone: Bayesian calibration and filtering (MCMC, particle filters) plus library integration
- **Goals:** Bayesian inference for diffusion parameters (Euler likelihood, data augmentation); Metropolis–Hastings
  and Gibbs; convergence diagnostics; **bootstrap particle filter** for latent volatility; particle-marginal MH;
  posterior predictive pricing (parameter uncertainty → price bands).
- **T readings:** **GR Part II (ch. 5 Classical Simulation, ch. 6 Basics of Markov Chains, ch. 7 Simulation by MCMC
  Methods)**, ch. 10 (Time Series); **KPT ch. 11 (Basics of Bayesian Computation: 11.3 Gibbs and MH), ch. 14 (Latent
  Variable Models), ch. 17 (Stationary time series)**; ØK ch. 6 (Filtering); Haugh E4703 **"MCMC and Bayesian
  Modeling"** and SSRN tutorial; JO ch. 3 and ch. 5 (probability and numerics interview questions) for final review.
- **Q lab (Python, with C++ likelihood kernels through pybind11):** (a) **Bayesian Vasicek/CIR** on SOFR, €STR and
  CDI: MH or Gibbs on (κ, θ, σ), posterior predictive of 1-year rates, comparison with the Unit 13 MLE. (b) **SV
  model on S&P 500 returns** (FRED SP500): bootstrap particle filter for latent log-variance, then PMMH for its
  parameters. (c) **Bayesian Heston**: posterior over (κ, θ, ξ, ρ, v0) from the Unit 15 smile with a vol-error
  likelihood; push the posterior through a barrier price. Packaging: `qlib` as a pip-installable extension with CI.
- **Measurable output:** R-hat < 1.01 and ESS > 400 for all parameters; posterior means within 2 posterior SD of MLE
  (U13); a particle-filter log-likelihood variance ≈ 1 at the chosen N (tuning rule); 90% posterior-predictive
  coverage on a hold-out window; **barrier price credible interval** against the point-calibrated price.

### Coverage check against your required content

| Requirement | Units |
|---|---|
| Binomial, measure-theoretic probability, martingales, BM, Itô, SDEs, Girsanov, risk-neutral pricing, Feynman–Kac/PDEs, numeraire, American, jumps, SV | 1–6, 10, 15 (American: 1, 5, 7) |
| Bayesian labs (MCMC calibration, particle filter, Bayesian yield curve) | 13(d), 16(a–c) |
| Risk-free-rate estimation (bootstrap, NS/Svensson, Diebold–Li, multi-curve OIS/SOFR/€STR/CDI, implied r from parity/box, Vasicek/CIR/HW by MLE/Kalman/Bayes) | 2, 12, 13, 16 (futures-implied: DI1 in 12, DOL/DDI in 10) |
| Rates and FX (short rate, HJM/LMM, caps/floors/swaptions, CIP, GK, smile conventions RR/BF, quanto) | 10, 11, 14 |
| Greeks: analytic, FD, pathwise, LR, AAD, higher-order, DV01, key-rate, vega buckets | 6, 7, 8, 11, 12, 14 |
| QMC: Halton, Sobol, Owen, Koksma–Hlawka, bridge/PCA, effective dimension, RQMC errors | 3, 9 |

---

## 4. The most important missing books (8)

| # | Book | Gap it fills | Free? |
|---|---|---|---|
| 1 | **L. Andersen & V. Piterbarg, *Interest Rate Modeling*, Vols I–III** (Atlantic Financial Press, 2010) | Production rates modelling: multi-curve, HW/quasi-Gaussian, LMM/SV-LMM, calibration, **vega and key-rate risk**, and (in Vol I) the MC/PDE/AAD-style numerics. The reference behind Units 12 and 14 | No |
| 2 | **D. Brigo & F. Mercurio, *Interest Rate Models: Theory and Practice*, 2nd ed.** (Springer, 2006) | Short-rate (HW, CIR++) and LMM calibration to caps and swaptions in detail; complements Pelsser | No |
| 3 | **A. Savine, *Modern Computational Finance: AAD and Parallel Simulations*** (Wiley, 2018) | The only on-disk AAD coverage is Henrard App. C.3, so this is the main text for Unit 8 and parallel MC in C++17 | Book: no. **Companion C++17 code is free** on GitHub: <https://github.com/asavine/CompFinance> |
| 4 | **M. Joshi, *C++ Design Patterns and Derivatives Pricing*, 2nd ed.** (CUP, 2008) | OO pricing-library design (payoff/option/RNG/path/statistics gatherers), the architecture for `qlib` | No |
| 5 | **C. Lemieux, *Monte Carlo and Quasi-Monte Carlo Sampling*** (Springer, 2009) | Full QMC theory (digital nets, scrambling, RQMC variance, effective dimension), which the disk lacks (Section 0, item 2) | No. **Free alternative:** Art Owen's draft QMC chapters (a third-party copy, "Monte Carlo Book: the Quasi-Monte Carlo parts", 2019, carries a do-not-redistribute notice; an author-hosted copy on <https://artowen.su.domains> is **unverified**) |
| 6 | **L. Ballabio, *Implementing QuantLib*** (Leanpub) | Real production C++ design: term structures, instruments/engines, observer pattern | **Yes:** minimum price $0 on Leanpub (<https://leanpub.com/implementingquantlib>); QuantLib source at <https://github.com/lballabio/QuantLib> |
| 7 | **B. Tuckman & A. Serrat, *Fixed Income Securities*, 4th ed.** (Wiley, 2022) | Practitioner fixed income after LIBOR: SOFR/OIS, DV01, key-rate and PCA hedging, futures, swaps | No |
| 8 | **S. Särkkä, *Bayesian Filtering and Smoothing*** (CUP, 2013; 2nd ed. 2023) | Kalman, EKF/UKF and **particle filters** done rigorously, for Units 13 and 16 | An author-hosted PDF is commonly reported; **unverified in this search** |

Honourable mentions (not checked further): Diebold & Rudebusch, *Yield Curve Modeling and Forecasting* (Princeton
UP, 2013), for Unit 13; Björk, *Arbitrage Theory in Continuous Time* (required in NYU FRE-GY 6233, verified above);
Back, *A Course in Derivative Securities* (Haugh E4707 reference, verified).

---

## 5. Source list (all URLs used)

- Haugh teaching index: <https://martin-haugh.github.io/teaching>. E4706: <https://martin-haugh.github.io/teaching/foundations-fe>. E4707: <https://martin-haugh.github.io/teaching/cts-time-models>. E4703: <https://martin-haugh.github.io/teaching/monte-carlo>
- Logistics PDFs: <https://martin-haugh.github.io/files/FoundationsFE/Syllabus-FoundationsFE_2016.pdf>, <https://martin-haugh.github.io/files/ContinuousFE/IEOR_E4707_Logistics_2013.pdf>, <https://martin-haugh.github.io/files/MonteCarlo/IEOR-E703-Logistics-2017.pdf>
- Columbia SIS: <https://doc.sis.columbia.edu/subj/IEOR/E4706-20243-V01>, <https://doc.sis.columbia.edu/subj/MATH/G5030-20263-001/>, <https://doc.sis.columbia.edu/subj/MATH/G5030-20251-002/>, <http://doc.sis.columbia.edu/subj/IEOR/E4724-20253-001/>, <https://doc.sis.columbia.edu/subj/IEOR/E4732-20261-001/>, <https://doc.sis.columbia.edu/sel/MATH_Fall2026.html>; MSFE curriculum: <https://ieor.columbia.edu/msfe-curriculum>; MAFN curriculum: <https://www.math.columbia.edu/mafn/our-curriculum>; GR5260: <https://www.math.columbia.edu/~kyn/GR5260%20syllabus%20spring%202023.pdf>; Smirnov W4071: <https://www.math.columbia.edu/~smirnov/W4071_2012.htm>
- CMU 46-944: <https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/944-scalc-finance1>, <https://www.cmu.edu/mscf/academics/curriculum/46944-stochastic-calculus-i.html>
- Cornell: <https://classes.cornell.edu/browse/roster/FA26/class/ORIE/5600>, <https://classes.cornell.edu/browse/roster/SP25/class/ORIE/5610>
- Princeton: <https://erebrova.github.io/ORF526_Syllabus.pdf>, <https://hanin.princeton.edu/prob-ml/>, <https://rtg.princeton.edu/courses/index.html>
- Penn: <https://finance.wharton.upenn.edu/coursepages/2004Fall/cuoco2-fnce922-fall04.pdf>, <https://strain.math.upenn.edu/12ma530/530Syllabus12.pdf>
- NYU: <https://math.nyu.edu/~goodman/teaching/StochCalc2019/details.html>, <https://math.nyu.edu/~goodman/teaching/StochCalc2022/StochasticCalculus.html>, <https://bulletins.nyu.edu/graduate/arts-science/courses/math-ga/>, <https://engineering.nyu.edu/sites/default/files/2025-11/Syllabus6233Spring26.docx%20%283%29.pdf>, <https://engineering.nyu.edu/sites/default/files/2022-01/syllabus%20%284%29.pdf>, <https://engineering.nyu.edu/sites/default/files/2024-01/FRE-GY7851-Shang.pdf>, <https://engineering.nyu.edu/sites/default/files/2024-11/Foreign_Exchange_Syllabus_Dec_2023_KD_KM_v1.docx.pdf>
- MIT: <https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/calendar/>, <https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/pages/calendar/>
- Baruch: <https://mfe.baruch.cuny.edu/curriculum/>, <https://mfe.baruch.cuny.edu/alesniewski/>
- Oxford QMC: <https://people.maths.ox.ac.uk/gilesm/mc/mc/lec13.pdf>, <https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8563>, <https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8564>
- AAD: <https://ar5iv.arxiv.org/html/1107.1831>, <https://people.maths.ox.ac.uk/gilesm/files/AAD_Review.pdf>, <https://github.com/asavine/CompFinance>
- Bayesian: <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3759243>, <https://martin-haugh.github.io/files/MonteCarlo/MCMC_Bayes.pdf>
- Books and TOCs: Hull 10th (Pearson): <https://pearson.com/en-us/subject-catalog/p/options-futures-and-other-derivatives/P200000008765/9780134472089>; Taleb (Wiley): <https://gov.wiley.com/WileyCDA/WileyTitle/productCd-0471152803,descCd-tableOfContents.html>; Lipton (library record): <https://libcat.library.tamu.edu/Record/in00001665382>; Arguin: <https://bookstore.ams.org/AMSTEXT/53>; Baxter–Rennie: <https://www.cambridge.org/core/books/financial-calculus/discrete-processes/39F016B9F577919A6B9E1438CDFCA56F>; Ballabio: <https://leanpub.com/implementingquantlib>
- Data: Treasury <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve>; Fed GSW <https://www.federalreserve.gov/data/nominal-yield-curve.htm>; NY Fed SOFR <https://www.newyorkfed.org/markets/reference-rates/sofr>; ECB €STR <https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/index.en.html>; FRED <https://fred.stlouisfed.org>; B3 Curves Manual <https://www.b3.com.br/data/files/DF/86/34/95/4F58A8103234E0A8AC094EA8/Curves%20Manual.pdf>; rb3 <https://mirror.linux.duke.edu/cran/web/packages/rb3/vignettes/Fetching-historical-future-rates.html>; ANBIMA ETTJ methodology <https://www.anbima.com.br/data/files/9A/F4/E3/1F/4805B710B0F024B7882BA2A8/est-termo_metodologia_v2021.pdf>
