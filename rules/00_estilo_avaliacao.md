# Assessment style: exercise lists, mock exams and grading

Single source of truth for `/exam-gen` (list + answer key) and `/exam-grade` (grading a solution) in this
course: stochastic calculus for quantitative finance and derivatives, with a quant-dev track. Paired with the
template `Listas/lista-exam.tex`. (Adapted 2026-12-11 from the MPE micro/macro guide; the file name is kept
because the commands look for it.)

## 1. Document structure

- **Thematic blocks** (1 to 4). Each block maps to a set of units (`rules/01`–`16`) and carries a point total
  (full mock exam: 4 blocks × 25 = 100 pts; a thematic list uses 1–2 blocks).
- Each block has, typically, **two questions**:
  - **Objective question** (10 pts): items **a) and b)** multiple choice (3 pts each, 4–5 options, no
    penalty) + items **c) and d)** True/False (2 pts each).
  - **Discursive question** (15 pts): one contextualised statement + sub-items **a), b), c)** (5 pts each),
    with a "Solution:" space.
- A **list** is flexible in size (the learner picks the scope); keep the same question anatomy.

### True/False rule (always on the cover)
T/F score $=\max\{0,\ \text{correct}-\text{wrong}/2\}\times$ item value. Blank items are not errors.

## 2. Question taxonomy

- **Multiple choice (a, b):** a direct application of a formula or identification of a concept (an Itô
  differential, a Greek's sign, a measure change, a convergence order). Distractors are plausible, of the
  **same length** as the key, and come from real mistakes: the Itô correction dropped, the wrong numeraire,
  $\sigma$ vs $\sigma^2$, spot delta vs forward delta, $T/2$ vs $T$ in a quadratic variation.
- **True/False (c, d):** false converses and conceptual traps, one claim per item. Examples: "a local
  martingale bounded below is a supermartingale" (T); "every local martingale is a martingale" (F);
  "the pathwise estimator is unbiased for a digital" (F); "QMC with Brownian bridge lowers the
  Koksma–Hlawka bound" (F: it lowers effective dimension, not the bound).
- **Discursive (a, b, c):** set up → derive → interpret/compute. Each sub-item tests one aspect of the same
  scenario (e.g. derive the PDE by Feynman–Kac → solve it in closed form → sign and size of a Greek).

## 3. Context (house style)

- Every question is anchored in a **plausible, current market setting**: SPX or PETR4 options, B3 DI1 and DOL
  futures, SOFR/€STR/CDI fixings, EUR/USD or USD/BRL options, a Treasury curve, a desk's hedging problem. The
  context is the shell; the core is a course model.
- Parameters are **chosen to give clean closed-form answers**; mark them "illustrative values". Market data
  quoted in a question carry date and source.
- Realism of the setting must not import models outside the course (`rules/99_course_program.md`).

## 4. Solution format (answer key)

- **Objective:** `Key: X` + 1–3 lines of justification (computation or concept).
- **Discursive:** numbered **"Step — title. text."** (set-up → derivation → result → check). Include:
  - **Intuition.** A short paragraph on the financial "why" (what is hedged, what the measure does).
  - **Ref:** book anchor (chapter + section, and page when `Map/books-index.md` has it).
  - **Grading rubric.** Points per step, with:
    - **Caps for conceptual errors** (e.g. "prices under $\mathbb{P}$ instead of $\mathbb{Q}$ → max. 1 pt";
      "ordinary chain rule instead of Itô → max. 1 pt").
    - **Light penalties** for arithmetic slips with the right method (e.g. $-1$ pt).
    - **Non-cumulative:** conceptual caps override light penalties (they do not add up).
  - **Residual risk** (optional): a common trap or ambiguity to avoid.
- **Numbers and code.** Every computed number in a key is reproduced by a check script
  (`Listas/<list>-check.py`, NumPy/SciPy) that aborts on mismatch. Monte Carlo answers state the seed, the
  number of paths and a standard error; a key never prints a simulated number without its error bar.
- **Graphs** (payoff diagrams, Greeks against spot, convergence plots): the rubric scores labelled axes, named
  curves and the direction of change separately from the verbal conclusion.

- **Equations, notation and layout (every solution).**
  1. Number every equation a later step uses (`\label`/`\eqref`, or `(1)`, `(2)`... in Markdown) and name the
     source at each step: "Applying Itô to (2)...", "Taking $\mathbb{E}^{\mathbb{Q}}$ of (4)...". Equations of
     the statement keep the statement's numbers. *Why:* a step that does not say where its terms come from
     cannot be checked line by line.
  2. Open each solution with a **Notation** list: every variable and parameter, its meaning, its admissible
     range, **and the measure and filtration in force**. Define any new symbol where it first appears. *Why:*
     the same letter changes meaning across units ($r$ is a constant rate in Unit 6 and a short-rate process in
     Unit 14; $W$ vs $\widetilde W$ after Girsanov).
  3. One operation per displayed line, with a short sentence between displays saying what was done. *Why:*
     inline chains hide the step where the $\tfrac12\sigma^2$ goes missing.
  4. Show every substitution as its own line: write the receiving equation with the substituted expression in
     place, in parentheses, before simplifying. Plugging in numbers is a substitution too: show the numbers in
     place, then the result, e.g. $C=(100)(0.6368)-(95.12)(0.5596)$, then $=10.45$. The displayed arithmetic
     must reproduce the printed result, and the check script asserts it.

## 5. Use of the bibliography (mandatory)

Anchor content and references in the course books, through `Map/` and `rules/`:
- **Shreve II** (with Shreve I for discrete time): floor, chapter/section in every theory question.
- **Karatzas–Shreve, Øksendal, Steele**: extra rigour and proofs.
- **Hull 9th Global ed.**: market conventions and practice questions (cite 9th-ed. chapter numbers).
- **Glasserman, Jäckel**: Monte Carlo, Greeks estimators, QMC.
- Unit-specific: Wystup/Castagna (FX smile), Henrard/Pelsser/Nawalkha (rates), Gatheral/Bergomi (vol),
  Greenberg/KPT (Bayesian).

**Book questions used in a list or mock exam.** Reproduce the question's text verbatim, every sub-item, table
and number, never only its number and page. Open it with an explicit source line: author (year), title,
exercise number, printed page (PDF page in brackets), whether the source gives the answer, and "reproduced
verbatim". Mark anything added or changed. Take the text from the PDF, not from a `.md` conversion. Taleb,
Lipton and Joshi are image-only scans: transcribe from the page image and say so. Questions you create stay
original and are marked `Origin: original exercise on <topic>, built on <book section / slides>`.
Use `Map/` for topic weights and for the pages in `Ref:` lines.

## 6. LaTeX conventions

- Template: `Listas/lista-exam.tex`. One `.tex` with `\ifsolucoes`: `\solucoesfalse` → blank list;
  `\solucoestrue` → answer key + rubric.
- Macros: `\bloco`, `\questao`, `alternativas`, `\gabarito`, `\resolespaco`, `\passo`, `\intuicao`,
  `\refbib`, `\rubrica`, `notacao`; solution blocks excluded from the blank list via `comment`.
- **Copyable PDF:** the preamble loads `lmodern` and `cmap` after `fontenc`. Compile with `pdflatex` (twice)
  and check `pdffonts` (all **Type 1**, never Type 3).
- Math in `$...$`/`\[...\]`. Never a bare `$` for currency (write "120 USD", "5.40 BRL").
- Notation: $\mathbb{P}$ physical, $\mathbb{Q}$ risk-neutral, $\mathbb{Q}^T$ $T$-forward, $\mathcal{F}_t$
  filtration, $\langle X\rangle_t$ quadratic variation, $N(\cdot)$ standard normal cdf.
- Graphs in **TikZ/pgfplots**, never a raster image.

## 7. Anti-patterns

- Going beyond the course units (`rules/99_course_program.md`).
- **Format guessing:** the key must not be systematically the longest, nor the only one with a formula or a
  parenthesis. Write distractors at the same level of detail; vary the key's position (not always A).
- **Majority-vote guessing.** If every distractor changes exactly one feature of the key, the key is the
  feature-wise majority: at least one distractor per item combines two named mistakes. Check the key letters
  across the whole list (every letter used, no pattern).
- T/F without a trap = weak question; prefer converses and hypotheses that break (integrability,
  Novikov, Lipschitz, smoothness of the payoff).
- A solution without rubric and intuition is incomplete. A simulated number without a standard error is wrong.

## 8. Graduate level (opt-in for lists and mock exams)

Chosen in `/exam-gen` (graduate depth / graduate math). The anatomy of §1–§4 stays; the bar moves.

**Scope.** The units do not grow; the mathematics applied to them does. The graduate references are
Karatzas–Shreve, Øksendal and Steele for theory, Glasserman for numerics, Henrard/Pelsser for rates.

**Symbolic by default.** Posed and solved in parameters with admissible ranges; answers are closed forms,
conditions, signs, orderings, limits and convergence rates. A result with no closed form is characterised
(existence, uniqueness, monotonicity, bounds) and proved. Numbers only on an explicit yes.

**Questions.**
- Every discursive question starts from **primitives**: probability space and filtration, the SDE of the
  state, the payoff, the numeraire, the trading strategy. The learner derives what an intermediate list would
  hand over (the pricing PDE, the measure change, the Greek, the estimator) and then uses it.
- General forms before special cases: a general Itô process before GBM, a general numeraire before the money
  market, a $d$-factor model before one factor, a general payoff before the call. Traps come from using the
  special case where it fails (pathwise derivative of a discontinuous payoff; Novikov failing; Feller
  condition violated).
- Each block contains a **proof** (martingale property, uniqueness, unbiasedness of an estimator), a
  **characterisation** (completeness, absence of arbitrage, convergence order), a **limit or knife-edge case**
  ($\sigma\to0$, $T\to0$, $h\to0$ in a finite difference, $N\to\infty$ in a tree), and a **quantification** in
  closed form.
- **Cross-unit questions.** Every discursive question chains at least two units inside one model (e.g.
  Girsanov × numeraire × quanto; Itô × Feynman–Kac × Greeks; Monte Carlo × Greeks × AAD; curve
  bootstrapping × key-rate risk × short-rate calibration). Name the units in the heading. Each graduate list
  has an **integrative** block crossing three or more units.
- **No answer in the statement**, except named results the learner should recognise.
- **Parameter analysis in every discursive question:** sign of each comparative static (proved), a sign table
  (results × parameters), limits, and the financial reading.
- Discursive questions have four or five sub-items **a)–e)**: set up → derive → characterise → quantify →
  parameter analysis.

**Solutions.** Rebuild each result from the primitives (state the measure, apply Itô or Girsanov explicitly,
state the integrability condition used). An independent script (`Listas/<list>-check.py`) verifies every
closed form with sympy, every sign and limit at random admissible parameters, and every simulation claim with
a seeded run and its standard error. **Length:** 10 to 15 pages of answer key per graduate list.

**Rubric.** Score set-up and each derivation step separately. Caps: special-case result used in the general
case (max. half); a result the item asks to derive that is quoted instead (max. a third); a martingale,
uniqueness or convergence claim without proof or without its integrability condition (0 for that line);
signs listed without proof or without financial reading (max. half); a cross-unit question answered inside
one unit (max. half).

## 9. Study-roadmap PDF and practice-plan solutions (every exercise list)

- After building any exercise list, ask once, at the end, whether to split its study roadmap into a PDF
  (`/study-pack <roadmap file>`); for an `/exam-gen` list, first write the reading and roadmap tables to
  `Listas/roteiro-<topic>.md`.
- After an `/exercise-plan` practice plan, ask in the same question whether to write the solutions as a PDF;
  on "yes", solve every exercise with `/solution` in plan order and compile
  `Listas/pratica-<topic>-solutions.tex` with pdflatex (lmodern + cmap) and a check script for every number.
