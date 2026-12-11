---
quiz: "Class 07 — Monte Carlo Pricing and Simulation Greeks: derivations"
tags:
  mc-vr: "MC error and variance reduction"
  fd-pw: "Finite-difference and pathwise Greeks"
  lr-lsm: "Likelihood ratio and Longstaff–Schwartz"
---

## mc-vr

Q: A Monte Carlo price $\hat V_n=\frac1n\sum_iY_i$ uses $n$ i.i.d. paths with sample standard deviation $s_Y$. Which 95% CLT interval is correct, and how many paths halve its width?
- $\hat V_n\pm1.96\,s_Y/n$; halving the width needs $2n$ paths
- $\hat V_n\pm1.96\,s_Y^2/\sqrt n$; halving the width needs $4n$ paths
- $\hat V_n\pm1.96\,s_Y/\sqrt n$; halving the width needs $2n$ paths
- $\hat V_n\pm1.96\,s_Y/\sqrt n$; halving the width needs $4n$ paths
<!-- YW5zOjM= -->
> $\sqrt n(\hat V_n-V)\Rightarrow N(0,\sigma_Y^2)$, so the half-width is $1.96\,s_Y/\sqrt n$, and halving it needs four times the paths. The $2n$ answer assumes error falls like $1/n$, which is why variance reduction is worth more than brute force.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Estimator and error); Glasserman (GL) ch. 1

Q: A control variate replaces $Y$ by $Y-\beta(X-\mathbb EX)$, where $X$ has known mean and correlation $\rho_{XY}$ with $Y$. Minimising the variance in $\beta$ gives which $\beta^*$, and by what factor does the variance fall?
- $\beta^*=\mathrm{Cov}(Y,X)/\mathrm{Var}\,Y$; variance times $1-\rho_{XY}^2$
- $\beta^*=\mathrm{Cov}(Y,X)/\mathrm{Var}\,X$; variance times $1-\rho_{XY}^2$
- $\beta^*=\mathrm{Cov}(Y,X)/\mathrm{Var}\,X$; variance times $1-\rho_{XY}$
- $\beta^*=\mathrm{Cov}(Y,X)/\mathrm{Var}\,X$; variance times $(1-\rho_{XY})^2$
<!-- YW5zOjE= -->
> $\mathrm{Var}Y-2\beta\,\mathrm{Cov}(Y,X)+\beta^2\mathrm{Var}X$ is minimised at $\beta^*=\mathrm{Cov}/\mathrm{Var}X$, leaving $\mathrm{Var}Y(1-\rho^2)$. Dividing by $\mathrm{Var}\,Y$ gives the regression of $X$ on $Y$, the wrong direction; the factor is quadratic in $\rho$, so a control needs high $|\rho|$ to pay.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Variance reduction); Glasserman (GL) ch. 4

Q: To push paths into a deep out-of-the-money region you sample $Z\sim N(\mu,I)$ instead of $N(0,I)$. Which likelihood-ratio weight multiplies the payoff so that the estimator stays unbiased?
- $\exp\bigl(\mu^\top Z-\tfrac12\|\mu\|^2\bigr)$
- $\exp\bigl(-\mu^\top Z-\tfrac12\|\mu\|^2\bigr)$
- $\exp\bigl(-\mu^\top Z+\tfrac12\|\mu\|^2\bigr)$
- $\exp\bigl(-\mu^\top Z+\|\mu\|^2\bigr)$
<!-- YW5zOjI= -->
> The weight is the ratio of the original to the sampling density, $\varphi(Z)/\varphi(Z-\mu)=\exp(-\tfrac12\|Z\|^2+\tfrac12\|Z-\mu\|^2)=\exp(-\mu^\top Z+\tfrac12\|\mu\|^2)$. The first option is the inverse ratio, the density of $N(\mu,I)$ against $N(0,I)$, which would bias the estimator.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Variance reduction, importance sampling); Glasserman (GL) ch. 4

## fd-pw

Q: A central finite-difference delta with bump $h$ and $n$ paths is computed with independent draws at the two bumps, or with common random numbers (CRN). How does its variance scale for a call (Lipschitz) and a digital (discontinuous) payoff?
- independent $O(h^{-2}n^{-1})$; CRN call $O(n^{-1})$; CRN digital $O(h^{-1}n^{-1})$
- independent $O(h^{-1}n^{-1})$; CRN call $O(n^{-1})$; CRN digital $O(h^{-2}n^{-1})$
- independent $O(h^{-2}n^{-1})$; CRN call $O(h^{-1}n^{-1})$; CRN digital $O(n^{-1})$
- independent $O(h^{-2}n^{-1})$; CRN call $O(n^{-1})$; CRN digital $O(n^{-1})$
<!-- YW5zOjA= -->
> Independent draws give $\mathrm{Var}(\hat V^+-\hat V^-)=O(1/n)$ divided by $4h^2$. With CRN and a Lipschitz payoff the difference is $O(h)$ pathwise, cancelling the $h^{-2}$; for a digital it is nonzero (size 1) only on paths within $O(h)$ of the strike, giving $O(h)/h^2=O(h^{-1})$.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Finite differences); Glasserman (GL) 7.1

Q: Under GBM, $S_T=S_0e^{(r-q-\sigma^2/2)T+\sigma\sqrt TZ}$ with $Z$ standard normal. What is the pathwise delta estimator of a call with strike $K$ and payoff $e^{-rT}(S_T-K)^+$?
- $e^{-rT}\mathbb 1_{\{S_T>K\}}(S_T-K)/S_0$
- $e^{-rT}\mathbb 1_{\{S_T>K\}}S_T/S_0$
- $e^{-rT}\mathbb 1_{\{S_T>K\}}S_0/S_T$
- $e^{-rT}(S_T-K)^+Z/(S_0\sigma\sqrt T)$
<!-- YW5zOjE= -->
> Chain rule: $\partial_{S_0}(S_T-K)^+=\mathbb 1_{\{S_T>K\}}\,\partial S_T/\partial S_0$ and $\partial S_T/\partial S_0=S_T/S_0$. The last option is the likelihood-ratio estimator, which differentiates the density rather than the payoff; it is also unbiased but noisier.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Pathwise); Glasserman (GL) 7.2

Q: Under GBM, $S_T=S_0e^{(r-q-\sigma^2/2)T+\sigma\sqrt TZ}$ with $Z$ standard normal. What is the pathwise vega estimator of a call with strike $K$ and payoff $e^{-rT}(S_T-K)^+$?
- $e^{-rT}\mathbb 1_{\{S_T>K\}}S_T\sqrt TZ$
- $e^{-rT}\mathbb 1_{\{S_T>K\}}S_T(\sqrt TZ+\sigma T)$
- $e^{-rT}\mathbb 1_{\{S_T>K\}}S_T(\sqrt TZ-\tfrac12\sigma^2T)$
- $e^{-rT}\mathbb 1_{\{S_T>K\}}S_T(\sqrt TZ-\sigma T)$
<!-- YW5zOjM= -->
> $\partial S_T/\partial\sigma=S_T\,\partial_\sigma\bigl(-\tfrac12\sigma^2T+\sigma\sqrt TZ\bigr)=S_T(\sqrt TZ-\sigma T)$. Forgetting that the Itô drift $-\tfrac12\sigma^2T$ depends on $\sigma$ gives $S_T\sqrt TZ$; copying the drift term without differentiating it gives the $\tfrac12\sigma^2T$ option.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Pathwise); Glasserman (GL) 7.2

Q: A digital call pays $e^{-rT}\mathbb 1_{\{S_T>K\}}$ under GBM with spot $S_0$. What does the pathwise delta estimator return, and is it unbiased?
- estimator $\equiv0$, while $\partial_{S_0}\mathbb E[e^{-rT}\mathbb 1_{\{S_T>K\}}]>0$: biased
- estimator $e^{-rT}\mathbb 1_{\{S_T>K\}}S_T/S_0$: unbiased, as for the call
- estimator $\equiv0$, and $\partial_{S_0}\mathbb E[e^{-rT}\mathbb 1_{\{S_T>K\}}]=0$: unbiased
- estimator $e^{-rT}\mathbb 1_{\{S_T>K\}}/S_0$: unbiased but with high variance
<!-- YW5zOjA= -->
> The indicator is flat almost everywhere, so its pathwise derivative is 0 on every path, yet raising $S_0$ clearly raises $\mathbb P(S_T>K)$. Interchanging derivative and expectation needs a Lipschitz payoff, which a digital is not: the estimator looks perfectly precise and is wrong.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Pathwise, failure for discontinuous payoffs); Glasserman (GL) 7.2

## lr-lsm

Q: Under GBM, $\ln S_T\sim N\bigl(\ln S_0+(r-q-\tfrac12\sigma^2)T,\ \sigma^2T\bigr)$ and $Z$ is recovered from $S_T$. Differentiating the log-density in $S_0$ gives which likelihood-ratio delta for a payoff $f(S_T)$?
- $e^{-rT}f(S_T)\,Z/(S_0\sigma^2T)$
- $e^{-rT}f(S_T)\,Z\sigma\sqrt T/S_0$
- $e^{-rT}f(S_T)\,Z/(S_0\sigma\sqrt T)$
- $e^{-rT}f'(S_T)\,Z/(S_0\sigma\sqrt T)$
<!-- YW5zOjI= -->
> $\partial_{S_0}\ln g=\frac{\ln S_T-m}{\sigma^2T}\cdot\frac{1}{S_0}=\frac{\sigma\sqrt TZ}{\sigma^2T\,S_0}=\frac{Z}{S_0\sigma\sqrt T}$. Stopping at $(\ln S_T-m)/(\sigma^2T)$ and writing $Z$ for the numerator gives the $\sigma^2T$ version; using $f'$ mixes LR with the pathwise method.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Likelihood ratio); Glasserman (GL) 7.3

Q: Under GBM with $Z$ recovered from $S_T$, the likelihood-ratio vega of a payoff $f(S_T)$ is $e^{-rT}f(S_T)$ times the score $\partial_\sigma\ln g_\sigma(S_T)$. What is that score?
- $(Z^2-1)/\sigma$
- $(Z^2-1)/\sigma-Z\sqrt T$
- $(Z^2-1)/\sigma+Z\sqrt T$
- $Z^2/\sigma-Z\sqrt T$
<!-- YW5zOjE= -->
> $\partial_\sigma$ of $-\ln\sigma-(\ln S_T-m(\sigma))^2/(2\sigma^2T)$, with $m$ containing $-\tfrac12\sigma^2T$, gives $-1/\sigma+Z^2/\sigma-Z\sqrt T$. Dropping the mean's dependence on $\sigma$ gives $(Z^2-1)/\sigma$; dropping the $-\ln\sigma$ normalisation gives $Z^2/\sigma$, whose expectation is not zero.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Likelihood ratio); Glasserman (GL) 7.3

Q: Longstaff–Schwartz fits a continuation value by regression and exercises where intrinsic value exceeds it. With $V$ the true American price, how is the estimate $\hat V$ biased when priced on independent paths and when priced in-sample?
- independent paths: $\mathbb E\hat V\ge V$ from foresight; in-sample: $\mathbb E\hat V\le V$ from the rule
- independent paths: $\mathbb E\hat V=V$ exactly; in-sample: $\mathbb E\hat V\ge V$ from foresight
- independent paths: $\mathbb E\hat V\le V$ from the rule; in-sample: also $\mathbb E\hat V\le V$ only
- independent paths: $\mathbb E\hat V\le V$ from the rule; in-sample: upward bias from foresight
<!-- YW5zOjM= -->
> Any stopping rule applied to fresh paths is feasible but sub-optimal, so its value is a lower bound. Re-using the regression paths lets the rule fit their noise, which adds an upward foresight bias; the two can partly offset, which is why the direction must be stated.
> Ref: rules/07_monte-carlo-greeks.md, Key concepts (Longstaff–Schwartz); Glasserman (GL) 8.6
