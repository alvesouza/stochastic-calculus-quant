---
quiz: "Class 04 — Itô Calculus: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: Let $W$ be a Brownian motion with filtration $\{\mathcal F_t\}$. How is the Itô integral $\int_0^T\Delta_t\,dW_t$ defined, and for which integrands?
- For adapted $\Delta$ with $\mathbb E\int_0^T\Delta_t^2dt<\infty$, as the $L^2$ limit of left-point sums $\sum_j\Delta_{t_j}(W_{t_{j+1}}-W_{t_j})$ of simple approximations
- For continuous $\Delta$, as the pathwise Riemann–Stieltjes limit of $\sum_j\Delta_{\xi_j}(W_{t_{j+1}}-W_{t_j})$ for any $\xi_j\in[t_j,t_{j+1}]$, path by path
- For adapted $\Delta$ with $\mathbb E\int_0^T\Delta_t^2dt<\infty$, as the $L^2$ limit of midpoint sums $\sum_j\tfrac12(\Delta_{t_j}+\Delta_{t_{j+1}})(W_{t_{j+1}}-W_{t_j})$
- For any $\Delta$ with $\int_0^T\Delta_t^2dt<\infty$ a.s., anticipating or not, as the $L^2$ limit of left-point sums $\sum_j\Delta_{t_j}(W_{t_{j+1}}-W_{t_j})$
<!-- YW5zOjA= -->
> The construction uses adapted, square-integrable integrands, approximates them by simple processes fixed at the left endpoint, and extends by the isometry (the sums are Cauchy in $L^2$). Paths have infinite first variation, so there is no pathwise Riemann–Stieltjes integral; midpoint sums give the Stratonovich integral; adaptedness is what makes the left-point rule meaningful.
> Ref: rules/04_ito-calculus.md, Key concepts (Simple integrands, Properties); Shreve II (S-II) ch. 4, 4.2–4.3

Q: For an adapted integrand $\Delta$ and $I_t=\int_0^t\Delta_u\,dW_u$, which condition makes $I$ a true martingale with $\mathbb E I_t=0$, and what holds without it?
- $\int_0^t\Delta_u^2du<\infty$ a.s. suffices for a true martingale; without it $I$ is not defined
- $\Delta$ bounded is necessary; without it $I$ is a submartingale with $\mathbb EI_t\ge0$
- $\mathbb E\int_0^t\Delta_u^2du<\infty$ suffices; without it $I$ may be only a local martingale
- $\Delta$ continuous suffices; without it $I$ is a martingale but the isometry fails
<!-- YW5zOjI= -->
> Square integrability in expectation gives the isometry and the martingale property, hence mean zero. With only $\int\Delta^2<\infty$ a.s., the integral is still defined (by localisation) but may be a strict local martingale, and $\mathbb EI_t=0$ can fail. Boundedness is sufficient, not necessary; continuity of $\Delta$ is not the relevant condition.
> Ref: rules/04_ito-calculus.md, Key concepts (Properties) and Common pitfalls; Shreve II (S-II) ch. 4, Theorem 4.3.1

## formal-setup

Q: An Itô process is $X_t=X_0+\int_0^t\Delta_u\,dW_u+\int_0^t\Theta_u\,du$ with adapted $\Delta,\Theta$. What is its quadratic variation $[X,X]_t$?
- $\int_0^t(\Delta_u^2+\Theta_u^2)\,du$, since both the $dW$ and the $dt$ parts accumulate variation
- $\int_0^t\Delta_u^2\,du$, since the $dt$ part has finite variation, hence zero quadratic variation
- $\int_0^t\Delta_u^2\,du+\bigl(\int_0^t\Theta_u\,du\bigr)^2$, the variation plus the squared drift
- $\int_0^t|\Delta_u|\,du$, since quadratic variation adds absolute loadings over time
<!-- YW5zOjE= -->
> By the multiplication table $dW\,dW=dt$, $dW\,dt=dt\,dt=0$, so $dX\,dX=\Delta^2dt$: only the Brownian part accumulates quadratic variation. A finite-variation drift contributes nothing in the limit, and quadratic variation scales with the square of the loading.
> Ref: rules/04_ito-calculus.md, Key concepts (Itô process); Shreve II (S-II) ch. 4, 4.4

Q: Given independent Brownian motions $W_1,W_2$ and a correlation $\rho\in[-1,1]$, which construction gives a Brownian motion $W_3$ with $dW_1\,dW_3=\rho\,dt$?
- $W_3=\rho W_1+(1-\rho)W_2$, which gives $dW_1\,dW_3=\rho\,dt$ and is a BM
- $W_3=\rho W_1+(1-\rho^2)W_2$, which gives $dW_3\,dW_3=dt$ for every $\rho$
- $W_3=\sqrt\rho\,W_1+\sqrt{1-\rho}\,W_2$, a BM by Lévy for $\rho\ge0$
- $W_3=\rho W_1+\sqrt{1-\rho^2}\,W_2$, a BM by Lévy with $[W_3,W_3]_t=t$
<!-- YW5zOjM= -->
> $dW_3\,dW_3=(\rho^2+1-\rho^2)dt=dt$ and $W_3$ is a continuous martingale, so Lévy makes it a BM; $dW_1\,dW_3=\rho\,dt$. With $1-\rho$ or $1-\rho^2$ the quadratic variation is not $t$, so $W_3$ is not a BM; the square-root version gives correlation $\sqrt\rho$.
> Ref: rules/04_ito-calculus.md, Key concepts (Multidimensional, Lévy's characterisation); Shreve II (S-II) ch. 4, 4.6

## conditions

Q: Let $dX_t=\Theta_t\,dt+\Delta_t\,dW_t$ and $f\in C^{1,2}$. Which condition on $f$ makes $f(t,X_t)$ a local martingale?
- $f_t+\Theta f_x+\tfrac12\Delta f_{xx}=0$
- $f_t+\tfrac12\Delta^2f_{xx}=0$
- $f_t+\Theta f_x+\tfrac12\Delta^2f_{xx}=0$
- $f_t+\Theta f_x+\Delta^2f_{xx}=0$
<!-- YW5zOjI= -->
> By Itô–Doeblin the $dt$ coefficient of $df$ is $f_t+\Theta f_x+\tfrac12\Delta^2f_{xx}$; setting it to zero leaves only $\Delta f_x\,dW$, a local martingale (a true one if $\mathbb E\int\Delta^2f_x^2<\infty$). Dropping the second-order term is the ordinary chain rule; dropping $\Theta f_x$ ignores the drift; the full $f_{xx}$ weight double counts.
> Ref: rules/04_ito-calculus.md, Key concepts (Itô–Doeblin formula); Shreve II (S-II) ch. 4, Theorem 4.4.6

Q: The stock follows $dS=\alpha S\,dt+\sigma S\,dW$ and the discount process $dD=-rD\,dt$, with constants $\alpha,\sigma,r$. Which condition makes $D_tS_t$ a martingale?
- $\alpha=r$, since $d(DS)=DS[(\alpha-r)dt+\sigma\,dW]$ with no cross term
- $\alpha=r-\tfrac12\sigma^2$, since $d(DS)$ carries $-\tfrac12\sigma^2$
- $\alpha=r+\tfrac12\sigma^2$, since $d(DS)$ carries a cross term $dD\,dS$
- No condition, since $D$ has no $dW$ part and $d(DS)=D\,dS$
<!-- YW5zOjA= -->
> The product rule gives $d(DS)=D\,dS+S\,dD+dD\,dS$, and the cross term vanishes because $D$ has no $dW$ part, so $d(DS)=DS[(\alpha-r)dt+\sigma\,dW]$. The drift vanishes iff $\alpha=r$ (and $\sigma S D$ is square integrable). The $-\tfrac12\sigma^2$ belongs to $d\ln S$, not to $d(DS)$; forgetting $S\,dD$ is the last option's error.
> Ref: rules/04_ito-calculus.md, Key concepts (Product rule); Shreve II (S-II) ch. 4, 4.6

## assumptions

Q: The Itô integral evaluates the integrand at the left endpoint of each interval. What does that choice buy, and what is lost with the midpoint (Stratonovich) rule?
- Left point buys the ordinary chain rule $df=f'\,dX$; the midpoint rule keeps the martingale property but loses the isometry
- Left point is a numerical convenience only; both rules give the same limit, $\tfrac12W_T^2-\tfrac12T$ for $\int W\,dW$
- Left point buys a smaller discretisation error, $O(\Delta t)$; the midpoint rule converges to the same limit more slowly
- Left point buys the martingale property and the isometry; the midpoint rule gives $\tfrac12W_T^2$ for $\int W\,dW$
<!-- YW5zOjM= -->
> The integrand fixed before the increment is revealed is adapted, so each term has conditional mean zero: martingale and isometry follow (the position is chosen before the price moves). The midpoint rule converges to a different limit, off by $\tfrac12[W,W]_T=\tfrac12T$ for $\int W\,dW$: ordinary calculus rules, but no martingale property.
> Ref: rules/04_ito-calculus.md, Key concepts (Canonical example); Shreve II (S-II) ch. 4, 4.3

Q: The martingale representation theorem assumes that $\{\mathcal F_t\}$ is the filtration generated by the Brownian motion $W$. What does that assumption buy, and what breaks if $\{\mathcal F_t\}$ also carries a second independent source of risk?
- It buys continuity of all martingales; with a second source, martingales may jump but every claim stays hedgeable with $W$ alone
- It buys $M_t=M_0+\int_0^t\Gamma_u\,dW_u$ for every martingale; with a second source some claims cannot be hedged with $W$
- It buys uniqueness of $\mathbb P$; with a second source, two different measures describe $W$ but every claim is still hedgeable with $W$
- It buys the isometry; with a second source, $\int\Gamma\,dW$ is no longer a martingale, though every claim is still hedgeable with $W$
<!-- YW5zOjE= -->
> With a Brownian filtration, every martingale is a stochastic integral against $W$; combined with the measure change of class 06 the integrand $\Gamma$ is the hedge, which is completeness. If the information contains risk not spanned by $W$, a claim depending on it has a component orthogonal to every $\int\Gamma\,dW$ and cannot be replicated: the market is incomplete.
> Ref: rules/04_ito-calculus.md, Key concepts (Martingale representation); Shreve II (S-II) ch. 5, 5.3; Øksendal (ØK) ch. 4

## formal-results

Q: Which statement of the Itô–Doeblin formula is correct and complete, for $dX_t=\Delta_t\,dW_t+\Theta_t\,dt$?
- If $f_t,f_x,f_{xx}$ are continuous, $df(t,X_t)=(f_t+\Theta f_x+\tfrac12\Delta^2f_{xx})\,dt+\Delta f_x\,dW_t$
- If $f_t,f_x$ are continuous, $df(t,X_t)=(f_t+\Theta f_x)\,dt+\Delta f_x\,dW_t$, no $f_{xx}$ needed
- If $f_t,f_x,f_{xx}$ are continuous, $df(t,X_t)=(f_t+\Theta f_x)\,dt+(\Delta f_x+\tfrac12\Delta^2f_{xx})\,dW_t$
- If $f$ is analytic, $df(t,X_t)=(f_t+\Theta f_x+\tfrac12\Delta^2f_{xx}+\tfrac16\Delta^3f_{xxx})\,dt+\Delta f_x\,dW_t$
<!-- YW5zOjA= -->
> The hypothesis $f\in C^{1,2}$ is what the second-order Taylor expansion needs; $dX\,dX=\Delta^2dt$ puts the $\tfrac12\Delta^2f_{xx}$ term in the drift, not in the $dW$ part. Third-order terms vanish since $\sum|D_j|^3\le\max|D_j|\sum D_j^2\to0$; without $f_{xx}$ one is back to the ordinary chain rule.
> Ref: rules/04_ito-calculus.md, Key concepts (Itô–Doeblin formula); Shreve II (S-II) ch. 4, Theorem 4.4.6

Q: Which statement of Lévy's characterisation of Brownian motion is correct?
- Any martingale $M$ with $M_0=0$ and $\mathbb EM_t^2=t$ for all $t$ is a Brownian motion
- Any continuous process $M$ with $M_0=0$ and $[M,M]_t=t$ for all $t$ is a Brownian motion
- Any continuous martingale $M$ with $M_0=0$ and $\mathbb E[M_t]=0$ for all $t$ is a Brownian motion
- Any continuous martingale $M$ with $M_0=0$ and $[M,M]_t=t$ for all $t$ is a Brownian motion
<!-- YW5zOjM= -->
> All three hypotheses matter: continuity excludes the compensated Poisson process $N_t-t$, which is a martingale with $\mathbb EM_t^2=t$; the martingale property excludes $W_t+t$, which has $[M,M]_t=t$; and the quadratic variation condition fixes the Gaussian variance (any $\int\Delta\,dW$ has mean zero).
> Ref: rules/04_ito-calculus.md, Key concepts (Lévy's characterisation); Shreve II (S-II) ch. 4, Theorem 4.6.4

## empirics

Q: A lab simulates $P$ paths on $n$ equal steps over $[0,T]$ and computes the left-point sum $L_n$ and the midpoint sum $M_n$ for $\int_0^TW\,dW$. Since $M_n-L_n=\tfrac12\sum_jD_j^2$ with $D_j$ the increments, which test is correct?
- Check that $M_n-L_n\to0$ as $n$ grows, since both sums approximate the same integral
- Check that the mean of $M_n-L_n$ grows like $n$, since the number of terms grows with $n$
- Check that $M_n-L_n$ has mean $T/2$ for every $n$ and standard deviation $T/\sqrt{2n}$
- Check that $M_n-L_n$ has mean $T/2$ only as $n\to\infty$, with an $O(1/n)$ bias before
<!-- YW5zOjI= -->
> $\mathbb E\sum D_j^2=T$ exactly and $\operatorname{Var}\sum D_j^2=2\sum\delta_j^2=2T^2/n$, so the gap has mean $T/2$ at every $n$ and standard deviation $T/\sqrt{2n}$: it converges to $T/2$, not to zero. That is the Itô–Stratonovich gap $\tfrac12[W,W]_T$; the number of terms grows but each squared increment shrinks like $T/n$.
> Ref: rules/04_ito-calculus.md, Key concepts (Canonical example); Shreve II (S-II) ch. 4, 4.3

Q: A C++ RNG layer must give bitwise-reproducible normals that later feed QMC and common random numbers. Which design and test plan is correct?
- `std::normal_distribution` on a seeded `std::mt19937_64`, one seed per thread from `std::random_device`, tested by sample mean and variance only
- Seeded `std::mt19937_64`, own inverse-CDF normals (one per uniform), fixed seeds or skip-ahead; tested by moments, KS and bit identity across compilers
- A seeded `std::mt19937_64`, normals by Box–Muller (two uniforms per pair of normals), seeds `seed + thread_id` per stream, tested by moments and a KS test
- `std::normal_distribution` on a fixed-seed `std::mt19937_64`, skip-ahead per stream, tested by moments and KS, since the standard fixes both engine and distribution
<!-- YW5zOjE= -->
> The standard fixes the engine's output sequence but not the distribution algorithms, so the transform must be your own; the inverse CDF keeps the $k$-th normal a function of the $k$-th uniform, which QMC requires (Box–Muller breaks it). Seeds from `std::random_device` or `seed + thread_id` are not reproducible and may overlap. Moments and KS test the law; bit identity tests reproducibility.
> Ref: rules/04_ito-calculus.md, Key concepts (Reproducible randomness) and Common pitfalls; Jäckel, "Pseudo-random numbers"; Duffy (DU) ch. 26
