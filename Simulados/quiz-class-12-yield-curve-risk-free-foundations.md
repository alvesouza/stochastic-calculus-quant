---
quiz: "Class 12 — Yield-curve construction and the risk-free rate: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: curve objects, instruments, model"
  conditions: "Solution conditions: repricing, no-arbitrage, discounting"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: A curve is built from $n$ market quotes $q\in\mathbb R^n$ with unknowns $z\in\mathbb R^n$ at the pillars, residuals $R_i(z)=\text{model}_i(z)-q_i$ and Jacobian $J_{ik}=\partial R_i/\partial z_k$. Which formulation of the calibration problem and its solution condition is correct?
- Find $z$ with $R(z)=0$, one pillar per instrument so $J$ is square; iterate $z\leftarrow z-J^{-1}R(z)$ until every input reprices exactly
- Minimise $\sum_iR_i(z)^2$ over more pillars than instruments, so $J$ is wide; accept any $z$ whose residuals are small as the curve
- Find $z$ with $R(z)=0$, one pillar per instrument; iterate $z\leftarrow z-J^\top R(z)$ until the forward curve is smooth everywhere
- Fit a spline through the quotes $q_i$ directly, so no Jacobian is needed, and accept that the inputs then reprice only approximately
<!-- YW5zOjA= -->
> Bootstrapping is root-finding: the curve must reprice every input exactly, $R(z)=0$, with one unknown per instrument so that the system is square and Newton's step $J^{-1}R$ is defined. With local interpolation and sorted maturities $J$ is near lower-triangular, which is why a sequential bootstrap works. Least squares over extra pillars is smoothing (the estimation problem of the next class), not exact calibration; $J^\top$ is not the inverse; quotes are prices of instruments, not points of the curve.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Bootstrapping (Henrard Ch. 5)); deck class-12, "Bootstrapping, step by step"; Henrard ch. 5 (5.6 Root-finding and Jacobian)

Q: An OIS floating leg over $[T_s,T_e]$ pays $\prod_k(1+r_k\delta_k)-1$ at $T_e$, with overnight fixings $r_k$ and day fractions $\delta_k$, and $P(0,T)$ is the discount curve. Which statement of the leg's value, with the hypothesis it needs, is correct?
- Worth $P(0,T_s)-P(0,T_e)$ for any index, since rolling any term deposit from $T_s$ to $T_e$ is a self-financing strategy
- Worth $\sum_k\delta_kr_kP(0,T_e)$ with today's fixings, since each fixing is paid at $T_e$ and discounted on the OIS curve
- Worth $P(0,T_s)-P(0,T_e)$ when one curve discounts and projects, since 1 invested overnight at $T_s$ and rolled is self-financing
- Worth $P(0,T_s)-P(0,T_e)$ only with deterministic overnight rates, since otherwise the product of fixings has no price today
<!-- YW5zOjI= -->
> One unit invested at $T_s$ and rolled overnight grows to exactly $\prod_k(1+r_k\delta_k)$ at $T_e$ whatever the fixings, so that payment is worth $P(0,T_s)$ today; subtracting the unit paid at $T_e$ gives $P(0,T_s)-P(0,T_e)$. The hypothesis is single-curve: the overnight rate that accrues is the one that discounts. No assumption on deterministic rates is needed; for a term index whose projection curve differs from $P_D$, telescoping fails.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Compounded overnight rate); deck class-12, "OIS: compounded overnight leg and telescoping"; Hull 9th Global ch. 9 (9.2 the OIS rate, 9.3 OIS discounting)

## formal-setup

Q: Let $P(0,T)$ be the price of one unit paid at $T$. Which set of definitions is correct for the continuous zero rate $z(T)$, the simple forward $F$ over $[T_1,T_2]$ with accrual $\tau$, and the instantaneous forward $f(0,T)$?
- $P=e^{-z(T)T}$; $F=\frac1\tau\bigl(\frac{P(0,T_2)}{P(0,T_1)}-1\bigr)$; $f(0,T)=-\partial_T\ln P(0,T)$
- $P=e^{-z(T)T}$; $F=\frac1\tau\bigl(\frac{P(0,T_1)}{P(0,T_2)}-1\bigr)$; $f(0,T)=-\partial_T\ln P(0,T)$
- $P=e^{-z(T)T}$; $F=\frac1\tau\bigl(\frac{P(0,T_1)}{P(0,T_2)}-1\bigr)$; $f(0,T)=-\partial_TP(0,T)$
- $P=e^{-z(T)/T}$; $F=\frac1\tau\bigl(\frac{P(0,T_1)}{P(0,T_2)}-1\bigr)$; $f(0,T)=-\partial_T\ln P(0,T)$
<!-- YW5zOjE= -->
> One unit at $T_2$ is worth $P(0,T_2)/P(0,T_1)$ at $T_1$, so the simple forward that accrues over $\tau$ is $\frac1\tau(P_1/P_2-1)$, positive when the curve discounts. The instantaneous forward is minus the log-derivative, so $P(0,T)=e^{-\int_0^Tf}$ and $z(T)=\frac1T\int_0^Tf$. The inverted ratio gives a negative forward for positive rates; dropping the log gives a rate scaled by $P$; $z/T$ is dimensionally wrong.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Discount factors and rates); deck class-12, "Basic objects and day counts"; Hull 9th Global ch. 4 (4.5 zero rates, 4.6 forward rates)

Q: In the multi-curve framework $P_D$ is the OIS discount curve, $P_j$ the projection curve of a term index $j$ with forwards $F_j(0;t_{k-1},t_k)=\frac1{\tau_k}\bigl(\frac{P_j(0,t_{k-1})}{P_j(0,t_k)}-1\bigr)$, and $F_D$ the forward implied by $P_D$. Which is the PV of a swap receiving index $j$ (accruals $\tau_k$, dates $t_k$) and paying fixed $K$ (accruals $\tau_i$, dates $T_i$)?
- $\sum_k\tau_kP_j(0,t_k)F_j(0;t_{k-1},t_k)-K\sum_i\tau_iP_j(0,T_i)$
- $\sum_k\tau_kP_D(0,t_k)F_D(0;t_{k-1},t_k)-K\sum_i\tau_iP_D(0,T_i)$
- $\sum_k\tau_kP_D(0,t_k)F_j(0;t_{k-1},t_k)-K\sum_i\tau_iP_j(0,T_i)$
- $\sum_k\tau_kP_D(0,t_k)F_j(0;t_{k-1},t_k)-K\sum_i\tau_iP_D(0,T_i)$
<!-- YW5zOjM= -->
> Discounting and projection are separate primitives: every cashflow of a collateralised swap is discounted on $P_D$, while the floating amounts are the index forwards read from $P_j$. Discounting on the index curve is the single-curve habit the course warns against; projecting the index from $P_D$ ignores the credit and liquidity premium in the term rate; mixing curves between the legs prices the fixed leg on the wrong curve.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Multi-curve (Henrard Ch. 2–3)); deck class-12, "OIS discounting and the multi-curve framework"; Henrard ch. 2

## conditions

Q: An OIS starting at $T_0$ with fixed rate $S$, accruals $\tau_i$ and payment dates $T_1<\dots<T_n$ is quoted at par (zero value). With a single curve of discount factors $P(0,T)$, which par condition and rate are correct?
- $S\sum_i\tau_iP(0,T_i)=1-P(0,T_n)$ for any start date, so $S=\frac{1-P(0,T_n)}{\sum_i\tau_iP(0,T_i)}$ even when $T_0>0$
- $S\sum_iP(0,T_i)=P(0,T_0)-P(0,T_n)$, so $S=\frac{P(0,T_0)-P(0,T_n)}{\sum_iP(0,T_i)}$ with no accrual weights
- $S\sum_i\tau_iP(0,T_i)=P(0,T_0)-P(0,T_n)$, so $S=\frac{P(0,T_0)-P(0,T_n)}{\sum_i\tau_iP(0,T_i)}$ for any start $T_0$
- $S\sum_i\tau_iP(0,T_i)=P(0,T_0)-P(0,T_n)$, so $S=\frac{P(0,T_0)-P(0,T_n)}{\tau_nP(0,T_n)}$ from the last period
<!-- YW5zOjI= -->
> At par the fixed leg $S\sum_i\tau_iP(0,T_i)$ equals the telescoped floating leg $P(0,T_0)-P(0,T_n)$; solving gives the annuity-weighted par rate. The numerator is $1-P(0,T_n)$ only for a spot start; dropping $\tau_i$ ignores the day count of the fixed leg; dividing by the last period alone forgets that every fixed coupon is paid.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Compounded overnight rate; single-curve OIS par rate); deck class-12, "OIS: compounded overnight leg and telescoping"; Hull 9th Global ch. 9 (9.2 the OIS rate)

Q: A derivative is fully collateralised under a CSA whose cash collateral earns the overnight rate, and $P_D$ is the OIS curve. Which discounting condition follows, and what would break if a term-index curve were used instead?
- Funding the trade costs the overnight rate, so cashflows are discounted on $P_D$; a term-index curve embeds bank credit and liquidity premia
- Funding costs the term-index rate, so cashflows are discounted on the index curve $P_j$; OIS discounting would ignore counterparty credit
- Funding costs the Treasury rate, so cashflows are discounted on the Treasury zero curve; OIS and index curves both embed bank credit
- Funding costs the overnight rate, so every index forward is projected from $P_D$; a separate projection curve would double-count credit
<!-- YW5zOjA= -->
> Collateral earning the overnight rate means the trade is funded at that rate, so the no-arbitrage discount curve for its cashflows is the OIS curve. Term indices carry bank credit and liquidity, so discounting on them misvalues the trade; they still need their own projection curves for the forwards. Treasury yields sit below funding rates for tax, regulatory and liquidity reasons and are not the funding rate of a collateralised swap.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Risk-free rate (Hull 9.1–9.3); Multi-curve); deck class-12, "OIS discounting and the multi-curve framework"; Hull 9th Global ch. 9 (9.1 the risk-free rate, 9.3 OIS discounting)

## assumptions

Q: Curve pillars are calibrated and an interpolation is chosen between them. Compared with a natural cubic spline on zero rates, what does linear interpolation on $\ln P$ buy, and at what cost?
- Smooth, continuous instantaneous forwards (as from a spline); the cost is non-locality, since one quote moves distant forwards
- Positive, continuous and almost local forwards (as with monotone convex); the cost is that sequential bootstrapping fails
- Forwards that jump at every pillar and drift in between (as linear on zeros); the cost is that inputs no longer reprice exactly
- Piecewise-flat forwards and locality (each quote moves only its own segment); the cost is a saw-tooth forward curve
<!-- YW5zOjM= -->
> Linear in $\ln P$ means $-\partial_T\ln P$ is constant on each segment: piecewise-flat forwards. A bump to one quote changes only the segment it controls, so hedges stay local and the bootstrap stays sequential; the price is a saw-tooth forward curve. A spline buys smoothness at the cost of non-locality (a bump at 10y moves forwards at 2y) and can oscillate. Every interpolation reprices the inputs; that is enforced by the root-finder, not the interpolator.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Interpolation (Henrard Ch. 4)); deck class-12, "Interpolation: what it does to forwards"; Henrard ch. 4 (Interpolation)

Q: Let $P_D$ be the OIS discount curve and $P_j$ the projection curve of a term index $j$. What does the single-curve assumption $P_j=P_D$ buy, and what is required when it is dropped?
- The fixed leg telescopes to $P_D(t_0)-P_D(t_n)$, so the annuity is known; dropped, the fixed leg must be discounted on $P_j$
- The floating leg telescopes to $P_D(t_0)-P_D(t_n)$, so swaps price off one curve; dropped, $P_j$ is built after $P_D$
- Futures can be used as forwards with no convexity adjustment; dropped, every futures rate must be corrected before use
- Key-rate deltas sum exactly to the parallel DV01; dropped, they match it only to first order in the bump size
<!-- YW5zOjE= -->
> With one curve the index leg is a rolled deposit and telescopes, so a swap's value needs only $P_D$. In the multi-curve world $\sum_k\tau_kP_DF_j\neq P_D(t_0)-P_D(t_n)$, so the index forwards need their own curve, calibrated to index swaps with $P_D$ held fixed (or jointly when instruments entangle). The convexity adjustment of futures and the first-order key-rate identity are separate issues, unrelated to the number of curves.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Multi-curve (Henrard Ch. 2–3)); deck class-12, "OIS discounting and the multi-curve framework"; Henrard ch. 2, ch. 5

## formal-results

Q: Bootstrap residuals $R_i(z)=\text{model}_i(z)-q_i$ define the pillar values $z(q)$ implicitly from the quotes $q$, with $J=\partial\,\text{model}/\partial z$ and $V$ a portfolio value. Which statement of the implicit-function result for par sensitivities is correct?
- $\nabla_qV=J\,\nabla_zV$, valid for any interpolation, and it needs one re-bootstrap per quote to evaluate
- $\nabla_qV=J^{-1}\nabla_zV$, valid only when $J$ is triangular, so it holds for sequential bootstrapping alone
- $\nabla_qV=J^{-\top}\nabla_zV$, valid where $J$ is invertible; one linear solve maps zero risk to par risk
- $\nabla_qV=J^{\top}\nabla_zV$, valid where $J$ is invertible; one matrix product maps zero risk to par risk
<!-- YW5zOjI= -->
> Differentiating $\text{model}(z(q))=q$ gives $J\,\partial z/\partial q=I$, so $\partial z/\partial q=J^{-1}$ when $J$ is invertible (the hypothesis of the implicit function theorem). The chain rule then gives $\nabla_qV^\top=\nabla_zV^\top J^{-1}$, i.e. $\nabla_qV=J^{-\top}\nabla_zV$. Triangularity is not needed, and with AAD for $\nabla_zV$ no re-bootstrap per quote is required; using $J$ or $J^\top$ inverts the mapping.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Par-to-zero transform; AAD for curve risk); deck class-12, "Key-rate deltas and the Jacobian"; Henrard ch. 5 (5.6), App. C.3

Q: Key-rate deltas $\text{KR}_k=V(q+h\,e_k)-V(q)$ bump each par quote $q_k$ by $h$ (one basis point) and re-bootstrap, with $V$ a portfolio value and $e_k$ the $k$-th unit vector. Which statement about $\sum_k\text{KR}_k$ is correct, with its hypotheses?
- It equals the parallel zero-rate DV01 exactly, for any bump size, because tent shifts of zero rates sum to a parallel shift
- It equals the parallel par DV01 exactly for any bump size, because the bootstrap map $q\mapsto z(q)$ is linear in the quotes
- It equals the parallel par DV01 only under local interpolation; with a spline the two can differ already at first order
- It equals the parallel par DV01 to first order, because $q\mapsto z(q)$ is smooth; large bumps or bumping zeros break it
<!-- YW5zOjM= -->
> The bootstrap is a smooth map of the quotes, so to first order $\sum_k\text{KR}_k=\nabla_qV\cdot\mathbf 1\,h$, the derivative along a parallel par shift. Nonlinearity makes the identity approximate for finite bumps, and bumping zero rates is a different object from bumping par quotes. Smoothness, not locality, is the hypothesis: a spline is non-local but still smooth. The map is not linear.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Risk, key-rate deltas (NSB Ch. 9; Henrard 6.7)); deck class-12, "Key-rate deltas and the Jacobian"; Nawalkha–Soto–Beliaeva ch. 9 (Key Rate Durations)

## empirics

Q: The BRL Pré curve is built from DI1 settlements, $\text{PU}=100{,}000/(1+r)^{du/252}$ with $du$ Brazilian business days, interpolated flat-forward-252 between vertices $du_1<du<du_2$. Which construction and acceptance test match the course?
- $P(du)=P(du_1)\bigl(P(du_2)/P(du_1)\bigr)^{\frac{du-du_1}{du_2-du_1}}$ on the B3 calendar; accept if B3's vertices are matched to below $0.1$ bp
- $P(du)$ linear in $du$ between $P(du_1)$ and $P(du_2)$ on a calendar-day count; accept if B3's vertices are matched to below $0.1$ bp
- $P(du)=P(du_1)\bigl(P(du_2)/P(du_1)\bigr)^{\frac{du-du_1}{du_2-du_1}}$ on a calendar-day count; accept if the fitted forwards look smooth to the eye
- Rates $r$ linear in $du$ between the vertices on the B3 calendar; accept if every DI1 settlement reprices to within one basis point of B3
<!-- YW5zOjA= -->
> Flat-forward-252 is linear interpolation of $\ln P$ in business days: a constant overnight forward between DI1 vertices, counted on the B3 holiday calendar. The course's test is external: the curve must reproduce B3's published DI x Pré vertices to below $0.1$ bp, and every input must reprice. Calendar days, or a missing holiday, shift discount factors by about one day of CDI; smoothness is not a validation criterion for this curve.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Interpolation, BRL flat-forward 252 (B3 Curves Manual)); Common pitfalls; deck class-12, "The Brazilian curve: CDI and DI1"; Carreira–Brostowicz ch. 3

Q: Curve risk is validated empirically in the lab: repricing of the inputs, key-rate deltas against the parallel DV01, and adjoint (AAD) sensitivities against bump-and-rebootstrap. Which set of acceptance targets matches the course?
- Inputs reprice to below $0.01$ bp; zero-rate bucket deltas serve directly as hedge notionals; AAD and bump agree to $10^{-2}$
- Inputs reprice to below $0.01$ bp; key rates sum to the parallel DV01 within $0.5\%$; AAD and bump agree to $10^{-6}$
- Inputs reprice to below $0.01$ bp; key rates sum to the parallel zero DV01 exactly; AAD replaces the Jacobian solve
- Inputs reprice to below $1$ bp; key rates sum to the parallel DV01 within $0.5\%$; one re-bootstrap serves all quotes
<!-- YW5zOjE= -->
> The lab's measurable outputs are exact repricing of every input (below $0.01$ bp), key-rate deltas summing to the parallel DV01 within $0.5\%$ (first-order identity, finite bumps), and AAD agreeing with bump-and-rebootstrap to $10^{-6}$. Zero-rate bucket deltas are not hedge ratios, since hedges are against quotes; AAD gives $\nabla_zV$ but the par map still needs the solve with $J^\top$; finite-difference key rates need one re-bootstrap per quote.
> Ref: rules/12_yield-curve-risk-free.md, Learning goals; Common pitfalls; deck class-12, "Lab brief"; Henrard ch. 6 (6.7 Portfolio hedging), App. C.3
