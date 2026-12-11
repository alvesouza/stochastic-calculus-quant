---
quiz: "Class 15 — Local volatility, stochastic volatility and jumps: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: Under $\mathbb Q$, $dS_t/S_t=(r-q)\,dt+\sigma(S_t,t)\,dW_t$ with rate $r$ and dividend yield $q$, and call prices $C(K,T)$ are known for every strike $K$ and expiry $T$. Which local-variance formula, and which two ingredients produce it, are correct?
- $\sigma^2(K,T)=\frac{\partial_TC+(r-q)K\partial_KC+qC}{\frac12K^2\partial_{KK}C}$, from Itô's lemma on $C(S,t)$ and a delta-hedged, self-financing call position
- $\sigma^2(K,T)=\frac{\partial_TC-(r-q)K\partial_KC-qC}{\frac12K^2\partial_{KK}C}$, from $\partial_{KK}C$ giving the density of $S_T$ and the forward Kolmogorov equation
- $\sigma^2(K,T)=\frac{\partial_TC+(r-q)K\partial_KC+qC}{\frac12K^2\partial_{KK}C}$, from $\partial_{KK}C$ giving the density of $S_T$ and the forward Kolmogorov equation
- $\sigma^2(K,T)=\frac{\partial_TC+(r-q)K\partial_KC+qC}{\frac12K^2\partial_KC}$, from $\partial_KC$ giving the density of $S_T$ and the forward Kolmogorov equation
<!-- YW5zOjI= -->
> Dupire's formula combines Breeden–Litzenberger ($\partial_{KK}C$ is the risk-neutral density at $K$, up to discounting) with the Fokker–Planck equation for that density; integrating by parts twice in the $r=q=0$ case gives $\partial_TC=\frac12\sigma^2K^2\partial_{KK}C$, and rates and dividends add $+(r-q)K\partial_KC+qC$. Itô plus hedging gives the backward BS PDE in $(S,t)$, not an equation in $(K,T)$; $\partial_KC$ is minus a tail probability, not the density; the signs of the carry terms are positive. It needs calls for all $K,T$, which is why a smooth surface is fitted first.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Dupire (Gatheral Ch. 1; Bergomi Ch. 2)); deck class-15, "Dupire's formula: derivation ($r=q=0$)"; Gatheral ch. 1; Bergomi ch. 2

Q: Under $\mathbb Q$ with $q=0$, $dS_t/S_{t-}=(r-\lambda k)\,dt+\sigma\,dW_t+(J-1)\,dN_t$, where $N$ is Poisson with intensity $\lambda$, $\ln J\sim N(\mu_J,\delta^2)$ i.i.d. and $k=\mathbb E[J-1]$; let $\lambda'=\lambda(1+k)$, $\sigma_n^2=\sigma^2+n\delta^2/T$ and $r_n=r-\lambda k+n\ln(1+k)/T$. Which statement about the drift and the call price is correct?
- $-\lambda k$ makes $e^{-rt}S_t$ a martingale; then $C=\sum_n\frac{e^{-\lambda'T}(\lambda'T)^n}{n!}C_{BS}(\sigma_n,r_n)$, a Poisson mixture of BS prices
- $-\lambda k$ makes $e^{-rt}S_t$ a martingale; then $C=\sum_n\frac{e^{-\lambda T}(\lambda T)^n}{n!}C_{BS}(\sigma_n,r)$, a Poisson mixture of BS prices
- $-\lambda k$ is a jump risk premium removed under $\mathbb Q$; then $C=\sum_n\frac{e^{-\lambda'T}(\lambda'T)^n}{n!}C_{BS}(\sigma_n,r_n)$, a BS mixture
- $-\lambda k$ makes $e^{-rt}S_t$ a martingale; then $C=C_{BS}(\bar\sigma,r)$ with one $\bar\sigma^2=\sigma^2+\lambda\delta^2$, since jumps only add variance
<!-- YW5zOjA= -->
> Jumps add $\lambda k\,dt$ to the expected return, so the compensator $-\lambda k$ is what makes the discounted price a $\mathbb Q$-martingale; without it put–call parity with the forward fails. Conditioning on $N_T=n$ makes $\ln S_T$ normal with variance $\sigma^2T+n\delta^2$, giving the conditional price $e^{-\lambda kT}(1+k)^nC_{BS}(\sigma_n,r_n)$; weighting by Poisson probabilities and absorbing $(1+k)^n$ gives intensity $\lambda'$. Using $\lambda$ and $r$ drops that adjustment, and a single averaged variance replaces a mixture by one lognormal.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Jumps (Gatheral Ch. 5; S-II Ch. 11)); Common pitfalls; deck class-15, "Merton jump-diffusion"; Shreve II ch. 11; Gatheral ch. 5

## formal-setup

Q: A stochastic-volatility model under $\mathbb Q$ has spot $S_t$, rate $r$, dividend yield $q$, variance $v_t$ with reversion speed $\kappa$, long-run variance $\theta$ and vol of vol $\xi$, and Brownian motions $W^1,W^2$ with correlation $\rho$. Which is the Heston specification?
- $dS_t=(r-q)S_t\,dt+v_tS_t\,dW^1_t$, $dv_t=\kappa(\theta-v_t)\,dt+\xi\sqrt{v_t}\,dW^2_t$, $d\langle W^1,W^2\rangle_t=\rho\,dt$
- $dS_t=(r-q)S_t\,dt+\sqrt{v_t}S_t\,dW^1_t$, $dv_t=\kappa(\theta-v_t)\,dt+\xi v_t\,dW^2_t$, $d\langle W^1,W^2\rangle_t=\rho\,dt$
- $dS_t=(r-q)S_t\,dt+\sqrt{v_t}S_t\,dW^1_t$, $dv_t=\kappa(\theta-v_t)\,dt+\xi\sqrt{v_t}\,dW^2_t$, $d\langle W^1,W^2\rangle_t=\rho\sqrt{v_t}\,dt$
- $dS_t=(r-q)S_t\,dt+\sqrt{v_t}S_t\,dW^1_t$, $dv_t=\kappa(\theta-v_t)\,dt+\xi\sqrt{v_t}\,dW^2_t$, $d\langle W^1,W^2\rangle_t=\rho\,dt$
<!-- YW5zOjM= -->
> In Heston $v_t$ is the instantaneous variance, so the spot's volatility is $\sqrt{v_t}$, and $v$ is a CIR process with square-root diffusion $\xi\sqrt{v_t}$; the two Brownian motions have constant correlation $\rho$, which generates the skew. Volatility $v_t$ instead of $\sqrt{v_t}$ confuses variance with volatility; $\xi v_t$ makes $v$ lognormal, not the CIR variance of Heston; a correlation scaled by $\sqrt{v_t}$ is not a correlation between Brownian motions.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Heston (Gatheral Ch. 2; Bergomi Ch. 6)); deck class-15, "Heston: the model"; Gatheral ch. 2; Bergomi ch. 6

Q: A variance swap with maturity $T$ pays $\frac1T\int_0^Tv_t\,dt-K_{\text{var}}$, where $v_t$ is the instantaneous variance of $S$; $F$ is the forward, $P(K)$ and $C(K)$ are put and call prices at strike $K$ and $r$ is the rate. Which fair strike, and which hypothesis on $S$, are correct?
- $K_{\text{var}}=\frac{2e^{rT}}T\bigl[\int_0^F\frac{P(K)}{K}dK+\int_F^\infty\frac{C(K)}{K}dK\bigr]$, for any dynamics of $S$, jumps included
- $K_{\text{var}}=\frac{2e^{rT}}T\bigl[\int_0^F\frac{P(K)}{K^2}dK+\int_F^\infty\frac{C(K)}{K^2}dK\bigr]$, for a continuous diffusion, no jumps
- $K_{\text{var}}=\frac{2e^{rT}}T\bigl[\int_0^F\frac{P(K)}{K^2}dK+\int_F^\infty\frac{C(K)}{K^2}dK\bigr]$, for any dynamics of $S$, jumps included
- $K_{\text{var}}=\frac{2e^{rT}}T\bigl[\int_0^F\frac{C(K)}{K^2}dK+\int_F^\infty\frac{P(K)}{K^2}dK\bigr]$, for a continuous diffusion, no jumps
<!-- YW5zOjE= -->
> For a continuous diffusion, Itô on $\ln S$ gives $\mathbb E[\int_0^Tv_t\,dt]=-2\,\mathbb E[\ln(S_T/F_T)]$, and the log-contract is replicated by a $1/K^2$-weighted strip of out-of-the-money options: puts below $F$, calls above. With jumps the log-contract replication picks up a jump correction, so the strip no longer equals expected realised variance. $1/K$ weights replicate a different payoff; swapping puts and calls uses in-the-money options.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Variance swaps (Gatheral Ch. 11; Bergomi Ch. 5)); deck class-15, "Heston: the model"; Gatheral ch. 11; Bergomi ch. 5

## conditions

Q: Local variance in total implied variance $w(y,T)=\sigma_{\text{imp}}^2T$, with $y=\ln(K/F_T)$, is $\sigma^2_{\text{loc}}=\partial_Tw/D$ where $D=1-\frac yw\partial_yw+\frac14(-\frac14-\frac1w+\frac{y^2}{w^2})(\partial_yw)^2+\frac12\partial_{yy}w$. Which no-arbitrage conditions make $\sigma^2_{\text{loc}}$ a valid variance?
- $\partial_Tw\ge0$ (no calendar arbitrage) and $D>0$ (no butterfly arbitrage, a positive density of $S_T$)
- $\partial_Tw\ge0$ (no butterfly arbitrage) and $D>0$ (no calendar arbitrage, call prices increasing in $T$)
- $\partial_T\sigma_{\text{imp}}\ge0$ (no calendar arbitrage) and $D>0$ (no butterfly arbitrage, a positive density)
- $\partial_Tw\ge0$ (no calendar arbitrage) and $\partial_{yy}w>0$ (no butterfly arbitrage, a convex smile in $y$)
<!-- YW5zOjA= -->
> The numerator is non-negative exactly when total implied variance does not decrease with maturity (no calendar arbitrage), and the denominator is positive exactly when the implied density is positive (no butterfly arbitrage). Implied volatility itself may fall with $T$ while $w=\sigma_{\text{imp}}^2T$ rises; convexity of $w$ in $y$ alone is not the butterfly condition, which involves the full $D$. Raw quotes violate these locally, hence a smooth arbitrage-free parametrisation (SVI) before differentiating.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Dupire (Gatheral Ch. 1; Bergomi Ch. 2)); Common pitfalls; deck class-15, "Dupire in implied-variance form (Gatheral)"; Gatheral ch. 1

Q: Let $x_T=\ln S_T$ under $\mathbb Q$ have characteristic function $\varphi(u)=\mathbb E[e^{iux_T}]$, with rate $r$ and dividend yield $q$; a call is $S_0e^{-qT}P_1-Ke^{-rT}P_2$ with $P_2=\frac12+\frac1\pi\int_0^\infty\operatorname{Re}\frac{e^{-iu\ln K}\varphi(u)}{iu}du$. Which statement about $\varphi(-i)$ and $P_1$ is correct?
- $\varphi(-i)=1$ in any model, so $P_1$ uses $\varphi(u-i)$ unnormalised, and $P_1$ is the exercise probability under $\mathbb Q$ itself
- $\varphi(-i)=S_0e^{(r-q)T}$ by the martingale condition; $P_1$ uses $\varphi(u+i)/\varphi(i)$ and is the exercise probability under $\mathbb Q$
- $\varphi(-i)=S_0e^{rT}$ by the martingale condition; $P_1$ uses $\varphi(u-i)/\varphi(-i)$, the exercise probability under the stock measure
- $\varphi(-i)=S_0e^{(r-q)T}$ by the martingale condition; $P_1$ uses $\varphi(u-i)/\varphi(-i)$, the exercise probability under the stock measure
<!-- YW5zOjM= -->
> $\varphi(-i)=\mathbb E[e^{x_T}]=\mathbb E[S_T]$, which the martingale condition for $e^{-(r-q)t}S_t$ fixes at $S_0e^{(r-q)T}$. Dividing $e^{x}$ by its mean is the change to the stock measure, whose characteristic function is $\varphi(u-i)/\varphi(-i)$, so $P_1$ is the exercise probability with the stock as numeraire. $\varphi(-i)=1$ would mean $\mathbb E[S_T]=1$; dropping $q$ breaks the forward; $\varphi(u+i)$ shifts the wrong way.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Heston; Fourier pricing); deck class-15, "Heston characteristic function and Fourier pricing"; Gatheral ch. 2; Hilpisch "Fourier-Based Option Pricing"

## assumptions

Q: Local volatility takes $\sigma=\sigma(S,t)$, a deterministic function, in $dS_t/S_t=(r-q)\,dt+\sigma(S_t,t)\,dW_t$, with rate $r$ and dividend yield $q$. What does this assumption buy, and where does it fail?
- It buys realistic smile dynamics, since the smile moves with spot; it fails to fit short-dated skews, which need jumps added on top
- It buys an exact fit to any arbitrage-free vanilla surface; it fails on dynamics, as its forward smile flattens and moves the wrong way
- It buys an exact fit to any arbitrage-free vanilla surface; it fails only numerically, as its path-dependent prices agree with SV ones
- It buys a closed-form characteristic function and Fourier prices; it fails on dynamics, as its forward smile flattens the wrong way
<!-- YW5zOjE= -->
> With one deterministic function of $(S,t)$ Dupire inverts any arbitrage-free surface exactly, so vanillas are matched by construction. Vanillas see only marginals; the dynamics are where LV fails: when spot falls the smile shifts the wrong way relative to the market (Hagan et al.), so LV hedges are biased, and its forward smile flattens. LV and SV fitted to the same vanillas give different barrier prices, a model-risk gap, not a numerical one; LV has no closed-form characteristic function in general.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Dupire; Smile dynamics); deck class-15, "Motivation: what a single $\sigma$ misses", "Smile shapes and smile dynamics"; Bergomi ch. 2, ch. 8

Q: A diffusive stochastic-volatility model (Heston) is extended with Merton jumps (Bates): log-jump sizes $\ln J\sim N(\mu_J,\delta^2)$ arrive at Poisson intensity $\lambda$, on top of a diffusive volatility $\sigma$. What does adding jumps buy, and what estimation problem comes with it?
- Jumps buy a steeper long-dated skew, which SV leaves flat; the cost is that the characteristic function loses its closed form entirely
- Jumps buy a model-free variance swap strike, which SV lacks; the cost is that $\lambda$, $\mu_J$, $\delta$ trade off with $\sigma$ in calibration
- Jumps buy a steep short-dated skew, which diffusive SV cannot produce; the cost is that $\lambda$, $\mu_J$, $\delta$ trade off with $\sigma$
- Jumps buy a steep short-dated skew, which diffusive SV cannot produce; the cost is that Feller now fails, so $v$ needs truncation
<!-- YW5zOjI= -->
> Diffusive SV gives a finite short-dated skew, too flat for the market; jumps produce the steep one-week skew. The price is identification: jump intensity, mean and size volatility trade off against the diffusive volatility, so fix one or fit several maturities. Bates keeps a closed-form characteristic function (Heston's times a jump factor); jumps break, rather than create, the model-free variance-swap replication; Feller concerns $v$ and is unaffected.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Jumps (Gatheral Ch. 5; S-II Ch. 11)); deck class-15, "Smile shapes and smile dynamics", "Pitfalls"; Gatheral ch. 5

## formal-results

Q: Under Heston, $dv_t=\kappa(\theta-v_t)\,dt+\xi\sqrt{v_t}\,dW^2_t$ with initial variance $v_0$, spot correlation $\rho$, reversion speed $\kappa$, long-run variance $\theta$ and vol of vol $\xi$. Which fair strike of a continuously monitored variance swap paying $\frac1T\int_0^Tv_t\,dt-K_{\text{var}}$ is correct, and what does it depend on?
- $K_{\text{var}}=\theta+(v_0-\theta)e^{-\kappa T}$, the expected variance at maturity $T$ alone; it does not depend on $\xi$ or on $\rho$
- $K_{\text{var}}=\theta+(v_0-\theta)\frac{1-e^{-\kappa T}}{\kappa T}$, the time-averaged expected variance; it depends on $\xi$ via convexity
- $K_{\text{var}}=v_0+(\theta-v_0)\frac{1-e^{-\kappa T}}{\kappa T}$, the time-averaged expected variance; it does not depend on $\xi$ or $\rho$
- $K_{\text{var}}=\theta+(v_0-\theta)\frac{1-e^{-\kappa T}}{\kappa T}$, the time-averaged expected variance; it does not depend on $\xi$ or $\rho$
<!-- YW5zOjM= -->
> The strike is $\frac1T\int_0^T\mathbb E[v_t]\,dt$ with $\mathbb E[v_t]=\theta+(v_0-\theta)e^{-\kappa t}$, a linear mean-reverting expectation in which the noise term has zero mean; integrating gives $\theta+(v_0-\theta)\frac{1-e^{-\kappa T}}{\kappa T}$, which tends to $v_0$ as $T\to0$ and to $\theta$ as $T\to\infty$. The variance swap is linear in $v$, so $\xi$ and $\rho$ do not enter. The terminal expectation is not the average; swapping $v_0$ and $\theta$ gives $\theta$ at $T\to0$.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Variance swaps: Heston strike); deck class-15, "Heston: the model"; Gatheral ch. 11; Bergomi ch. 5

Q: Let $w(y,T)=\sigma_{\text{imp}}^2(y,T)\,T$ be total implied variance at log-moneyness $y=\ln(K/F_T)$, and $\sigma_{\text{loc}}$ the Dupire local volatility obtained from it. Which pair of statements is correct?
- If $\partial_yw=0$ (a flat smile), $\sigma^2_{\text{loc}}=\partial_Tw$, the forward variance; at short maturity the local-vol skew is about twice the implied skew
- If $\partial_yw=0$ (a flat smile), $\sigma^2_{\text{loc}}=w/T$, the implied variance; at short maturity the local-vol skew is about twice the implied skew
- If $\partial_yw=0$ (a flat smile), $\sigma^2_{\text{loc}}=\partial_Tw$, the forward variance; at short maturity the local-vol skew is about half the implied skew
- If $\partial_yw=0$ (a flat smile), $\sigma^2_{\text{loc}}=\partial_Tw$, the forward variance; at short maturity the two skews coincide, as both are local measures
<!-- YW5zOjA= -->
> With $\partial_yw=0$ the denominator is 1 and local variance is $\partial_Tw$, the forward variance between maturities, not the average $w/T$ (they coincide only for a flat term structure). At short maturity the course's rule of thumb (Bergomi ch. 2) is that the implied ATM skew is about half the local-vol skew, i.e. the local skew is twice the implied one, so the two do not coincide.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Dupire: Bergomi Ch. 2 skew rule); deck class-15, "Dupire in implied-variance form (Gatheral)"; Gatheral ch. 1; Bergomi ch. 2

## empirics

Q: Heston is calibrated to one option-chain snapshot with quotes at $(K_i,T_i)$, model parameters $\vartheta=(v_0,\kappa,\theta,\xi,\rho)$ and market implied vols $\sigma_{\text{mkt},i}$. Which calibration setup matches the course?
- Minimise unweighted squared price errors with one local optimiser from a single start; impose Feller $2\kappa\theta\ge\xi^2$; report RMSE in price units
- Minimise squared vol errors with one local optimiser from one start, since the objective is convex; impose Feller; report RMSE in vol points
- Minimise squared vol errors (or price errors weighted by $1/\text{vega}^2$) with multi-start search; accept Feller violations; report RMSE in vol points
- Minimise squared vol errors (or price errors weighted by $\text{vega}^2$) with multi-start search; accept Feller violations; report RMSE in vol points
<!-- YW5zOjI= -->
> A price error divided by vega is approximately a vol error, so vol errors and $1/\text{vega}^2$-weighted price errors are nearly the same objective; unweighted prices let long-dated and in-the-money options dominate, and weighting by $\text{vega}^2$ makes it worse. The Heston objective is non-convex with flat directions ($\kappa$ against $\xi$), so a global or multi-start search precedes the local step. Market fits often violate Feller; the course accepts that and simulates $v$ carefully. Fit is reported in vol points.
> Ref: rules/15_local-stoch-vol-jumps.md, Common pitfalls; deck class-15, "Calibration and model risk"; Hilpisch "Model Calibration"

Q: A lab prices vanillas in Heston by Fourier inversion and by full-truncation Monte Carlo, then prices a down-and-out call under Dupire local volatility and under Heston, where $v_0$ is the initial and $\theta$ the long-run variance and $\xi$ the vol of vol. Which validation and reporting protocol matches the course?
- Fourier and MC agree exactly; $\xi\to0$ with $v_0=\theta$ gives BS with $\sigma=\theta$; the barrier gap is a numerical error to be driven to zero
- Fourier and MC agree within 2 SE; $\xi\to0$ with $v_0=\theta$ gives BS with $\sigma=\sqrt\theta$; once both fit the vanillas, the gap is model risk
- Fourier and MC agree within 2 SE; $\xi\to0$ with $v_0=\theta$ gives BS with $\sigma=\sqrt\theta$; the barrier gap is reported without checking vanillas
- Fourier and MC agree within 2 SE; $\xi\to0$ with $v_0=\theta$ gives BS with $\sigma=\sqrt\theta$; once both reprice the vanillas, the gap is time-step bias
<!-- YW5zOjE= -->
> Monte Carlo has statistical error, so the acceptance band is 2 standard errors across strikes and maturities. Without vol of vol and with $v_0=\theta$ the variance stays at $\theta$, so Heston collapses to Black–Scholes with volatility $\sqrt\theta$. The barrier comparison is meaningful only after both models reprice the same vanillas; the remaining gap is a model-risk number (quote with a reserve), not a numerical or discretisation error.
> Ref: rules/15_local-stoch-vol-jumps.md, Code patterns (BS limit check); Common pitfalls; deck class-15, "Simulating Heston: full-truncation Euler", "Calibration and model risk", "Lab brief"; Bergomi ch. 12
