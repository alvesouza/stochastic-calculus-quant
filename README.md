# Stochastic Calculus for Quantitative Finance and Derivatives (quant-dev track)

Self-study course in 16 units, modelled on Martin Haugh's Columbia IEOR E4706, E4707 and E4703, with NYU FRE-GY 6233
for Shreve II pacing and Luca Capriotti's FRE 6931 for AAD. Topics: binomial and continuous-time no-arbitrage
pricing, Brownian motion, Itô calculus, SDEs and PDEs, Girsanov and numeraires, Greeks of every type (analytic,
higher-order, finite-difference, pathwise, likelihood ratio, AAD, DV01/key-rate, vega buckets), Monte Carlo and
quasi-Monte Carlo, FX and the FX smile, yield curves and the risk-free rate, short-rate/HJM/LMM, local and
stochastic volatility with jumps, and Bayesian calibration and filtering. Code: **Python** for research labs and
**C++20** (CMake, CTest, pybind11) for a pricing library, `Labs/qlib/`, that grows unit by unit.

Course page and model courses: [Aula/COURSE.md](Aula/COURSE.md). Unit × book map, bibliography and missing books:
[rules/99_course_program.md](rules/99_course_program.md). Books found: [Livros/BOOKS.md](Livros/BOOKS.md).

## Structure

| Dir | Purpose |
|---|---|
| `Aula/` | `COURSE.md`; one Beamer deck per unit in `class-NN/` (built on `_preamble.tex`) |
| `Labs/` | lab statements `lab-NN-<slug>/`, the C++ library `qlib/`, `requirements.txt` |
| `Listas/` | exercise lists; `lista-exam.tex` (LaTeX template, `\ifsolucoes` toggles blank list vs. key + rubric) |
| `Livros/` | textbooks (gitignored) + `BOOKS.md` |
| `Monitoria/` | tutorial material |
| `Simulados/` | quiz MD files for `quiz.html` |
| `Resolucao/` | generated solutions |
| `Leituras/` | chapter extracts, free papers (AAD, Diebold–Li) and `/speechify` narrations |
| `Map/` | Obsidian maps: `class-plan.md`, `books-index.md`, `study-guide.md` |
| `NotebookLM/` | prompts in `slides/`, `audio/`, `video/`; upload-ready originals in `sources/` |
| `Videos/` | one subdir per `/explainer` video (created on first use) |
| `rules/` | `00`, `01`–`16`, `99`: course rules; files without an `NN_` prefix are governance packs |
| `.agent/` | `plans/` (write before non-trivial changes), `notes/` (persisted findings, incl. `syllabus-research.md`) |
| `tools/` | Efficient Token tooling: `sync_rules.py`, `token_report.py` |

## Commands

| Command | Example |
|---|---|
| `/convert` | `/convert Aula/` — decks and papers to Markdown |
| `/summarize` | `/summarize rules/04_ito-calculus.md` |
| `/list-exercises` | `/list-exercises Listas/` |
| `/solution` | `/solution Listas/lista-ito.md` |
| `/exam-gen` | `/exam-gen Itô formula, Girsanov` — exam-style list + key & rubric (LaTeX); asks depth, tangential topics and math level first |
| `/exam-grade` | `/exam-grade Listas/lista-ito.tex Resolucao/my-answers.pdf` |
| `/exercise-plan` | `/exercise-plan Brownian motion, reflection principle` — real book exercises, weighted by subtopic (lists with real exercises reproduce the full statement) |
| `/quiz-gen` | `/quiz-gen rules/09_quasi-monte-carlo.md` |
| `/quiz-analyze` | `/quiz-analyze <paste results>` |
| `/study-map` | `/study-map .` |
| `/notebooklm` | `/notebooklm Aula/` — slide, audio and video prompts |
| `/speechify` | `/speechify rules/06_girsanov-bsm-greeks.md` (`--split`, `--short`) |
| `/intake` | `/intake Leituras/smoking-adjoints.pdf` — front door for new material; asks once what to derive |
| `/notes` | `/notes 07` — dense interlinked notes for one unit |
| `/explainer` | `/explainer Brownian bridge construction` — narrated Manim video; needs `SPEECHIFY_API_KEY` in `.env` |
| `/manim-kit` | `/manim-kit .` — shared drawing layer from `../Video explainer` |
| `/companion` | `/companion Heston smile` — interactive page for one model, only on request |
| `/lab-init` | `/lab-init lab-13-term-structure-estimation` — scaffold a Python notebook |
| `/lab-data` | `/lab-data SOFR DGS10` — fetch and cache FRED and BCB SGS series (CDI, Selic, PTAX) with provenance |
| `/lab` | `/lab lab-02-probability-martingales-implied-rate` — build, run and verify a full notebook |

`/lab`, `/lab-init` and `/lab-data` apply to the **Python** labs. The C++ library has no slash command: build and
test it with CMake as in [Labs/README.md](Labs/README.md).

## Labs

```bash
python -m pip install -r Labs/requirements.txt          # Python layer
cmake -S Labs/qlib -B Labs/qlib/build -G "MinGW Makefiles"
cmake --build Labs/qlib/build
ctest --test-dir Labs/qlib/build --output-on-failure    # C++ layer
```

Use MSYS2's `mingw64\bin` first on `PATH`. A unit is done when every row of its lab's "Measurable target" table
passes.

## Quizzes

1. `cd` into this directory
2. `python -m http.server`
3. Open `http://localhost:8000/quiz.html`
4. Pick a quiz MD file from `Simulados/`

## Obsidian

Open the project root as a vault; `Map/` holds the wiki-linked cross references.

## NotebookLM

1. In NotebookLM, confirm **Settings → Output language = English** (it is an app setting, not a prompt line).
2. Upload everything in `NotebookLM/sources/`.
3. Run `/notebooklm Aula/` to generate prompts.
4. Open each prompt file → Ctrl+A → Ctrl+C → paste into NotebookLM.

## Missing books

Eight books would improve the course (Andersen–Piterbarg, Brigo–Mercurio, Savine, Joshi's C++ design patterns,
Lemieux, Ballabio, Tuckman–Serrat, Särkkä); two have free material (Ballabio on Leanpub, Savine's companion code).
Table with URLs: [rules/99_course_program.md](rules/99_course_program.md#missing-books-that-would-improve-the-course).
