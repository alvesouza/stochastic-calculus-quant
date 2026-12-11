---
quiz: "Class 15 — Local volatility, stochastic volatility and jumps: derivations"
tags:
  dupire: "Dupire local volatility and smile dynamics"
  heston: "Heston: simulation and variance swaps"
  jumps: "Merton and Bates jumps"
---

## dupire

Q: Let $dS_t/S_t=(r-q)\,dt+\sigma(S_t,t)\,dW_t$ and let call prices $C(K,T)$ be known for all strikes $K$ and expiries $T$. Which is Dupire's local variance?
- $\sigma^2(K,T)=\frac{\partial_TC-(r-q)K\,\partial_KC+qC}{\tfrac12K^2\,\partial_{KK}C}$
- $\sigma^2(K,T)=\frac{\partial_TC+(r-q)K\,\partial_KC-qC}{\tfrac12K^2\,\partial_{KK}C}$
- $\sigma^2(K,T)=\frac{\partial_TC+(r-q)K\,\partial_KC+qC}{\tfrac12K^2\,\partial_{KK}C}$
- $\sigma^2(K,T)=\frac{\partial_TC+(r-q)K\,\partial_KC+qC}{K^2\,\partial_{KK}C}$
<!-- YW5zOjI= -->
> The forward PDE for $C$ is $\partial_TC=\frac12\sigma^2K^2\partial_{KK}C-(r-q)K\partial_KC-qC$; solving for $\sigma^2$ moves both terms to the numerator with plus signs. The sign errors come from moving one term without flipping it; the missing $\frac12$ in the denominator doubles the local variance. With $r=q=0$ it reduces to $2\partial_TC/(K^2\partial_{KK}C)$.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Dupire (Gatheral ch. 1; Bergomi ch. 2)); Gatheral ch. 1–3; Bergomi ch. 2 (Local volatility)
> Similar: rules/15_local-stoch-vol-jumps.md, Self-check question 1

Q: With $r=q=0$, let $\phi_T(K)$ be the risk-neutral density of $S_T$ and $C(K,T)=\mathbb E[(S_T-K)^+]$. Dupire's derivation combines the forward Kolmogorov equation with a Breeden–Litzenberger identity. Which identity and which result are correct?
- $\sigma^2(K,T)=\frac{\partial_TC}{K^2\,\partial_{KK}C}$, using $\partial_{KK}C=\phi_T(K)$
- $\sigma^2(K,T)=\frac{2\,\partial_TC}{K^2\,\partial_{KK}C}$, using $\partial_{KK}C=\phi_T(K)$
- $\sigma^2(K,T)=\frac{2\,\partial_TC}{K^2\,\partial_{KK}C}$, using $\partial_{K}C=-\phi_T(K)$
- $\sigma^2(K,T)=\frac{2\,\partial_TC}{K\,\partial_{KK}C}$, using $\partial_{KK}C=\phi_T(K)$
<!-- YW5zOjE= -->
> Differentiating $C=\int(s-K)^+\phi_T(s)ds$ twice in $K$ gives $\partial_KC=-\mathbb Q(S_T>K)$ and $\partial_{KK}C=\phi_T(K)$. Integrating the Fokker–Planck equation twice against the payoff yields $\partial_TC=\frac12\sigma^2K^2\partial_{KK}C$, hence $\sigma^2=2\partial_TC/(K^2\partial_{KK}C)$. $-\partial_KC$ is a probability, not the density; $K$ instead of $K^2$ forgets that the diffusion term is $\sigma^2S^2$.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Dupire); deck class-15, "Dupire's formula: derivation ($r=q=0$)"; Gatheral ch. 1–3
> Similar: rules/15_local-stoch-vol-jumps.md, Self-check question 1

Q: Under sticky delta the implied vol depends only on moneyness, $\sigma=f(K/S)$, and an option has Black–Scholes delta $\Delta_{BS}$ and vega $\mathcal V$. Which total delta follows?
- $\Delta=\Delta_{BS}+\mathcal V\,\frac{K}{S}\,\partial_K\sigma$
- $\Delta=\Delta_{BS}$, since $\partial_S\sigma=0$ when $K$ is held fixed
- $\Delta=\Delta_{BS}-\mathcal V\,\frac{S}{K}\,\partial_K\sigma$
- $\Delta=\Delta_{BS}-\mathcal V\,\frac{K}{S}\,\partial_K\sigma$
<!-- YW5zOjM= -->
> $\Delta=\Delta_{BS}+\mathcal V\,\partial_S\sigma$, and with $\sigma=f(K/S)$, $\partial_S\sigma=-\frac{K}{S^2}f'=-\frac KS\partial_K\sigma$. The plus sign forgets that raising $S$ lowers $K/S$. $\Delta=\Delta_{BS}$ is the sticky-strike rule, which is exactly what sticky delta replaces. In a negatively skewed market ($\partial_K\sigma<0$) the correction is positive.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Smile dynamics); Bergomi ch. 4–8 (smile of SV models)
> Similar: rules/15_local-stoch-vol-jumps.md, Self-check question 6

Q: A local-stochastic volatility model sets $\sigma(S,t)=L(S,t)\sqrt{v_t}$ and must reprice the same vanillas as the local-vol model with $\sigma_{\text{loc}}(K,T)$. Which leverage function does that?
- $L^2(K,T)=\sigma^2_{\text{loc}}(K,T)\,/\,\mathbb E[v_T\mid S_T=K]$
- $L^2(K,T)=\sigma^2_{\text{loc}}(K,T)\,/\,\mathbb E[v_T\mid S_0]$
- $L^2(K,T)=\sigma^2_{\text{loc}}(K,T)\cdot\mathbb E[v_T\mid S_T=K]$
- $L^2(K,T)=\mathbb E[v_T\mid S_T=K]\,/\,\sigma^2_{\text{loc}}(K,T)$
<!-- YW5zOjA= -->
> Vanillas pin down the marginals of $S_T$, which depend only on the conditional variance $\mathbb E[L^2v_T\mid S_T=K]=L^2(K,T)\mathbb E[v_T\mid S_T=K]$; setting it equal to $\sigma^2_{\text{loc}}$ gives the first option. Conditioning only on today's $S_0$ (an unconditional $\mathbb E[v_T]$) ignores the spot–vol correlation that makes $v$ depend on where $S$ is; the conditional expectation is what particle or PDE methods estimate.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Smile dynamics: LSV); Bergomi ch. 12 (local-stochastic volatility)

## heston

Q: Heston variance $dv=\kappa(\theta-v)\,dt+\xi\sqrt v\,dW^2$ is simulated by full-truncation Euler with $v^+=\max(v,0)$ and $\Delta W^2=\sqrt\Delta(\rho Z_1+\sqrt{1-\rho^2}Z_2)$. Which update is the full-truncation scheme?
- $\hat v_{t+\Delta}=\hat v_t^++\kappa(\theta-\hat v_t^+)\Delta+\xi\sqrt{\hat v_t^+}\,\Delta W^2$
- $\hat v_{t+\Delta}=\hat v_t+\kappa(\theta-\hat v_t^+)\Delta+\xi\sqrt{\hat v_t^+}\,\Delta W^2$
- $\hat v_{t+\Delta}=\hat v_t+\kappa(\theta-\hat v_t)\Delta+\xi\sqrt{|\hat v_t|}\,\Delta W^2$
- $\hat v_{t+\Delta}=\hat v_t+\kappa(\theta-\hat v_t^+)\Delta+\xi\sqrt{\hat v_t^+}\,\Delta W^1$
<!-- YW5zOjE= -->
> Full truncation (Lord et al.) keeps the raw $\hat v_t$ as the state and uses $\hat v_t^+$ only inside the drift and diffusion, which gives the smallest bias among simple fixes. Restarting from $\hat v_t^+$ is absorption; $|\hat v_t|$ is reflection, both ad hoc and biased. Driving $v$ with $\Delta W^1$ removes the spot–vol correlation $\rho$.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Simulation (full-truncation Euler, Lord et al.)) and Common pitfalls; Gatheral ch. 2; Bergomi ch. 6 (Heston)

Q: In Heston, $dv=\kappa(\theta-v)\,dt+\xi\sqrt v\,dW^2$ with $v_0$ today's variance. The fair variance-swap strike is $K_{\text{var}}=\frac1T\mathbb E\big[\int_0^Tv_t\,dt\big]$. Which expression is it?
- $K_{\text{var}}=\theta+(v_0-\theta)\,e^{-\kappa T}+\tfrac12\xi^2T$
- $K_{\text{var}}=v_0+(\theta-v_0)\frac{1-e^{-\kappa T}}{\kappa T}$
- $K_{\text{var}}=\theta+(v_0-\theta)\frac{1-e^{-\kappa T}}{\kappa}$
- $K_{\text{var}}=\theta+(v_0-\theta)\frac{1-e^{-\kappa T}}{\kappa T}$
<!-- YW5zOjM= -->
> The drift is linear, so $\mathbb E[v_t]=\theta+(v_0-\theta)e^{-\kappa t}$ ($\xi$ drops out), and averaging over $[0,T]$ gives $\theta+(v_0-\theta)\frac{1-e^{-\kappa T}}{\kappa T}$, which tends to $v_0$ as $T\to0$ and $\theta$ as $T\to\infty$. $e^{-\kappa T}$ gives the expected *spot* variance at $T$, not the average, and no $\xi^2$ convexity term survives because the variance drift is linear; the version without $1/T$ is the integral, not the strike; swapping $v_0$ and $\theta$ gets both limits wrong.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Variance swaps (Gatheral ch. 11; Bergomi ch. 5)); Gatheral ch. 11 (Volatility Derivatives)

Q: For a continuous diffusion with forward $F$, rate $r$ and OTM put and call prices $P(K),C(K)$, the identity $\mathbb E\big[\int_0^Tv_t\,dt\big]=-2\,\mathbb E[\ln(S_T/F)]$ leads to a model-free variance-swap strike. Which replication is correct?
- $K_{\text{var}}=\frac{2e^{rT}}T\Big[\int_0^F\frac{P(K)}{K^2}dK+\int_F^\infty\frac{C(K)}{K^2}dK\Big]$
- $K_{\text{var}}=\frac{2e^{rT}}T\Big[\int_0^F\frac{P(K)}{K}dK+\int_F^\infty\frac{C(K)}{K}dK\Big]$
- $K_{\text{var}}=\frac{2e^{rT}}T\Big[\int_0^F\frac{C(K)}{K^2}dK+\int_F^\infty\frac{P(K)}{K^2}dK\Big]$
- $K_{\text{var}}=\frac{e^{rT}}T\Big[\int_0^F\frac{P(K)}{K^2}dK+\int_F^\infty\frac{C(K)}{K^2}dK\Big]$
<!-- YW5zOjA= -->
> The log payoff has second derivative $-1/K^2$, so a static strip of OTM options weighted by $1/K^2$ replicates it; with the factor $2/T$ and the forward value $e^{rT}$ this gives the first option. $1/K$ weights replicate a different payoff; using ITM options below $F$ double-counts the forward; dropping the 2 forgets the $-2\ln$ in the identity. With jumps the identity acquires a jump correction.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Variance swaps (Gatheral ch. 11; Bergomi ch. 5)); Gatheral ch. 11 (Volatility Derivatives); Bergomi ch. 4–8 (variance swaps)
> Similar: rules/15_local-stoch-vol-jumps.md, Self-check question 5

## jumps

Q: Merton's model is $dS/S_-=(r-q-\lambda\bar k)\,dt+\sigma\,dW+(J-1)\,dN$ with Poisson intensity $\lambda$ and $\ln J\sim N(\mu_J,\delta^2)$. Which $\bar k$ and drift keep $e^{-(r-q)t}S_t$ a martingale?
- $\bar k=e^{\mu_J}-1$ (the median jump), with drift $r-q-\lambda\bar k$
- $\bar k=e^{\mu_J+\delta^2/2}-1$, with drift $r-q+\lambda\bar k$
- $\bar k=e^{\mu_J+\delta^2/2}-1$, with drift $r-q-\lambda\bar k$
- $\bar k=\mu_J+\delta^2/2$, with drift $r-q-\lambda\bar k$
<!-- YW5zOjI= -->
> The jump term adds expected growth $\lambda\mathbb E[J-1]\,dt=\lambda\bar k\,dt$ with $\bar k=e^{\mu_J+\delta^2/2}-1$ (lognormal mean), so the drift must subtract it. $e^{\mu_J}-1$ forgets the lognormal convexity term; $\mu_J+\delta^2/2$ is the log of $1+\bar k$, not $\bar k$; adding the compensator doubles the jump drift instead of cancelling it.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Jumps (Gatheral ch. 5; S-II ch. 11)) and Common pitfalls; Gatheral ch. 5 (Adding Jumps); Shreve II ch. 11 (Jump Processes)

Q: Merton calls are a Poisson mixture $C=\sum_{n\ge0}\frac{e^{-\lambda'T}(\lambda'T)^n}{n!}C_{BS}(\sigma_n,r_n)$, with jump intensity $\lambda$, $\ln J\sim N(\mu_J,\delta^2)$, $\bar k=e^{\mu_J+\delta^2/2}-1$ and diffusion vol $\sigma$. Which $\lambda',\sigma_n^2,r_n$ are correct?
- $\lambda'=\lambda(1+\bar k)$, $\sigma_n^2=\sigma^2+n\delta^2/T$, $r_n=r-\lambda\bar k+n\ln(1+\bar k)/T$
- $\lambda'=\lambda(1+\bar k)$, $\sigma_n^2=\sigma^2+n\delta^2$, $r_n=r-\lambda\bar k+n\ln(1+\bar k)/T$
- $\lambda'=\lambda(1+\bar k)$, $\sigma_n^2=\sigma^2+n\delta^2/T$, $r_n=r+n\ln(1+\bar k)/T$
- $\lambda'=\lambda$, $\sigma_n^2=\sigma^2+n\delta^2/T$, $r_n=r-\lambda\bar k+n\ln(1+\bar k)/T$
<!-- YW5zOjA= -->
> Conditional on $n$ jumps, $\ln S_T$ is Gaussian with extra variance $n\delta^2$, i.e. an annualised vol $\sigma_n^2=\sigma^2+n\delta^2/T$, and an extra drift $n\ln(1+\bar k)/T$ on top of the compensated rate $r-\lambda\bar k$; re-weighting the Poisson probabilities by $1+\bar k$ gives $\lambda'$. $n\delta^2$ without $/T$ mixes total and annual variance; dropping $-\lambda\bar k$ forgets the compensator.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Jumps (Gatheral ch. 5; S-II ch. 11)); Gatheral ch. 5 (Adding Jumps); Shreve II ch. 11 (11.7 call in a jump model)

Q: Bates adds independent Merton jumps (intensity $\lambda$, $\ln J\sim N(\mu_J,\delta^2)$, $\bar k=e^{\mu_J+\delta^2/2}-1$) to Heston. Which characteristic function of $\ln S_T$ results?
- $\varphi_{\text{Heston}}(u)\cdot\exp\{\lambda T(e^{iu\mu_J-u^2\delta^2/2}-1)+iu\lambda\bar kT\}$
- $\varphi_{\text{Heston}}(u)+\exp\{\lambda T(e^{iu\mu_J-u^2\delta^2/2}-1)-iu\lambda\bar kT\}$
- $\varphi_{\text{Heston}}(u)\cdot\exp\{\lambda T(e^{iu\mu_J+u^2\delta^2/2}-1)-iu\lambda\bar kT\}$
- $\varphi_{\text{Heston}}(u)\cdot\exp\{\lambda T(e^{iu\mu_J-u^2\delta^2/2}-1)-iu\lambda\bar kT\}$
<!-- YW5zOjM= -->
> Independent components multiply characteristic functions. A compound Poisson sum of $N(\mu_J,\delta^2)$ jumps has CF $\exp\{\lambda T(\mathbb E e^{iu\ln J}-1)\}$ with $\mathbb E e^{iu\ln J}=e^{iu\mu_J-u^2\delta^2/2}$, and the drift compensator $-\lambda\bar kT$ enters as $e^{-iu\lambda\bar kT}$. Adding CFs is wrong (that is a mixture, not a sum of variables); $+u^2\delta^2/2$ is the sign error in the Gaussian CF.
> Ref: rules/15_local-stoch-vol-jumps.md, Key concepts (Jumps (Gatheral ch. 5; S-II ch. 11)); Gatheral ch. 5 (Adding Jumps)
