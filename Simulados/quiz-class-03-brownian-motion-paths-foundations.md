---
quiz: "Class 03 — Brownian Motion and Path Construction: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: On $(\Omega,\mathcal F,\{\mathcal F_t\},\mathbb P)$, which list defines an $\{\mathcal F_t\}$-Brownian motion $W$?
- $W_0=0$, differentiable paths, and for $0=t_0<\dots<t_m$ independent increments $W_{t_{j+1}}-W_{t_j}\sim N(0,t_{j+1}-t_j)$
- $W_0=0$, continuous paths, and for $0=t_0<\dots<t_m$ independent increments $W_{t_{j+1}}-W_{t_j}\sim N(0,(t_{j+1}-t_j)^2)$
- $W_0=0$, continuous paths, and $W_t\sim N(0,t)$ for each $t$, with $W_t$ being $\mathcal F_t$-measurable for every $t\ge0$
- $W_0=0$, continuous paths, and increments $W_u-W_t\sim N(0,u-t)$ independent of $\mathcal F_t$ for all $t<u$
<!-- YW5zOjM= -->
> The definition fixes the start, path continuity, independent Gaussian increments with variance equal to elapsed time, and (for a filtration) independence of future increments from current information. Variance $(\Delta t)^2$ is the "scale by $\Delta t$" bug; marginals $N(0,t)$ alone do not fix the joint law; differentiability is false for BM.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Definition); Shreve II (S-II) ch. 3, Definition 3.3.1

Q: For a partition $\Pi$ of $[0,T]$ with increments $D_j=W_{t_{j+1}}-W_{t_j}$, $\delta_j=t_{j+1}-t_j$ and $Q_\Pi=\sum_jD_j^2$, which argument proves $Q_\Pi\to T$ in $L^2$ as $\|\Pi\|\to0$?
- $\mathbb EQ_\Pi=T$, and $\operatorname{Var}Q_\Pi=\sum_j\delta_j^2\to0$, using $\mathbb ED_j^4=2\delta_j^2$ and independence of the increments
- $\mathbb EQ_\Pi=T$, and $\operatorname{Var}Q_\Pi=2\sum_j\delta_j^2\le2T\|\Pi\|\to0$, via $\mathbb ED_j^4=3\delta_j^2$ and independent increments
- $\mathbb EQ_\Pi=T$, and $\operatorname{Var}Q_\Pi=2T^2$ for every $\Pi$, using $\mathbb ED_j^4=3\delta_j^2$ and the continuity of the paths
- $\mathbb EQ_\Pi\to T$, and $\operatorname{Var}Q_\Pi=3\sum_j\delta_j^2\to0$, using the Gaussian marginals of $D_j$ only, with no independence
<!-- YW5zOjE= -->
> The mean is exact; the variance of each squared increment is $3\delta_j^2-\delta_j^2=2\delta_j^2$, and independence lets the variances add. The sum is bounded by $2T\|\Pi\|$, so it vanishes with the mesh. Without independence the cross terms survive, and the fourth moment of $N(0,\delta)$ is $3\delta^2$, not $2\delta^2$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Quadratic variation); Shreve II (S-II) ch. 3, Theorem 3.4.3

## formal-setup

Q: Which Gaussian-process characterisation of Brownian motion is correct?
- A centred Gaussian process with continuous paths and $\operatorname{Cov}(W_s,W_t)=\min(s,t)$
- A centred Gaussian process with continuous paths and $\operatorname{Cov}(W_s,W_t)=st$
- A centred Gaussian process with continuous paths and $\operatorname{Cov}(W_s,W_t)=|t-s|$
- A centred Gaussian process with $\operatorname{Cov}(W_s,W_t)=\min(s,t)$, continuity being implied
<!-- YW5zOjA= -->
> For $s\le t$, $\operatorname{Cov}(W_s,W_t)=\operatorname{Cov}(W_s,W_s+(W_t-W_s))=s$ by independent increments. $st$ is the covariance of $tZ$ (one normal scaled), $|t-s|$ is the variance of an increment, and continuity must be assumed: the covariance fixes the finite-dimensional laws, not the paths.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Definition); Shreve II (S-II) ch. 3, 3.3

Q: For $s<t<u$ and a standard Brownian motion $W$, what is the law of $W_t$ given $W_s=a$ and $W_u=b$?
- $N\!\left(\tfrac{a+b}{2},\ \tfrac{(t-s)(u-t)}{u-s}\right)$
- $N\!\left(a+\tfrac{t-s}{u-s}(b-a),\ (t-s)(u-t)\right)$
- $N\!\left(a+\tfrac{t-s}{u-s}(b-a),\ \tfrac{(t-s)(u-t)}{u-s}\right)$
- $N\!\left(a+\tfrac{t-s}{u-s}(b-a),\ \tfrac{(t-s)^2}{u-s}\right)$
<!-- YW5zOjI= -->
> Gaussian conditioning on $(W_s,W_u)$ gives linear interpolation for the mean and variance $\frac{(t-s)(u-t)}{u-s}$, zero at both ends. Dropping the $u-s$ denominator is the classic bridge bug; $\frac{(t-s)^2}{u-s}$ is the variance of the interpolated mean, not of the residual; the midpoint mean holds only for $t=(s+u)/2$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Brownian bridge); Shreve II (S-II) ch. 4, 4.7

## conditions

Q: Which triple consists only of $\{\mathcal F_t\}$-martingales, for a Brownian motion $W$ and a constant $\sigma$?
- $W_t$, $W_t^2-t^2$ and $\exp(\sigma W_t-\tfrac12\sigma^2t)$
- $W_t$, $W_t^2-t$ and $\exp(\sigma W_t-\tfrac12\sigma^2t)$
- $W_t$, $W_t^2-t$ and $\exp(\sigma W_t+\tfrac12\sigma^2t)$
- $W_t$, $W_t^2$ and $\exp(\sigma W_t-\sigma^2t)$
<!-- YW5zOjE= -->
> $\mathbb E[W_t^2\mid\mathcal F_s]=W_s^2+(t-s)$, so the compensator of $W^2$ is $t$. For the exponential, $\mathbb Ee^{\sigma N(0,\tau)}=e^{\sigma^2\tau/2}$, so exactly $-\tfrac12\sigma^2t$ removes the drift. $W^2$ alone is a submartingale; the other exponentials drift up or down.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Martingales); Shreve II (S-II) ch. 3, Theorem 3.6.1

Q: For $m>0$ and $\tau_m=\inf\{t:W_t=m\}$, the exponential martingale stopped at $t\wedge\tau_m$ gives $1=\mathbb E\exp(\sigma W_{t\wedge\tau_m}-\tfrac12\sigma^2(t\wedge\tau_m))$. Which condition lets one pass $t\to\infty$ inside the expectation?
- $\tau_m$ is bounded a.s., so $t\wedge\tau_m=\tau_m$ for all $t$ large enough
- The martingale property alone, since stopped martingales keep mean one
- $\sigma<0$, so the integrand is bounded by one and decays to zero
- $\sigma>0$, so $W_{t\wedge\tau_m}\le m$ bounds the integrand by $e^{\sigma m}$
<!-- YW5zOjM= -->
> Dominated convergence needs a bound: for $\sigma>0$ the stopped path never exceeds $m$, so the integrand stays below $e^{\sigma m}$. The martingale property gives mean one at each finite $t$ but not in the limit; $\tau_m$ is finite a.s. but not bounded (its mean is infinite); for $\sigma<0$ the integrand is not bounded on the paths that dive.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Reflection principle); Shreve II (S-II) ch. 3, 3.6

## assumptions

Q: The reflection principle gives $\mathbb P(\max_{s\le T}W_s\ge m)=2\,\mathbb P(W_T\ge m)$ for a standard Brownian motion and $m>0$. What does its proof rely on, and what breaks for $X_t=W_t+\mu t$ with $\mu\neq0$?
- Strong Markov at $\tau_m$ and symmetry of the restarted BM; with drift the reflected path is not equally likely, so the factor $2$ fails
- Independence of increments over fixed dates; with drift the increments are still independent, so the factor $2$ holds for $X$ unchanged
- Path continuity alone; with drift the paths of $X$ are still continuous, so $\mathbb P(\max X\ge m)=2\mathbb P(X_T\ge m)$ still holds
- The Markov property at the fixed date $T$; with a drift $\mu$ that property fails, so $\mathbb P(\max X\ge m)$ has no closed form
<!-- YW5zOjA= -->
> The proof reflects the path after the stopping time $\tau_m$: the strong Markov property restarts a fresh BM there, and its symmetry makes the reflected path equally likely. A drift breaks the symmetry (handled later by Girsanov); continuity and independent increments alone are not enough; $X$ is still Markov.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Reflection principle); Shreve II (S-II) ch. 3, 3.7

Q: A barrier probability is estimated with the maximum over a simulation grid of step $\Delta t$, while the closed form assumes continuous monitoring. What does that assumption buy, and what happens on the grid?
- The grid maximum is unbiased for the true maximum, so more paths remove the gap at the rate $N^{-1/2}$
- The grid maximum overstates the maximum, so a simulated up-and-out price is too low by $O(\Delta t)$
- The grid maximum understates the maximum, so an up-and-out price is too high by $O(\sqrt{\Delta t})$
- The grid maximum understates the maximum, but the bias is $O(\Delta t^2)$ and safe to ignore at $\Delta t\le10^{-2}$
<!-- YW5zOjI= -->
> Continuous monitoring is what makes the reflection formula exact. On a grid, excursions between dates are missed, so the maximum is biased low and knock-outs too rare: the up-and-out price is too high, with a bias of order $\sqrt{\Delta t}$. Shrinking the Monte Carlo error does nothing to it; the fix is the bridge crossing probability or a barrier shift by $\beta\sigma\sqrt{\Delta t}$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Discrete monitoring); Glasserman (GL) 6.4

## formal-results

Q: For a standard Brownian motion, $m>0$, $\tau_m=\inf\{t:W_t=m\}$ and $\Phi$ the standard normal cdf, which set of results is correct?
- $\mathbb P(\tau_m\le t)=1-\Phi(m/\sqrt t)$, $\mathbb Ee^{-\alpha\tau_m}=e^{-m\sqrt{2\alpha}}$, and $\mathbb E\tau_m=m^2$
- $\mathbb P(\tau_m\le t)=2(1-\Phi(m/\sqrt t))$, $\mathbb Ee^{-\alpha\tau_m}=e^{-m\sqrt{\alpha}}$, and $\mathbb E\tau_m=m^2$
- $\mathbb P(\tau_m\le t)=2(1-\Phi(m/t))$, $\mathbb Ee^{-\alpha\tau_m}=e^{-m\sqrt{2\alpha}}$, and $\mathbb E\tau_m=\infty$
- $\mathbb P(\tau_m\le t)=2(1-\Phi(m/\sqrt t))$, $\mathbb Ee^{-\alpha\tau_m}=e^{-m\sqrt{2\alpha}}$, and $\mathbb E\tau_m=\infty$
<!-- YW5zOjM= -->
> Reflection doubles the probability of ending above $m$; the Laplace transform follows from the exponential martingale with $\alpha=\sigma^2/2$; letting $\alpha\downarrow0$ gives $\tau_m<\infty$ a.s., while differentiating shows an infinite mean. $m^2$ is the mean exit time of the symmetric interval $(-m,m)$, not of a one-sided level; scaling uses $\sqrt t$, not $t$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Reflection principle); Shreve II (S-II) ch. 3, Theorems 3.6.2 and 3.7.1

Q: Which statement of the Markov property of Brownian motion is correct, for Borel $f$ and $0\le s\le t$, with $p(\tau,x,y)=e^{-(y-x)^2/(2\tau)}/\sqrt{2\pi\tau}$?
- $\mathbb E[f(W_t)\mid\mathcal F_s]=g(W_s)$ with $g(x)=\int f(y)\,p(t-s,x,y)\,dy$
- $\mathbb E[f(W_t)\mid\mathcal F_s]=g(W_s)$ with $g(x)=\int f(y)\,p(t,x,y)\,dy$
- $\mathbb E[f(W_t)\mid\mathcal F_s]=f(W_s)$ for every $f$, since $W$ is a martingale
- $\mathbb E[f(W_t)\mid\mathcal F_s]=g(W_s,\max_{r\le s}W_r)$ with a Gaussian kernel $p(t-s,x,y)$
<!-- YW5zOjA= -->
> Write $W_t=W_s+(W_t-W_s)$: the first term is known at $s$, the second independent of $\mathcal F_s$ with variance $t-s$, so the independence lemma gives $g(x)=\mathbb Ef(x+W_t-W_s)$. The elapsed time is $t-s$, not $t$; the martingale property covers $f(x)=x$ only; the past maximum adds nothing once $W_s$ is known.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Markov property); Shreve II (S-II) ch. 3, Theorem 3.5.1

## empirics

Q: A stock follows $S_t=S_0e^{\sigma W_t+(\alpha-\sigma^2/2)t}$ and is observed on a grid of $n$ equal steps over $[T_1,T_2]$. Which estimator of $\sigma^2$ and which error behaviour are correct?
- $\frac{1}{T_2-T_1}\sum_j\ln\frac{S_{t_{j+1}}}{S_{t_j}}$, which needs $\alpha$ known, with error $\propto n^{-1}$
- $\frac{1}{T_2-T_1}\sum_j\bigl(\ln\frac{S_{t_{j+1}}}{S_{t_j}}\bigr)^2$, with no need for $\alpha$, with error $\propto n^{-1/2}$
- $\frac{1}{T_2-T_1}\sum_j\bigl(\ln\frac{S_{t_{j+1}}}{S_{t_j}}\bigr)^2$, which needs $\alpha$ known, with error $\propto n^{-1}$
- $\frac{1}{n}\sum_j\bigl(\ln\frac{S_{t_{j+1}}}{S_{t_j}}\bigr)^2$, with no need for $\alpha$, with error $\propto (T_2-T_1)^{-1/2}$
<!-- YW5zOjE= -->
> Realised variance rests on the quadratic variation $[\ln S,\ln S]=\sigma^2t$: the drift contributes $O(\Delta t^2)$ per step and vanishes in the limit, and the sampling error of the sum of squared Gaussian increments falls like $n^{-1/2}$ (standard deviation $\sqrt{2/n}$ in relative terms). The plain sum of log returns estimates the drift, and dividing by $n$ omits the time scaling.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Quadratic variation); Shreve II (S-II) ch. 3, 3.4.3

Q: Three path builders (incremental/Cholesky, Brownian bridge, PCA) write $W=AZ$ with $AA^\top=C$, $C_{ij}=\min(t_i,t_j)$ and $Z\sim N(0,I_n)$. Which validation plan is correct?
- Rank the builders by the plain Monte Carlo standard error of a test price, since PCA concentrates variance and so lowers it
- Check only the diagonal $\operatorname{Var}W_{t_i}=t_i$ of the sample covariance, since off-diagonals follow from it
- Check the full sample covariance against $\min(t_i,t_j)$, and expect equal plain MC prices and errors across builders
- Check that each simulated path has realised quadratic variation exactly $T$, since that identity holds path by path
<!-- YW5zOjI= -->
> All three builders have the same law, so plain MC prices and standard errors must agree; they differ only in which normal drives which feature, which matters for QMC and stratification (measured by $\sum_{j\le k}\lambda_j/\sum_j\lambda_j$). The off-diagonal $\min(s,t)$ is exactly where a wrong builder shows; realised QV on a finite grid is random, with error of order $n^{-1/2}$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (PCA construction) and Common pitfalls; Glasserman (GL) 3.1
