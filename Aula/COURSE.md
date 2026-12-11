# Stochastic Calculus for Quantitative Finance and Derivatives (quant-dev track): course page

Self-study course, built 2026-12-11 from the syllabus research in `.agent/notes/syllabus-research.md` (every
course fact below was checked there against a fetched page or PDF; "unverified" marks are kept). Unit × book
map and missing books: `rules/99_course_program.md`. Per-unit plan: `Map/class-plan.md`.

- **Scope:** discrete- and continuous-time no-arbitrage pricing, Brownian motion and Itô calculus, SDEs and
  PDEs, Girsanov and numeraires, Greeks of every type, Monte Carlo and quasi-Monte Carlo, AAD, FX and the FX
  smile, yield curves and the risk-free rate, short-rate/HJM/LMM, local and stochastic volatility with jumps,
  and Bayesian calibration and filtering.
- **Two tracks:** **T** (theory: Shreve I/II and solution manuals, exercises) and **Q** (quant dev: Python
  notebooks in `Labs/`, a C++20 library `Labs/qlib/` grown unit by unit with CMake, CTest and pybind11).
- **Per unit:** deck `Aula/class-NN/class-NN-<slug>.pdf`, rule file `rules/NN_<slug>.md`, lab
  `Labs/lab-NN-<slug>/README.md` with a pass/fail numeric target.

## Model courses

### Primary: Martin Haugh, Columbia IEOR (E4706 → E4707 → E4703)

| Course | Term, instructor | Page | Topics and time allocation (from the logistics PDFs) | Grading |
|---|---|---|---|---|
| IEOR E4706 Foundations of Financial Engineering | Fall 2016, M. Haugh (TA Brian Ward); flipped format | <https://martin-haugh.github.io/teaching/foundations-fe>; [syllabus](https://martin-haugh.github.io/files/FoundationsFE/Syllabus-FoundationsFE_2016.pdf) | forwards, swaps, futures, options, parity, binomial 1.5 wk; discrete-time martingale pricing 2 wk; term-structure lattices (Ho–Lee, BDT) 1 wk; mean-variance/CAPM 1 wk; intro stochastic calculus 1 wk; Black–Scholes, Greeks, vol surface 1.5 wk; discrete-time credit 1.5 wk; real options 1 wk; other 1.5 wk | assignments 20%, midterm 35%, final 45% |
| IEOR E4707 Financial Engineering: Continuous-Time Models | Fall 2013, M. Haugh, TR 10:10–11:25 | <https://martin-haugh.github.io/teaching/cts-time-models>; [logistics](https://martin-haugh.github.io/files/ContinuousFE/IEOR_E4707_Logistics_2013.pdf) | T1 discrete-time martingale pricing 2.5 lectures; T2 stochastic calculus 2.5; T3 Black–Scholes, Greeks, vol surface 3; T4 FX options, ADRs, quantos 2; T5 local and stochastic vol 2; T6 jump-diffusions 1. References: Back, **Shreve II**, Cvitanić–Zapatero | 20 / 35 / 45 |
| IEOR E4703 Monte-Carlo Simulation | Spring 2017, M. Haugh (TA E. Lelo de Larrea Andrade), TR 11:40–12:55 | <https://martin-haugh.github.io/teaching/monte-carlo>; [logistics](https://martin-haugh.github.io/files/MonteCarlo/IEOR-E703-Logistics-2017.pdf) | generating RVs and processes 1.5 wk; output analysis 0.5; basic variance reduction 2; importance and stratified sampling 2; SDE simulation and multilevel 1; **Greeks via MC** 1; **MCMC** 2.5; other (duality, **QMC**, optimisation, coupling from the past, **particle filtering**) 2. References: Ross, Robert–Casella, **Glasserman**, Brandimarte | 20 / 35 / 45 |

Haugh's notes used by the units: E4707 [Martingale pricing](https://martin-haugh.github.io/files/ContinuousFE/MartingalePricingDiscreteModels.pdf),
[Stochastic calculus](https://martin-haugh.github.io/files/ContinuousFE/stochastic_calculus.pdf),
[BS & vol surface](https://martin-haugh.github.io/files/ContinuousFE/BlackScholesCtsTime.pdf),
[FX, ADRs, quantos](https://martin-haugh.github.io/files/ContinuousFE/FX_Quanto.pdf),
[Local/stoch vol/jumps](https://martin-haugh.github.io/files/ContinuousFE/LocalStochasticJumps.pdf);
E4703 [RV generation](https://martin-haugh.github.io/files/MonteCarlo/MCS_Generate_RVars.pdf),
[Output analysis](https://martin-haugh.github.io/files/MonteCarlo/MCS_Output_Analysis.pdf),
[Var. red. basic](https://martin-haugh.github.io/files/MonteCarlo/MCS_Var_Red_Basic.pdf),
[Var. red. advanced](https://martin-haugh.github.io/files/MonteCarlo/MCS_Var_Red_Advanced.pdf),
[SDEs](https://martin-haugh.github.io/files/MonteCarlo/MCS_SDEs.pdf),
[Greeks](https://martin-haugh.github.io/files/MonteCarlo/MCS_Greeks.pdf),
[MCMC & Bayesian](https://martin-haugh.github.io/files/MonteCarlo/MCMC_Bayes.pdf) (tutorial: [SSRN 3759243](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3759243)),
[Misc. slides](https://martin-haugh.github.io/files/MonteCarlo/MCS_Miscellany_MasterSlides.pdf);
assignments [E4703 Assign1](https://martin-haugh.github.io/files/MonteCarlo/Assign1_2017.pdf) …
[Assign8](https://martin-haugh.github.io/files/MonteCarlo/Assign8_2017.pdf). These are the instructor's last-taught
versions; Columbia still runs the courses (e.g. E4706 Fall 2024 lists Wenpin Tang) with no public current syllabus.

### Secondary (gap fillers)

| Course | Term, instructor | Link | Used for |
|---|---|---|---|
| NYU Tandon FRE-GY 6233 Stochastic Calculus and Option Pricing | Spring 2026, Agnes Tourin | [syllabus](https://engineering.nyu.edu/sites/default/files/2025-11/Syllabus6233Spring26.docx%20%283%29.pdf) | week-by-week pacing against Shreve II (wk 1–2 BM ch. 2–3; wk 3 Itô ch. 4; wk 4 BS; wk 5 martingale approach ch. 5; wk 6 PDE ch. 6; wk 7 Asian ch. 7; wk 9 American by FD; wk 10–11 multidimensional ch. 5, 9; wk 12–13 jumps ch. 11) |
| NYU Tandon FRE 6931 Algorithmic Differentiation and Adjoint Methods in Finance | Spring 2022, Luca Capriotti | [syllabus](https://engineering.nyu.edu/sites/default/files/2022-01/syllabus%20%284%29.pdf) | Unit 8 topic order |
| Columbia MATH GR5030 Numerical Methods in Finance | Fall 2026, Luca Capriotti | <https://doc.sis.columbia.edu/subj/MATH/G5030-20263-001/> | Ivy anchor for numerics (no public syllabus; AAD content unverified) |
| Columbia IEOR E4724 Term Structures & Credit Models | Fall 2025, Luca Capriotti | <http://doc.sis.columbia.edu/subj/IEOR/E4724-20253-001/> | Ivy anchor for Units 12–14 (description only) |
| Columbia MATH GR5260 Programming for Quantitative & Computational Finance | Spring 2023, Ka Yi Ng | [syllabus](https://www.math.columbia.edu/~kyn/GR5260%20syllabus%20spring%202023.pdf) | theory session + Python lab format; yield-curve construction |
| CMU MSCF 46-944 Stochastic Calculus for Finance I | Fall 2022, Gautam Iyer | <https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/944-scalc-finance1> ([HW](https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/944-scalc-finance1/pdfs/hw.pdf), [notes](https://www.math.cmu.edu/~gautam/sj/teaching/2021-22/944-scalc-finance1/pdfs/notes.pdf)) | exam-style problems for Units 3–6 (exams 2019–2022 public) |
| Cornell ORIE 5600 / 5610 | Fall 2026 / Spring 2025, A. Minca | [5600](https://classes.cornell.edu/browse/roster/FA26/class/ORIE/5600), [5610](https://classes.cornell.edu/browse/roster/SP25/class/ORIE/5610) | topic checklist only (no syllabi) |
| MIT 18.S096 Topics in Mathematics with Applications in Finance | Fall 2013 | [calendar](https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/calendar/) | pairing math with practitioner lectures (S18 Itô, S19 BS, S21 SDEs, S23 quanto, S24 HJM) |
| NYU Courant Stochastic Calculus (J. Goodman) | 2019, 2022 | [2019](https://math.nyu.edu/~goodman/teaching/StochCalc2019/details.html), [2022](https://math.nyu.edu/~goodman/teaching/StochCalc2022/StochasticCalculus.html) | simulation-first angle (Units 3–5), importance sampling via Girsanov |
| Oxford QMC lectures (M. Giles / C. Reisinger) | — | [lec13](https://people.maths.ox.ac.uk/gilesm/mc/mc/lec13.pdf), [slides 1](https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8563), [slides 2](https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8564) | Unit 9 (Koksma–Hlawka, Sobol, RQMC, bridge vs PCA) |
| NYU Tandon FRE-GY 7851 Interest Rate Derivatives; FRE-GY 7301 FX Market | 2024 | [7851](https://engineering.nyu.edu/sites/default/files/2024-01/FRE-GY7851-Shang.pdf), [7301](https://engineering.nyu.edu/sites/default/files/2024-11/Foreign_Exchange_Syllabus_Dec_2023_KD_KM_v1.docx.pdf) | thin; rates and FX units are built mainly from the books |

Requested but not usable (no current public syllabus or wrong content): Columbia MATH GR5010; STAT GR5265;
Princeton ORF 526 (Fall 2026 is "Probability for Modern Machine Learning"), ORF 527/535; Penn; Columbia IEOR E4732
(section removed); Baruch MFE; NYU Courant MATH-GA 2048. Details in the syllabus research, §1.3.

## Units

| # | Unit | Deck | Rules | Lab | Mirrors |
|---|---|---|---|---|---|
| 01 | No-arbitrage in discrete time: binomial model and American exercise | `class-01/class-01-binomial-american.pdf` | `rules/01_binomial-american.md` | `Labs/lab-01-binomial-american/` | E4706 (1)–(2) |
| 02 | Probability, conditional expectation, martingales, state prices; implied risk-free rate | `class-02/class-02-probability-martingales-implied-rate.pdf` | `rules/02_probability-martingales-implied-rate.md` | `Labs/lab-02-probability-martingales-implied-rate/` | E4706 (2); E4707 T1 |
| 03 | Brownian motion and path construction | `class-03/class-03-brownian-motion-paths.pdf` | `rules/03_brownian-motion-paths.md` | `Labs/lab-03-brownian-motion-paths/` | E4707 T2; FRE-GY 6233 wk 1–2 |
| 04 | The Itô integral and the Itô–Doeblin formula | `class-04/class-04-ito-calculus.pdf` | `rules/04_ito-calculus.md` | `Labs/lab-04-ito-calculus/` | E4707 T2; FRE-GY 6233 wk 3 |
| 05 | SDEs, discretisation, Feynman–Kac, PDEs, American free boundary | `class-05/class-05-sdes-pdes-feynman-kac.pdf` | `rules/05_sdes-pdes-feynman-kac.md` | `Labs/lab-05-sdes-pdes-feynman-kac/` | E4703 (5); FRE-GY 6233 wk 6, 9 |
| 06 | Girsanov, Black–Scholes–Merton, analytic and higher-order Greeks | `class-06/class-06-girsanov-bsm-greeks.pdf` | `rules/06_girsanov-bsm-greeks.md` | `Labs/lab-06-girsanov-bsm-greeks/` | E4707 T3; FRE-GY 6233 wk 4–5 |
| 07 | Monte Carlo, variance reduction, simulation Greeks, Longstaff–Schwartz | `class-07/class-07-monte-carlo-greeks.pdf` | `rules/07_monte-carlo-greeks.md` | `Labs/lab-07-monte-carlo-greeks/` | E4703 (1)–(4), (6) |
| 08 | Algorithmic and adjoint differentiation (AAD) | `class-08/class-08-aad.pdf` | `rules/08_aad.md` | `Labs/lab-08-aad/` | FRE 6931 |
| 09 | Quasi-Monte Carlo | `class-09/class-09-quasi-monte-carlo.pdf` | `rules/09_quasi-monte-carlo.md` | `Labs/lab-09-quasi-monte-carlo/` | E4703 (8); Oxford QMC |
| 10 | Change of numeraire, FX and quantos; CIP and cupom cambial | `class-10/class-10-numeraire-fx-quanto.pdf` | `rules/10_numeraire-fx-quanto.md` | `Labs/lab-10-numeraire-fx-quanto/` | E4707 T4 |
| 11 | The FX volatility smile and FX Greeks | `class-11/class-11-fx-smile-greeks.pdf` | `rules/11_fx-smile-greeks.md` | `Labs/lab-11-fx-smile-greeks/` | E4707 T4–T5 |
| 12 | Yield-curve construction and the risk-free rate; DV01, key-rate deltas | `class-12/class-12-yield-curve-risk-free.pdf` | `rules/12_yield-curve-risk-free.md` | `Labs/lab-12-yield-curve-risk-free/` | E4706 (3); E4724; GR5260 |
| 13 | Term-structure estimation: NS/Svensson, Diebold–Li, Vasicek/CIR/HW by MLE and Kalman | `class-13/class-13-term-structure-estimation.pdf` | `rules/13_term-structure-estimation.md` | `Labs/lab-13-term-structure-estimation/` | E4724; E4703 (8) |
| 14 | Short-rate, HJM and LMM; caps, floors, swaptions; vega buckets | `class-14/class-14-short-rate-hjm-lmm.pdf` | `rules/14_short-rate-hjm-lmm.md` | `Labs/lab-14-short-rate-hjm-lmm/` | E4706 (3); E4724 |
| 15 | Local volatility, stochastic volatility and jumps | `class-15/class-15-local-stoch-vol-jumps.pdf` | `rules/15_local-stoch-vol-jumps.md` | `Labs/lab-15-local-stoch-vol-jumps/` | E4707 T5–T6 |
| 16 | Capstone: Bayesian calibration and filtering; library integration | `class-16/class-16-bayesian-capstone.pdf` | `rules/16_bayesian-capstone.md` | `Labs/lab-16-bayesian-capstone/` | E4703 (7)–(8) |

Decks live under `Aula/`; the other paths are relative to the project root.

## Self-study cadence

A suggested pace of **about two weeks per unit (32 weeks)**, adjusted by the model courses' time allocations:
units Haugh gives more time to (Itô calculus, Black–Scholes and Greeks, variance reduction, MCMC) get the upper
end, Unit 8 and Unit 11 the lower end. Each unit follows the same loop:

1. **Read** the T-track chapters in the rule file's header (Shreve first, then one complementary text).
2. **Deck + rule file**: work through the deck, then the rule file's key concepts and pitfalls.
3. **Exercises**: Shreve end-of-chapter exercises checked against the solution manuals; Hull problems against
   the SSM; `/exercise-plan` for a weighted list; `/exam-gen` for a mock in the style of `rules/00_estilo_avaliacao.md`.
4. **Lab**: build the C++ piece in `Labs/qlib/` (test first), then the Python notebook; a unit is done when every
   row of the lab's "Measurable target" table passes.
5. **Self-check questions** at the end of the rule file, without notes.

| Weeks | Units | Milestone |
|---|---|---|
| 1–6 | 01–03 | `qlib` builds with CTest; binomial engine; implied-rate notebook; path builders |
| 7–12 | 04–06 | RNG layer; SDE and PDE solvers; full BS Greeks with pybind11 bindings. **Mid-course mock exam** (Units 1–6) |
| 13–18 | 07–09 | templated MC engine with three Greek estimators; AAD tape; RQMC |
| 19–24 | 10–12 | FX and quanto pricers; FX smile; curve bootstrapper with key-rate risk |
| 25–30 | 13–15 | term-structure estimation; HW tree and LMM; Heston/Dupire |
| 31–32 | 16 | Bayesian capstone; `qlib` packaged as a pip-installable extension. **Final mock exam** (all units) |

Self-assessment mirrors Haugh's 20 / 35 / 45 split: labs play the role of assignments (20%), the mid-course
mock the midterm (35%), the final mock the final (45%).
