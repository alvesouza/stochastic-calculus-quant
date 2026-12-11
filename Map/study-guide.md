---
tags: [map, cross-reference]
date: 2026-12-11
---
# Study Guide

How to work through the 16 units with the project's commands. Order and cadence: [[Aula/COURSE]] (about two weeks
per unit). Per-unit readings: [[Map/class-plan]]; book → unit index: [[Map/books-index]]; style of lists and mock
exams: [[rules/00_estilo_avaliacao]].

## The loop for every unit

| Step | What | Command |
|---|---|---|
| 1. Before | Read the rule file's header chapters (Shreve first); skim the deck | `/summarize rules/NN_<slug>.md` for a one-page preview |
| 2. Deck | Work through `Aula/class-NN/class-NN-<slug>.pdf` with the rule file open | `/notes NN` for dense linked notes; `/explainer <topic>` for one hard idea (bridge, Girsanov, adjoint sweep) |
| 3. Exercises | Book exercises first: Shreve (check against the solution manuals), Hull (SSM) | `/exercise-plan <topics>` (real exercises, full statements); `/solution <file>` |
| 4. Self-test | Quiz, then an exam-style list | `/quiz-gen rules/NN_<slug>.md` → `quiz.html`; `/quiz-analyze`; `/exam-gen <topics>` + `/exam-grade` |
| 5. Lab, C++ | Write the test first in `Labs/qlib/tests/`, then the header; `ctest` must pass | CMake (see [[Labs/README]]) |
| 6. Lab, Python | Notebook in the lab dir; data cached with provenance | `/lab-init lab-NN-<slug>`, `/lab-data` (FRED, BCB SGS), `/lab lab-NN-<slug>` |
| 7. Close | Every row of the lab's target table passes; answer the rule file's self-check questions without notes | — |
| Audio / video | Revision away from the desk | `/speechify rules/NN_<slug>.md`; `/notebooklm Aula/` (Settings → Output language = English first) |
| New material | A paper for `Leituras/` (Smoking adjoints, Diebold–Li, Andersen QE) | `/intake <file>` |

Topics with no exercise in the books (AAD, QMC scrambling, particle filters, FX smile conventions are thin): the
commands ask before writing original exercises, and mark them as original.

## Unit by unit

### Units 01–02: discrete time and the risk-free rate
- **Focus:** replication → risk-neutral probabilities → backward induction → American early exercise; then
  conditional expectation, martingales, Radon–Nikodym, state prices; parity as a model-free way to read the
  market's discount factor.
- **Exercises:** S-I ch. 1–5 (S-I SM); HU ch. 11, 13 (SSM).
- **Labs:** [[Labs/lab-01-binomial-american/README|01]] (C++ tree, first `qlib` tests);
  [[Labs/lab-02-probability-martingales-implied-rate/README|02]] (implied rate from SPX; `/lab-data SOFR` and
  Treasury data).
- **Connections:** the tree's American put is the benchmark for Units 5 and 7; the implied rate is compared with
  the bootstrapped curve in Unit 12.

### Units 03–05: Brownian motion, Itô, SDEs and PDEs
- **Focus:** BM as a limit and as a Gaussian process; quadratic variation is why Itô has a second-order term;
  the Itô isometry; Feynman–Kac links expectations to PDEs; strong vs weak convergence.
- **Exercises:** S-II ch. 3, 4, 6, 8 (S-II SM); CMU 46-944 homework and past exams.
- **Labs:** [[Labs/lab-03-brownian-motion-paths/README|03]] (path builders reused in Unit 9),
  [[Labs/lab-04-ito-calculus/README|04]], [[Labs/lab-05-sdes-pdes-feynman-kac/README|05]].
- **Connections:** Brownian bridge and PCA → QMC (09); Euler/CIR → rates (13–14) and Heston (15).

### Unit 06: Girsanov, BSM and analytic Greeks
- **Focus:** the measure change that removes the drift; completeness; every Greek in closed form and what it
  hedges; hedging error under discrete rebalancing.
- **Exercises:** S-II ch. 5 (SM); HU ch. 15, 19 (SSM); Taleb ch. 7–11 for intuition (image-only).
- **Lab:** [[Labs/lab-06-girsanov-bsm-greeks/README|06]]: the pybind11 module starts here.
- **Connections:** Garman–Kohlhagen (10) is BS with $q=r_f$; analytic Greeks are the reference for 07–08.

### Units 07–09: simulation, Greeks by simulation, AAD, QMC
- **Focus:** error bars first; FD with common random numbers vs pathwise vs likelihood ratio, and when each fails;
  the adjoint computes all sensitivities at a cost independent of their number; QMC needs low effective dimension.
- **Exercises:** Haugh E4703 assignments (links in [[Aula/COURSE]]); GL ch. 4, 5, 7 examples.
- **Labs:** [[Labs/lab-07-monte-carlo-greeks/README|07]], [[Labs/lab-08-aad/README|08]],
  [[Labs/lab-09-quasi-monte-carlo/README|09]].
- **Connections:** AAD is reused for curve DV01s (12) and LMM vega buckets (14).

### Units 10–11: numeraires, FX and the FX smile
- **Focus:** pick the numeraire that makes the payoff simple; domestic vs foreign measures; CIP and its breakdown
  (basis, cupom cambial); FX quoting conventions in delta space.
- **Exercises:** S-II ch. 9 (SM); HU ch. 28, 30 (SSM); WY ch. 1 worked examples.
- **Labs:** [[Labs/lab-10-numeraire-fx-quanto/README|10]] (`/lab-data` for PTAX and DEXUSEU),
  [[Labs/lab-11-fx-smile-greeks/README|11]].

### Units 12–14: rates
- **Focus:** a curve is a set of instruments repriced exactly; interpolation is a modelling choice; risk is
  reported against instruments (key rates) via the Jacobian; estimation under $\mathbb{P}$ vs calibration under
  $\mathbb{Q}$; short-rate vs forward-rate models and their calibration.
- **Exercises:** HU ch. 4, 7, 9, 29, 31, 32 (SSM); S-II ch. 10 (SM).
- **Labs:** [[Labs/lab-12-yield-curve-risk-free/README|12]], [[Labs/lab-13-term-structure-estimation/README|13]]
  (`/lab-data` for SOFR, DGS*, CDI, Selic), [[Labs/lab-14-short-rate-hjm-lmm/README|14]].

### Unit 15: volatility models
- **Focus:** local vol fits today's smile exactly; stochastic vol gets the dynamics; jumps fix the short end;
  the same vanillas can give very different exotic prices (model risk).
- **Exercises:** DE end-of-chapter problems (ch. 14–23); S-II ch. 11 (SM).
- **Lab:** [[Labs/lab-15-local-stoch-vol-jumps/README|15]].

### Unit 16: Bayesian capstone
- **Focus:** parameters as distributions; MH, Gibbs, diagnostics; particle filters for latent volatility; pushing
  posterior uncertainty through a price.
- **Exercises:** GR ch. 5–7; KPT ch. 11, 14 (solutions in the book).
- **Lab:** [[Labs/lab-16-bayesian-capstone/README|16]]; then the final mock exam with `/exam-gen` (all units,
  graduate level optional).
