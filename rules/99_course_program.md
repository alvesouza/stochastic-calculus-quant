# Course programme: Stochastic Calculus for Quantitative Finance and Derivatives (quant-dev track)

> Tier-2 file, loaded on demand. Source of truth: `.agent/notes/syllabus-research.md` (syllabus research,
> 2026-12-11). Course page with model courses and cadence: `Aula/COURSE.md`; per-unit plan: `Map/class-plan.md`;
> books on disk: `Livros/BOOKS.md`.

## Identity

- **Self-study course**, 16 units, two tracks woven together: **T** (theory: proofs, exercises, solution
  manuals) and **Q** (quant dev: Python research labs in `Labs/`, and a C++20 pricing library `Labs/qlib/`
  that grows unit by unit, with pybind11 bindings from Unit 6).
- Every lab has a **pass/fail numeric target** (`Labs/lab-NN-<slug>/README.md`).
- Learner's special requirements: Bayesian labs; risk-free-rate estimation (implied, bootstrapped, fitted,
  filtered); rates and FX; Greeks of every type (analytic, FD bump, pathwise, likelihood ratio, AAD,
  higher-order, DV01/key-rate, vega buckets); quasi-Monte Carlo.

## Model courses

| Role | Course | Term, instructor | Public material |
|---|---|---|---|
| Primary | Columbia IEOR E4706 Foundations of Financial Engineering | Fall 2016, Martin Haugh | <https://martin-haugh.github.io/teaching/foundations-fe> |
| Primary | Columbia IEOR E4707 Financial Engineering: Continuous-Time Models | Fall 2013, Martin Haugh | <https://martin-haugh.github.io/teaching/cts-time-models> |
| Primary | Columbia IEOR E4703 Monte-Carlo Simulation | Spring 2017, Martin Haugh | <https://martin-haugh.github.io/teaching/monte-carlo> |
| Pacing (Shreve II) | NYU Tandon FRE-GY 6233 Stochastic Calculus and Option Pricing | Spring 2026, Agnes Tourin | [syllabus PDF](https://engineering.nyu.edu/sites/default/files/2025-11/Syllabus6233Spring26.docx%20%283%29.pdf) |
| AAD | NYU Tandon FRE 6931 Algorithmic Differentiation and Adjoint Methods in Finance | Spring 2022, Luca Capriotti | [syllabus PDF](https://engineering.nyu.edu/sites/default/files/2022-01/syllabus%20%284%29.pdf) |
| Rates anchor | Columbia IEOR E4724 Term Structures & Credit Models | Fall 2025, Luca Capriotti | <http://doc.sis.columbia.edu/subj/IEOR/E4724-20253-001/> (description only) |
| Lab format | Columbia MATH GR5260 Programming for Quantitative & Computational Finance | Spring 2023, Ka Yi Ng | [syllabus PDF](https://www.math.columbia.edu/~kyn/GR5260%20syllabus%20spring%202023.pdf) |
| Exam problems | CMU MSCF 46-944 Stochastic Calculus for Finance I | Fall 2022, Gautam Iyer | <https://www.math.cmu.edu/~gautam/sj/teaching/2022-23/944-scalc-finance1> |
| QMC | Oxford QMC lectures (M. Giles / C. Reisinger) | — | <https://people.maths.ox.ac.uk/gilesm/mc/mc/lec13.pdf> |

The Haugh courses are the instructor's last-taught versions (2016, 2013, 2017); Columbia still runs them under
other instructors with no current public syllabus.

## Unit × bibliography

Abbreviations as in `Livros/BOOKS.md`. HU = Hull **9th Global ed.** (on disk); JÄ and HI are cited by section
or chapter title.

| Unit | Title | Primary | Supporting | Model-course lecture |
|---|---|---|---|---|
| 01 | Binomial model and American exercise | S-I Ch. 1, 4 (+ SM) | BR Ch. 2; HU Ch. 13, 21.1–21.4; SC Ch. 3; DU Ch. 11–12; AM Ch. 1–6; JO Ch. 2 | E4706 (1)–(2); E4707 T1 |
| 02 | Probability, martingales, state prices; implied risk-free rate | S-I Ch. 2, 3, 5; S-II Ch. 1–2 | AR Ch. 1, 4; KL Ch. 2; ST Ch. 2; KS Ch. 1; HU Ch. 11; NA Ch. 14–15; PA Ch. 6, 9 | E4706 (2); E4707 T1; FRE-GY 6233 wk 1–2 |
| 03 | Brownian motion and path construction | S-II Ch. 3, 4.7 | AR Ch. 2–3; KL Ch. 3; ST Ch. 3, 5; KS Ch. 2; BR Ch. 3; GL 3.1, 6.4 | E4707 T2; FRE-GY 6233 wk 1–2; Goodman (BM module) |
| 04 | Itô integral and Itô–Doeblin formula | S-II Ch. 4 (4.1–4.4, 4.6) (+ SM) | AR Ch. 5–6; ØK Ch. 3–4; ST Ch. 6–8; KL Ch. 4; KS Ch. 3; HU Ch. 14; JÄ "Pseudo-random numbers", "Non-uniform variates"; DU Ch. 26 | E4707 T2; FRE-GY 6233 wk 3 |
| 05 | SDEs, discretisation, Feynman–Kac, PDEs, American free boundary | S-II Ch. 6, 8 | AR Ch. 7–8; ØK Ch. 5, 7, 8, 10; ST Ch. 9, 11, 15; KS Ch. 4–5; GL Ch. 6; JÄ "Process driven sampling"; HU 21.8; DU Ch. 20–21; SC Ch. 5 | E4703 (5); FRE-GY 6233 wk 6, 9 |
| 06 | Girsanov, BSM, analytic and higher-order Greeks | S-II Ch. 5, 7; HU Ch. 15, 19 (+ SSM) | AR Ch. 9, 10.4–10.6; BR Ch. 3–4; ST Ch. 10, 12–14; KL Ch. 10–11; TA Ch. 7–11; NA Ch. 7–9; PA Ch. 2, 7, 13; DE Ch. 5–7 | E4707 T3; E4706 (6); FRE-GY 6233 wk 4–5 |
| 07 | Monte Carlo, variance reduction, simulation Greeks, LSM | GL Ch. 1, 2, 4, 7, 8 | JÄ "Variance reduction techniques", "Greeks"; HI "Monte Carlo Simulation", "Valuation of American Options by Simulation"; AM Ch. 9, 20; DU Ch. 28–29, 31–32; HU 21.6–21.7, 27.8 | E4703 (1)–(4), (6) |
| 08 | Algorithmic and adjoint differentiation (AAD) | HE App. C.3; GL 7.2 | Capriotti & Giles survey; Giles AAD review; Savine (missing) | FRE 6931 (Capriotti) |
| 09 | Quasi-Monte Carlo | GL Ch. 5 (5.1–5.5) | JÄ "Low-discrepancy numbers", "Path construction"; Oxford QMC slides; Owen draft chapters (missing) | E4703 (8) |
| 10 | Change of numeraire, FX, quantos; CIP and cupom cambial | S-II Ch. 9 (9.2–9.4) | BR Ch. 4, 6; KL Ch. 11; HU 5.10, 17.2, 17.5, Ch. 28, 30; WY 1.3–1.4, 1.7.10; CA Ch. 1–2; LI Part I, IV; PE 2.1.3, 2.1.6; CB Ch. 5–6 | E4707 T4 |
| 11 | FX volatility smile and FX Greeks | WY 1.4.3, 1.4.6–1.4.10, 1.5.3–1.5.8, 1.6.2, 1.6.5; CA Ch. 3, 4, 8 | HU 20.2; DE Ch. 8–9; CB 2.5 | E4707 T4–T5; NYU FRE-GY 7301 wk 6 |
| 12 | Yield-curve construction, risk-free rate, DV01 and key-rate deltas | HU Ch. 4, 6, 7, 9, 33; HE Ch. 2, 4, 5, 6, App. B | NW Ch. 2, 9; JA Ch. 4; CB Ch. 3–4; B3 Curves Manual | E4706 (3); E4724; GR5260 (yield curves) |
| 13 | Term-structure estimation: NS/Svensson, Diebold–Li, Vasicek/CIR/HW by MLE and Kalman | NW Ch. 3, 10; JA Ch. 5, 17 | S-II 6.5, 10.2; KL Ch. 12; PE Ch. 3; ØK Ch. 6; GR Ch. 10; KPT Ch. 17–18 | E4724; E4703 (8) particle filtering |
| 14 | Short-rate, HJM and LMM; caps, floors, swaptions; vega buckets | S-II Ch. 10 (10.3–10.4); HU Ch. 29, 31, 32; PE Ch. 4, 5, 8, 9, 11 | BR Ch. 5; JA Ch. 14–15; GL 3.3, 3.4, 3.6–3.7; JÄ "Monte Carlo in the BGM/J framework"; SC Ch. 8; HE Ch. 7, App. A; NW Ch. 8; CB Ch. 7 | E4706 (3); E4724; FRE-GY 7851 |
| 15 | Local volatility, stochastic volatility and jumps | GA Ch. 1–3, 5, 11; BE Ch. 2, 4–8, 12 | DE Ch. 14–17, 19–23; S-II Ch. 11; KL Ch. 9; AR 10.9; HU Ch. 20, 27.1–27.3; HI "Fourier-Based Option Pricing", "Model Calibration", "General Model Framework" | E4707 T5–T6; FRE-GY 6233 wk 12–13 |
| 16 | Capstone: Bayesian calibration and filtering; library integration | GR Ch. 5–7, 10; KPT Ch. 11, 14, 17 | ØK Ch. 6; Haugh "MCMC and Bayesian Modeling" + SSRN 3759243; JO Ch. 3, 5 | E4703 (7)–(8) |

## Bibliography

**Primary.** Shreve I and II with their solution manuals (the `Livros/` file named "Shreve I" is in fact Shreve's 1997 CMU lecture notes *Stochastic Calculus and Finance* (Chalasani & Jha, 349 pp.), which have no numbered exercises; Shreve I exercises are quoted from Zeng's solution manual, which restates them — see Missing books) (the theory spine, as in E4707 and FRE-GY 6233);
Arguin (2021); Glasserman (2003) for Monte Carlo, Greeks and QMC; Jäckel (2002); Hull, **9th Global ed.**
(Pearson 2018) with the Student Solutions Manual (Pearson 2014, which matches the 9th ed.). The Hull 10th ed.
(Pearson catalog) renumbers chapters (its Ch. 9 is XVAs, Ch. 33 is HJM/LMM); do not mix the two.

**Complementary.** Stochastic calculus: Baxter–Rennie, Klebaner 3rd ed., Øksendal 6th ed. (2013 printing),
Steele. Greeks and volatility: Taleb (image-only scan), Natenberg 2nd ed., Passarelli 2nd ed., Derman–Miller,
Gatheral, Bergomi, Rebonato, *Volatility and Correlation: The Perfect Hedger and the Fox*, 2nd ed. (Wiley 2004) (smiles, local/stochastic vol, jumps, LMM volatility and correlation; added 2026-12-11 at the learner's request). FX: Wystup 2nd ed., Castagna, Lipton (image-only scan; chapter numbers after 7 unverified).
Rates: Henrard (epub), Nawalkha–Soto–Beliaeva, Pelsser, Jarrow 3rd ed., Carreira–Brostowicz (Brazil).
Bayesian: Greenberg 1st ed., Koop–Poirier–Tobias. Code: Duffy 2nd ed., Armstrong, Schlögl, Hilpisch.

**Reference.** Karatzas–Shreve 2nd ed. (advanced proofs); Joshi–Denson–Downes (interview review, image-only
scan). Halls-Moore is on disk but not used.

## Missing books that would improve the course

| Book | What it fills | Free? | URL |
|---|---|---|---|
| S. Shreve, *Stochastic Calculus for Finance I: The Binomial Asset Pricing Model* (Springer, 2004) | The actual Shreve I book (the on-disk file is the 1997 lecture notes): binomial pricing, American options, its numbered exercises for Units 1–2 | No | — |
| L. Andersen & V. Piterbarg, *Interest Rate Modeling*, Vols I–III (Atlantic Financial Press, 2010) | Production rates modelling: multi-curve, HW/quasi-Gaussian, LMM/SV-LMM, calibration, vega and key-rate risk, MC/PDE/AAD-style numerics (Units 12, 14) | No | — |
| D. Brigo & F. Mercurio, *Interest Rate Models: Theory and Practice*, 2nd ed. (Springer, 2006) | Short-rate (HW, CIR++) and LMM calibration to caps and swaptions; complements Pelsser | No | — |
| A. Savine, *Modern Computational Finance: AAD and Parallel Simulations* (Wiley, 2018) | Main AAD text for Unit 8 (disk has only HE App. C.3) and parallel MC in C++17 | Book no; **companion C++17 code free** | <https://github.com/asavine/CompFinance> |
| M. Joshi, *C++ Design Patterns and Derivatives Pricing*, 2nd ed. (CUP, 2008) | OO pricing-library design (payoff/option/RNG/path/statistics gatherers): the architecture for `qlib` | No | — |
| C. Lemieux, *Monte Carlo and Quasi-Monte Carlo Sampling* (Springer, 2009) | Full QMC theory (digital nets, scrambling, RQMC variance, effective dimension) | No. Free alternative: Art Owen's draft QMC chapters (author-hosted copy **unverified**) | <https://artowen.su.domains> |
| L. Ballabio, *Implementing QuantLib* (Leanpub) | Production C++ design: term structures, instruments/engines, observer pattern | **Yes** (minimum price 0 on Leanpub) | <https://leanpub.com/implementingquantlib>; source <https://github.com/lballabio/QuantLib> |
| B. Tuckman & A. Serrat, *Fixed Income Securities*, 4th ed. (Wiley, 2022) | Practitioner fixed income after LIBOR: SOFR/OIS, DV01, key-rate and PCA hedging, futures, swaps | No | — |
| S. Särkkä, *Bayesian Filtering and Smoothing* (CUP, 2013; 2nd ed. 2023) | Kalman, EKF/UKF and particle filters, for Units 13 and 16 | Author-hosted PDF commonly reported; **unverified** | — |

Honourable mentions (not checked further): Diebold & Rudebusch, *Yield Curve Modeling and Forecasting*
(Princeton UP, 2013); Björk, *Arbitrage Theory in Continuous Time*; Back, *A Course in Derivative Securities*.

## Data sources

Verified pages, with gaps flagged; full table in `.agent/notes/syllabus-research.md`, Section 2. Free: US Treasury
par yields, Fed GSW curve, NY Fed SOFR (and API), ECB €STR, FRED, B3 Curves Manual + `rb3`, ANBIMA ETTJ methodology,
BCB SGS. **No free source found** for historical option chains (snapshots only), FX vol quotes (use WY Ch. 1 /
CA Ch. 4 examples) or cap/swaption vols (use PE / JÄ textbook grids). FRED and BCB series go through `/lab-data`.

## Directory structure

| Dir | Purpose |
|---|---|
| `Aula/` | `COURSE.md`, `_preamble.tex`, one Beamer deck per unit in `class-NN/` |
| `Labs/` | `README.md`, `requirements.txt`, `qlib/` (C++20 library, CMake + CTest), `lab-NN-<slug>/` statements |
| `Listas/` | exercise lists; `lista-exam.tex` template |
| `Livros/` | textbooks (gitignored) + `BOOKS.md` |
| `Map/` | Obsidian maps: `class-plan.md`, `books-index.md`, `study-guide.md` |
| `rules/` | `00`, `01`–`16`, `99`: course rules; files without an `NN_` prefix are governance packs |
| `.agent/` | `plans/`, `notes/` (incl. `syllabus-research.md`) |

## Rules index

| File | Content |
|---|---|
| `rules/00_estilo_avaliacao.md` | list / mock-exam style and grading rubric |
| `rules/01_binomial-american.md` | Unit 01 |
| `rules/02_probability-martingales-implied-rate.md` | Unit 02 |
| `rules/03_brownian-motion-paths.md` | Unit 03 |
| `rules/04_ito-calculus.md` | Unit 04 |
| `rules/05_sdes-pdes-feynman-kac.md` | Unit 05 |
| `rules/06_girsanov-bsm-greeks.md` | Unit 06 |
| `rules/07_monte-carlo-greeks.md` | Unit 07 |
| `rules/08_aad.md` | Unit 08 |
| `rules/09_quasi-monte-carlo.md` | Unit 09 |
| `rules/10_numeraire-fx-quanto.md` | Unit 10 |
| `rules/11_fx-smile-greeks.md` | Unit 11 |
| `rules/12_yield-curve-risk-free.md` | Unit 12 |
| `rules/13_term-structure-estimation.md` | Unit 13 |
| `rules/14_short-rate-hjm-lmm.md` | Unit 14 |
| `rules/15_local-stoch-vol-jumps.md` | Unit 15 |
| `rules/16_bayesian-capstone.md` | Unit 16 |
| `rules/99_course_program.md` | this file |
