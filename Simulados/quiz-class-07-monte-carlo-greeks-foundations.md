---
quiz: "Class 07 — Monte Carlo Pricing and Simulation Greeks: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: The price is $V=\tilde{\mathbb E}[Y]$ with $Y=e^{-rT}h(\text{path})$, estimated by $\hat V_n=\frac1n\sum_{i=1}^nY_i$ from i.i.d. replications with sample standard deviation $s_n$. Which statement of the estimation problem and its error bar is correct?
- Paths simulated under the real $\mathbb P$ with drift $\alpha$, and the 95% interval $\hat V_n\pm1.96\,s_n/\sqrt n$
- Paths simulated under $\tilde{\mathbb P}$ with drift $r$, and the 95% interval $\hat V_n\pm1.96\,s_n/n$
- Paths simulated under $\tilde{\mathbb P}$ with drift $r$, and the 95% interval $\hat V_n\pm1.96\,s_n$
- Paths simulated under $\tilde{\mathbb P}$ with drift $r$, and the 95% interval $\hat V_n\pm1.96\,s_n/\sqrt n$
<!-- YW5zOjM= -->
> The target is a risk-neutral expectation, so paths must follow the $\tilde{\mathbb P}$ dynamics. The CLT gives $\sqrt n(\hat V_n-V)/s_n\Rightarrow N(0,1)$: the error falls like $n^{-1/2}$ whatever the dimension. $s_n$ alone is the spread of one path; $s_n/n$ overstates the precision by a factor $\sqrt n$.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Estimator and error); Glasserman (GL) 1.1

Q: A pathwise Greek uses $\frac{d}{d\theta}\tilde{\mathbb E}[Y(\theta)]=\tilde{\mathbb E}[\frac{dY}{d\theta}]$. Which condition justifies the interchange?
- $Y(\theta)$ a.s. continuous, a.e. differentiable, with an integrable Lipschitz bound in $\theta$
- $Y(\theta)$ integrable for every $\theta$, with $\tilde{\mathbb E}[Y(\theta)]$ differentiable in $\theta$
- $Y(\theta)$ differentiable a.e. in $\theta$, with $\frac{dY}{d\theta}$ bounded wherever it exists
- $Y(\theta)$ a.s. monotone in $\theta$, so that the expectation inherits its derivative path by path
<!-- YW5zOjA= -->
> Differentiability of the expectation says nothing about the paths; a.e. differentiability alone fails for a digital, whose path derivative is $0$ a.e. while the true delta is positive (the mass sits in the jump). Continuity plus an integrable Lipschitz bound lets dominated convergence move the derivative inside.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Pathwise); Glasserman (GL) 7.2.2

## formal-setup

Q: Write $V(\theta)=\int h(x)\,g_\theta(x)\,dx$, with $g_\theta$ the density of $X$ (for example $S_T$). Which expression defines the likelihood-ratio estimator of $V'(\theta)$?
- $\tilde{\mathbb E}\bigl[h'(X)\,\partial_\theta\ln g_\theta(X)\bigr]$
- $\tilde{\mathbb E}\bigl[h(X)\,\partial_\theta g_\theta(X)\bigr]$
- $\tilde{\mathbb E}\bigl[h(X)\,\partial_\theta\ln g_\theta(X)\bigr]$
- $\tilde{\mathbb E}[h(X)]\;\partial_\theta\ln\tilde{\mathbb E}[g_\theta(X)]$
<!-- YW5zOjI= -->
> The parameter is moved into the density: $\int h\,\partial_\theta g_\theta=\int h\,(\partial_\theta\ln g_\theta)\,g_\theta$, the payoff times the score. No derivative of $h$ appears, which is why it works for digitals and barriers. Omitting the division by $g_\theta$ leaves a quantity that is not an expectation under $g_\theta$.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Likelihood ratio); Glasserman (GL) 7.3

Q: A Bermudan put with exercise dates $t_1<\dots<t_m$ and intrinsic values $h_j$ is priced by Longstaff–Schwartz. Which formulation is correct?
- $V_j=\max(h_j,C_j)$ with $C_j=\tilde{\mathbb E}[e^{-r\Delta t}V_{j+1}\mid S_{t_j}]$, regressed on $\psi_k(S_{t_{j+1}})$ over all paths
- $V_j=\max(h_j,C_j)$ with $C_j=\tilde{\mathbb E}[e^{-r\Delta t}V_{j+1}\mid S_{t_j}]$, regressed on $\psi_k(S_{t_j})$ over in-the-money paths
- $V_j=h_j+C_j$ with $C_j=\tilde{\mathbb E}[e^{-r\Delta t}V_{j+1}\mid S_{t_j}]$, regressed on $\psi_k(S_{t_j})$ over in-the-money paths
- $V_j=\max(h_j,C_j)$ with $C_j=\max_{k>j}e^{-r(t_k-t_j)}h_k$ along each path, read off directly with no regression step
<!-- YW5zOjE= -->
> Dynamic programming compares exercise now with the conditional expected continuation; the regression of realised discounted cash flows on functions of the current state is an $L^2$ projection estimate of $C_j$. Only in-the-money paths matter for the decision. Regressors at $t_{j+1}$ use future information, and the pathwise maximum is perfect foresight.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Longstaff–Schwartz); Glasserman (GL) 8.6

## conditions

Q: A control variate $X$ with known mean gives $Y(b)=Y-b(X-\mathbb EX)$. Which optimal $b^*$ and variance ratio $\operatorname{Var}Y(b^*)/\operatorname{Var}Y$ are correct, with $\rho_{XY}=\operatorname{Corr}(X,Y)$?
- $b^*=\dfrac{\operatorname{Cov}(X,Y)}{\operatorname{Var}X}$ and ratio $1-\rho_{XY}^2$
- $b^*=\dfrac{\operatorname{Cov}(X,Y)}{\operatorname{Var}Y}$ and ratio $1-\rho_{XY}^2$
- $b^*=\dfrac{\operatorname{Var}X}{\operatorname{Cov}(X,Y)}$ and ratio $1-|\rho_{XY}|$
- $b^*=\dfrac{\operatorname{Cov}(X,Y)}{\operatorname{Var}X}$ and ratio $\rho_{XY}^2$
<!-- YW5zOjA= -->
> Minimising $\operatorname{Var}Y-2b\operatorname{Cov}(X,Y)+b^2\operatorname{Var}X$ gives the first-order condition $b^*=\operatorname{Cov}(X,Y)/\operatorname{Var}X$ (the OLS slope of $Y$ on $X$), and substituting leaves $(1-\rho^2)\operatorname{Var}Y$. $\rho^2$ is the share removed, not kept; dividing by $\operatorname{Var}Y$ is the regression of $X$ on $Y$.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Variance reduction); Glasserman (GL) ch. 4

Q: Antithetic sampling pairs $Y=f(Z)$ with $\tilde Y=f(-Z)$, $Z\sim N(0,1)$, and $\rho=\operatorname{Corr}(Y,\tilde Y)$. When does it beat two independent draws at the same cost?
- Always, since $\operatorname{Var}\bigl(\tfrac{Y+\tilde Y}{2}\bigr)=\tfrac14\operatorname{Var}Y$ for any $f$
- Iff $\rho>0$, since the pair variance is $\tfrac12\operatorname{Var}Y(1-\rho)$
- Iff $f$ is even, since $f(Z)=f(-Z)$ makes each antithetic pair exact and free of noise
- Iff $\rho<0$, since the pair variance is $\tfrac12\operatorname{Var}Y(1+\rho)$; monotone $f$ suffices
<!-- YW5zOjM= -->
> Two independent draws give $\tfrac12\operatorname{Var}Y$; the antithetic pair gives $\tfrac12\operatorname{Var}Y(1+\rho)$, a gain iff $\rho<0$, guaranteed for monotone $f$. An even $f$ (a straddle) has $\rho=1$, which doubles the variance per unit of work.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Variance reduction) and Common pitfalls; Glasserman (GL) ch. 4

## assumptions

Q: A central finite-difference delta uses bump $h$ and common random numbers (the same normals at $\theta\pm h$). What do CRN and a Lipschitz payoff buy, and what happens for a digital?
- CRN removes the $O(h^2)$ bias for any payoff; for a digital the variance becomes $O(1/(nh^2))$
- With a Lipschitz payoff the variance is $O(1/n)$ for any small $h$; for a digital it is $O(1/(nh))$
- With a Lipschitz payoff the variance is $O(1/(nh))$; for a digital CRN gives $O(1/n)$ as well
- CRN halves the variance relative to independent draws whatever the payoff, at every bump size $h$ alike
<!-- YW5zOjE= -->
> With CRN the difference is taken path by path; for a Lipschitz payoff it is a bounded difference quotient, so $h$ can shrink freely. A digital jumps, so only paths near the strike contribute terms of size $1/h$, giving $O(1/(nh))$; independent draws give $O(1/(nh^2))$. CRN changes the variance, never the $O(h^2)$ bias.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Finite differences); Glasserman (GL) 7.1

Q: The Longstaff–Schwartz exercise rule is fitted by regression on one set of paths. What does pricing with that rule on an independent set of paths buy?
- An unbiased estimate of the true price, since fresh paths remove all regression error
- An upper bound, since a fitted rule exercises more often than the optimal one does
- A lower bound, since any fitted stopping rule is sub-optimal and fresh paths remove foresight
- A lower bound only for puts, since for calls the in-sample and fresh-path prices coincide
<!-- YW5zOjI= -->
> Any implementable stopping rule is at best optimal, so its value on independent paths is biased low. Re-using the regression paths lets the rule fit noise it has seen, adding an upward bias, so the in-sample price has no bias direction. Upper bounds come from duality (Haugh–Kogan, Andersen–Broadie), not from the primal rule.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Longstaff–Schwartz); Glasserman (GL) 8.6–8.7

## formal-results

Q: Under GBM, $S_T=S_0e^{(r-\frac12\sigma^2)T+\sigma\sqrt TZ}$. Which pathwise estimators for a call with strike $K$ are correct?
- $\Delta=e^{-rT}\mathbb 1_{\{S_T>K\}}$ and $\mathcal V=e^{-rT}\mathbb 1_{\{S_T>K\}}S_T\sqrt TZ$
- $\Delta=e^{-rT}\mathbb 1_{\{S_T>K\}}S_T/S_0$ and $\mathcal V=e^{-rT}\mathbb 1_{\{S_T>K\}}S_T(\sqrt TZ+\sigma T)$
- $\Delta=e^{-rT}(S_T-K)^+/S_0$ and $\mathcal V=e^{-rT}(S_T-K)^+(\sqrt TZ-\sigma T)$, payoff times path sensitivity
- $\Delta=e^{-rT}\mathbb 1_{\{S_T>K\}}S_T/S_0$ and $\mathcal V=e^{-rT}\mathbb 1_{\{S_T>K\}}S_T(\sqrt TZ-\sigma T)$
<!-- YW5zOjM= -->
> The chain rule gives $h'(S_T)\,\partial S_T/\partial\theta$ with $\partial S_T/\partial S_0=S_T/S_0$ and $\partial S_T/\partial\sigma=S_T(\sqrt TZ-\sigma T)$; the call's derivative is the indicator. Dropping $S_T/S_0$ forgets the chain rule; $+\sigma T$ has the Itô term's sign wrong; $(S_T-K)^+$ is the payoff, not its derivative.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Pathwise); Glasserman (GL) 7.2

Q: Under GBM, with $Z$ the normal that generated $S_T$ and a payoff $f$, which likelihood-ratio estimators are correct?
- $\Delta=e^{-rT}f(S_T)\dfrac{Z}{S_0\sigma T}$ and vega weight $\dfrac{Z^2-1}{\sigma}+Z\sqrt T$
- $\Delta=e^{-rT}f(S_T)\dfrac{Z}{S_0\sigma\sqrt T}$ and vega weight $\dfrac{Z^2-1}{\sigma}-Z\sqrt T$
- $\Delta=e^{-rT}f'(S_T)\dfrac{Z}{S_0\sigma\sqrt T}$ and vega weight $\dfrac{Z^2-1}{\sigma}-Z\sqrt T$
- $\Delta=e^{-rT}f(S_T)\dfrac{Z^2-1}{S_0\sigma\sqrt T}$ and vega weight $\dfrac{Z}{\sigma}-Z\sqrt T$
<!-- YW5zOjE= -->
> With $\zeta(x)=[\ln(x/S_0)-(r-\tfrac12\sigma^2)T]/(\sigma\sqrt T)=Z$, the score in $S_0$ is $\zeta/(S_0\sigma\sqrt T)$ and in $\sigma$ is $(\zeta^2-1)/\sigma-\zeta\sqrt T$. The LR estimator multiplies the payoff itself, never $f'$; $Z^2-1$ belongs to the vega and gamma weights, not to delta.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Likelihood ratio); Glasserman (GL) 7.3

## empirics

Q: Two estimators of the same Greek have variance per path $\sigma_1^2,\sigma_2^2$ and cost per path $c_1,c_2$, with biases $b_1,b_2$. How should they be compared?
- By RMSE at equal CPU time: $\sigma_i^2c_i$ if unbiased, else $b_i^2+$ variance
- By variance per path $\sigma_i^2$ alone, since cost differences vanish as $n\to\infty$
- By bias alone, since variance can always be removed by running more paths at the same cost
- By $\sigma_i^2/c_i$, since a costlier path carries more information per draw and deserves more weight
<!-- YW5zOjA= -->
> With budget $s$ the error is $\sigma\sqrt{c/s}$, so efficiency is $1/(\sigma^2c)$; for biased estimators (FD Greeks, discretisation) MSE $=$ bias$^2+$ variance, and only the variance falls with $n$. Pathwise and LR come almost free on the pricing paths, while FD needs extra revaluations, so variance per path alone misleads.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Estimator and error) and Common pitfalls; Glasserman (GL) 1.1.3

Q: A lab tabulates delta for a call and a digital by FD (with and without CRN), pathwise and LR, against closed forms. Which reading of the results is a correct test?
- A pathwise digital delta of $0$ with a tiny standard error passes, since its interval is the narrowest
- LR having the lowest variance on the call confirms it as the default estimator for smooth payoffs
- A pathwise digital delta of $0$ with a tiny standard error fails, since the closed form is positive
- FD without CRN improving as $h\to0$ confirms the $O(h^2)$ bias law for both the call and the digital
<!-- YW5zOjI= -->
> Each estimate is checked against the closed form within its confidence interval. The pathwise digital estimator converges confidently to the wrong number, zero, because the mass sits in the jump; the expected pattern is pathwise lowest variance on the call, LR highest variance, and FD without CRN blowing up as $h\to0$.
> Ref: rules/07_monte-carlo-greeks.md, Common pitfalls; Glasserman (GL) 7.1–7.3
