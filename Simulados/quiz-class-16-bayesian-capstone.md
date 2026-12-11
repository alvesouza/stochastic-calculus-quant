---
quiz: "Class 16 — Bayesian calibration and filtering: derivations"
tags:
  mcmc: "Metropolis–Hastings and Gibbs"
  pf: "Particle filters and PMMH"
  diag: "Diagnostics and posterior prediction"
---

## mcmc

Q: A Metropolis–Hastings chain targets $p(\theta\mid y)\propto p(y\mid\theta)\,p(\theta)$ with an asymmetric proposal $q(\theta'\mid\theta)$. From the current $\theta$, which acceptance probability for the proposal $\theta'$ satisfies detailed balance?
- $\alpha=\min\Big\{1,\frac{p(y\mid\theta')\,p(\theta')\,q(\theta'\mid\theta)}{p(y\mid\theta)\,p(\theta)\,q(\theta\mid\theta')}\Big\}$
- $\alpha=\min\Big\{1,\frac{p(y\mid\theta')\,q(\theta\mid\theta')}{p(y\mid\theta)\,q(\theta'\mid\theta)}\Big\}$, since the prior is absorbed by $q$
- $\alpha=\min\Big\{1,\frac{p(y\mid\theta')\,p(\theta')}{p(y\mid\theta)\,p(\theta)}\Big\}$, since $q$ cancels in the ratio
- $\alpha=\min\Big\{1,\frac{p(y\mid\theta')\,p(\theta')\,q(\theta\mid\theta')}{p(y\mid\theta)\,p(\theta)\,q(\theta'\mid\theta)}\Big\}$
<!-- YW5zOjM= -->
> With $K(\theta,\theta')=q(\theta'\mid\theta)\alpha(\theta,\theta')$, the last option gives $\pi(\theta)K(\theta,\theta')=\min\{\pi(\theta)q(\theta'\mid\theta),\pi(\theta')q(\theta\mid\theta')\}$, symmetric in $(\theta,\theta')$: detailed balance. The first option inverts the Hastings correction; dropping $q$ is valid only for symmetric proposals (random walk); dropping the prior targets the likelihood, not the posterior.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Metropolis–Hastings (Greenberg ch. 7; KPT 11.3)); Greenberg ch. 7 Simulation by MCMC Methods; Koop–Poirier–Tobias 11.3 Gibbs and MH
> Similar: rules/16_bayesian-capstone.md, Self-check question 1

Q: The prior is specified on $\kappa>0$ as $\pi_\kappa$, but the random-walk chain runs on $\phi=\ln\kappa$. Which log target in $\phi$ keeps the intended prior?
- $\ln\pi_\phi(\phi)=\ln\pi_\kappa(e^\phi)+\phi$ (plus the log-likelihood)
- $\ln\pi_\phi(\phi)=\ln\pi_\kappa(e^\phi)-\phi$ (plus the log-likelihood)
- $\ln\pi_\phi(\phi)=\ln\pi_\kappa(e^\phi)$ (plus the log-likelihood)
- $\ln\pi_\phi(\phi)=\ln\pi_\kappa(\phi)+e^\phi$ (plus the log-likelihood)
<!-- YW5zOjA= -->
> Change of variables: $\pi_\phi(\phi)=\pi_\kappa(e^\phi)\,|d\kappa/d\phi|=\pi_\kappa(e^\phi)e^\phi$, so the log adds $\phi=\ln\kappa$. Omitting the Jacobian silently changes the prior (towards small $\kappa$); subtracting it uses the inverse map's derivative. The same logic adds $\ln(1-\tanh^2\psi)$ for $\rho=\tanh\psi$.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Metropolis–Hastings: unconstrained scale and log-Jacobian); deck class-16, "Reparameterise, and remember the Jacobian"; Greenberg ch. 7 Simulation by MCMC Methods

Q: The Vasicek AR(1) form $y=X\beta+\epsilon$ ($y_t=r_{t+\Delta}$, $x_t=(1,r_t)^\top$, $\beta=(a,b)^\top$, $n$ observations, $\epsilon\sim N(0,s^2I)$) has prior $s^2\sim\text{IG}(\alpha_0,\delta_0)$. Which is the Gibbs full conditional of $s^2$?
- $s^2\mid\beta,y\sim\text{IG}\big(\alpha_0+n,\ \delta_0+\tfrac12(y-X\beta)^\top(y-X\beta)\big)$
- $s^2\mid\beta,y\sim\text{IG}\big(\alpha_0+\tfrac n2,\ \delta_0+\tfrac1{2s^2}(y-X\beta)^\top(y-X\beta)\big)$
- $s^2\mid\beta,y\sim\text{IG}\big(\alpha_0+\tfrac n2,\ \delta_0+\tfrac12(y-X\beta)^\top(y-X\beta)\big)$
- $s^2\mid\beta,y\sim\text{IG}\big(\alpha_0+\tfrac n2,\ \delta_0+\tfrac12(y-X\beta_0)^\top(y-X\beta_0)\big)$
<!-- YW5zOjI= -->
> The Gaussian likelihood is $\propto(s^2)^{-n/2}\exp\{-\frac{1}{2s^2}(y-X\beta)^\top(y-X\beta)\}$; times the IG kernel $(s^2)^{-\alpha_0-1}e^{-\delta_0/s^2}$ it adds $n/2$ to the shape and half the residual sum of squares to the scale. Adding $n$ double-counts the shape; the scale cannot contain $s^2$, the variable being drawn; residuals at the prior mean $\beta_0$ ignore the current $\beta$ draw.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Gibbs); deck class-16, "Gibbs sampling for a Vasicek AR(1)"; Greenberg ch. 7 Simulation by MCMC Methods; Koop–Poirier–Tobias 11.3
> Similar: rules/16_bayesian-capstone.md, Self-check question 2

Q: In the Vasicek AR(1) regression $y=X\beta+\epsilon$, $\epsilon\sim N(0,s^2I)$, the prior is $\beta\sim N(\beta_0,B_0)$. Given $s^2$, which posterior $\beta\mid s^2,y\sim N(\beta_1,B_1)$ is correct?
- $B_1=\big(B_0+s^2(X^\top X)^{-1}\big)$ and $\beta_1=B_1\big(B_0^{-1}\beta_0+X^\top y/s^2\big)$
- $B_1=\big(B_0^{-1}+X^\top X/s^2\big)^{-1}$ and $\beta_1=B_1\big(B_0^{-1}\beta_0+X^\top y/s^2\big)$
- $B_1=\big(B_0^{-1}+X^\top X/s^2\big)^{-1}$ and $\beta_1=B_1\big(\beta_0+X^\top y\big)/s^2$
- $B_1=\big(B_0^{-1}+s^2X^\top X\big)^{-1}$ and $\beta_1=B_1\big(B_0^{-1}\beta_0+s^2X^\top y\big)$
<!-- YW5zOjE= -->
> Completing the square in $\beta$: precisions add ($B_0^{-1}+X^\top X/s^2$), and the mean is the precision-weighted combination of prior mean and data. Adding covariances instead of precisions is the classic slip; multiplying by $s^2$ instead of dividing treats it as a precision; the third option drops the weights. Each draw maps to $\kappa=-\ln b/\Delta$, $\theta=a/(1-b)$, $\sigma^2=2\kappa s^2/(1-b^2)$.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Gibbs); deck class-16, "Gibbs sampling for a Vasicek AR(1)"; Greenberg ch. 7 Simulation by MCMC Methods; Koop–Poirier–Tobias 11.3
> Similar: rules/16_bayesian-capstone.md, Self-check question 2

## pf

Q: In the SV model $y_t=e^{h_t/2}\varepsilon_t$, $h_t=\mu+\phi(h_{t-1}-\mu)+\sigma_\eta\eta_t$, a bootstrap filter propagates $N$ particles $h_t^{(i)}$; $N(x;m,v)$ is the normal density with mean $m$ and variance $v$. Which weight and log-likelihood estimate are correct?
- $w_t^{(i)}=N\big(y_t;0,e^{h_t^{(i)}/2}\big)$ and $\ln\hat p=\sum_t\ln\big(\frac1N\sum_iw_t^{(i)}\big)$
- $w_t^{(i)}=N\big(y_t;0,e^{h_t^{(i)}}\big)$ and $\ln\hat p=\frac1N\sum_i\sum_t\ln w_t^{(i)}$
- $w_t^{(i)}=N\big(h_t^{(i)};\mu,\sigma_\eta^2\big)$ and $\ln\hat p=\sum_t\ln\big(\frac1N\sum_iw_t^{(i)}\big)$
- $w_t^{(i)}=N\big(y_t;0,e^{h_t^{(i)}}\big)$ and $\ln\hat p=\sum_t\ln\big(\frac1N\sum_iw_t^{(i)}\big)$
<!-- YW5zOjM= -->
> Given $h_t$, $y_t\sim N(0,e^{h_t})$: $e^{h_t/2}$ is the standard deviation, not the variance. Each likelihood increment $p(y_t\mid y_{1:t-1})$ is approximated by the *average* weight, and the log-likelihood sums the logs of those averages. Averaging log-weights computes something else (a lower, biased quantity); weighting by the state transition uses the proposal as if it were the observation density.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Stochastic volatility model and the bootstrap particle filter); deck class-16, "Bootstrap particle filter"; Greenberg ch. 10 (Time Series)

Q: A bootstrap particle filter returns a likelihood estimate $\hat p=\hat p(y_{1:T}\mid\theta)$ of the true $p=p(y_{1:T}\mid\theta)$. Which pair of statements holds?
- $\mathbb E[\ln\hat p]=\ln p$ and $\mathbb E[\hat p]\le p$, by Jensen applied to $\exp$
- $\mathbb E[\hat p]=p$ and $\mathbb E[\ln\hat p]\ge\ln p$, by Jensen applied to $\ln$
- $\mathbb E[\hat p]=p$ and $\mathbb E[\ln\hat p]\le\ln p$, by Jensen applied to $\ln$
- $\mathbb E[\hat p]=p\,e^{\frac12\operatorname{Var}(\ln\hat p)}$ and $\mathbb E[\ln\hat p]=\ln p$, by a lognormal fit
<!-- YW5zOjI= -->
> The product of average weights is unbiased for the likelihood (Del Moral). Since $\ln$ is concave, $\mathbb E[\ln\hat p]\le\ln\mathbb E[\hat p]=\ln p$: the log is biased downward, and the gap grows with $\operatorname{Var}(\ln\hat p)$. The reversed inequality gets the concavity backwards. Unbiasedness of $\hat p$, not of $\ln\hat p$, is what PMMH needs.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Stochastic volatility model and the bootstrap particle filter; PMMH)
> Similar: rules/16_bayesian-capstone.md, Self-check question 3

Q: Particle-marginal MH replaces the likelihood with an unbiased particle estimate $\hat L(\vartheta)$; the prior is $p(\vartheta)$ and the proposal $q(\vartheta'\mid\vartheta)$. Which implementation targets the exact posterior?
- $\alpha=\min\Big\{1,\frac{\hat L(\vartheta')p(\vartheta')q(\vartheta\mid\vartheta')}{\hat L(\vartheta)p(\vartheta)q(\vartheta'\mid\vartheta)}\Big\}$ with $\hat L(\vartheta)$ stored from when $\vartheta$ was accepted
- $\alpha=\min\Big\{1,\frac{\hat L(\vartheta')p(\vartheta')q(\vartheta\mid\vartheta')}{\hat L(\vartheta)p(\vartheta)q(\vartheta'\mid\vartheta)}\Big\}$ with $\hat L(\vartheta)$ re-estimated by a fresh filter each step
- $\alpha=\min\Big\{1,\frac{\hat L(\vartheta')p(\vartheta')}{\hat L(\vartheta)p(\vartheta)}\Big\}$ for any proposal $q$, symmetric or not, with $\hat L(\vartheta)$ stored from when $\vartheta$ was accepted
- $\alpha=\min\Big\{1,\frac{\ln\hat L(\vartheta')\,p(\vartheta')q(\vartheta\mid\vartheta')}{\ln\hat L(\vartheta)\,p(\vartheta)q(\vartheta'\mid\vartheta)}\Big\}$ with $\hat L(\vartheta)$ stored from when $\vartheta$ was accepted
<!-- YW5zOjA= -->
> The pseudo-marginal argument works on the extended space of $(\vartheta,\text{random numbers})$: the current state carries its own estimate, which must be kept. Re-estimating it each step changes the target and makes the chain look better mixed than it is. Dropping $q$ is valid only for symmetric proposals; putting $\ln\hat L$ in a ratio of densities is meaningless. Tune $N$ so that $\operatorname{Var}(\ln\hat L)\approx1$.
> Ref: rules/16_bayesian-capstone.md, Key concepts (PMMH (particle-marginal MH)) and Common pitfalls; deck class-16, "Particle-marginal Metropolis–Hastings (PMMH)"
> Similar: rules/16_bayesian-capstone.md, Self-check question 4

## diag

Q: With $m$ chains of length $n$ for a scalar $\psi$, within-chain variance $W=\frac1m\sum_js_j^2$ and between-chain variance $B=\frac n{m-1}\sum_j(\bar\psi_j-\bar\psi)^2$, which is the potential scale reduction factor?
- $\hat R=\sqrt{W/\widehat{\operatorname{Var}}^+}$ with $\widehat{\operatorname{Var}}^+=\frac{n-1}{n}W+\frac1nB$
- $\hat R=\sqrt{\widehat{\operatorname{Var}}^+/W}$ with $\widehat{\operatorname{Var}}^+=\frac{n-1}{n}W+\frac1nB$
- $\hat R=\sqrt{\widehat{\operatorname{Var}}^+/W}$ with $\widehat{\operatorname{Var}}^+=\frac{n-1}{n}B+\frac1nW$
- $\hat R=\widehat{\operatorname{Var}}^+/B$ with $\widehat{\operatorname{Var}}^+=\frac{n-1}{n}W+\frac1nB$
<!-- YW5zOjE= -->
> $\widehat{\operatorname{Var}}^+$ is a pooled estimate that overstates the posterior variance when chains have not mixed, while $W$ understates it; their ratio's square root exceeds 1 until the chains agree (target $\hat R<1.01$, computed on split chains). The inverted ratio is below 1 and hides the problem; swapping the weights of $W$ and $B$ puts almost all weight on between-chain spread.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Diagnostics); deck class-16, "Convergence diagnostics"; Greenberg ch. 6 Basics of Markov Chains
> Similar: rules/16_bayesian-capstone.md, Self-check question 6

Q: From $S$ post-warm-up draws with lag-$k$ autocorrelations $\rho_k$ and posterior standard deviation $\text{sd}$, which effective sample size and Monte Carlo standard error of the posterior mean are correct?
- $\text{ESS}=S\,(1+2\sum_{k\ge1}\rho_k)$ and $\text{MCSE}=\text{sd}/\sqrt{\text{ESS}}$
- $\text{ESS}=S/(1+2\sum_{k\ge1}\rho_k)$ and $\text{MCSE}=\text{sd}/\text{ESS}$
- $\text{ESS}=S/(1+\sum_{k\ge1}\rho_k)$ and $\text{MCSE}=\text{sd}/\sqrt{\text{ESS}}$
- $\text{ESS}=S/(1+2\sum_{k\ge1}\rho_k)$ and $\text{MCSE}=\text{sd}/\sqrt{\text{ESS}}$
<!-- YW5zOjM= -->
> The variance of a mean of autocorrelated draws is $\frac{\text{sd}^2}{S}(1+2\sum_k\rho_k)$ (the factor 2 counts both lags $\pm k$), so ESS is $S$ divided by that inflation and the MCSE is $\text{sd}/\sqrt{\text{ESS}}$. Multiplying would make positive autocorrelation *increase* information; dropping the square root confuses a standard error with a variance. A high ESS says nothing about identification: a wide posterior stays wide.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Diagnostics); Greenberg ch. 6 Basics of Markov Chains
> Similar: rules/16_bayesian-capstone.md, Self-check question 6

Q: Posterior draws $\theta^{(s)}\sim p(\theta\mid y)$ are available for a pricing model, and $\tilde y$ is a future quantity (a 1-year rate, an exotic price). Which posterior predictive and Monte Carlo approximation are correct?
- $p(\tilde y\mid y)=p(\tilde y\mid\hat\theta)$ at the posterior mean $\hat\theta$, then quantiles of the draws $\tilde y^{(s)}\sim p(\tilde y\mid\hat\theta)$
- $p(\tilde y\mid y)=\int p(\tilde y\mid\theta)\,p(\theta\mid y)\,d\theta$, one $\tilde y^{(s)}\sim p(\tilde y\mid\theta^{(s)})$ per posterior draw
- $p(\tilde y\mid y)=\int p(\tilde y\mid\theta)\,p(\theta)\,d\theta$, one $\tilde y^{(s)}\sim p(\tilde y\mid\theta^{(s)})$ per prior draw $\theta^{(s)}\sim p(\theta)$
- $p(\tilde y\mid y)=\int p(y\mid\theta)\,p(\theta\mid\tilde y)\,d\theta$, one $\tilde y^{(s)}$ drawn for each posterior draw $\theta^{(s)}$
<!-- YW5zOjE= -->
> The predictive integrates the sampling model over the posterior, and one draw of $\tilde y$ per $\theta^{(s)}$ samples it; the spread of $V(\theta^{(s)})$ is parameter (calibration) risk, not a bid–ask. Plugging in $\hat\theta$ discards that uncertainty; integrating against the prior gives the *prior* predictive, used for prior checks; the last option reverses the roles of data and prediction.
> Ref: rules/16_bayesian-capstone.md, Key concepts (Bayes; Posterior-predictive pricing); Greenberg ch. 5 Classical Simulation
> Similar: rules/16_bayesian-capstone.md, Self-check question 7
