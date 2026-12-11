---
quiz: "Class 14 — Short-rate, HJM and LMM models: derivations"
tags:
  market: "Black and Bachelier caplets and swaptions"
  hwhjm: "Hull–White and the HJM drift condition"
  lmm: "LMM drifts and simulation"
---

## market

Q: A caplet on the forward rate $F_j$ for $[T_{j-1},T_j]$ (accrual $\tau_j$, fixing at $T_{j-1}$, payment at $T_j$, strike $K$, lognormal vol $\sigma$) is priced under $\mathbb Q^{T_j}$, where $F_j$ is a martingale. Which is Black's formula?
- $\tau_jP(0,T_j)[F_jN(d_1)-KN(d_2)]$ with $d_{1,2}=\frac{\ln(F_j/K)\pm\frac12\sigma^2T_{j-1}}{\sigma\sqrt{T_{j-1}}}$
- $\tau_jP(0,T_{j-1})[F_jN(d_1)-KN(d_2)]$ with $d_{1,2}=\frac{\ln(F_j/K)\pm\frac12\sigma^2T_{j-1}}{\sigma\sqrt{T_{j-1}}}$
- $\tau_jP(0,T_j)[F_jN(d_1)-KN(d_2)]$ with $d_{1,2}=\frac{\ln(F_j/K)\pm\frac12\sigma^2T_j}{\sigma\sqrt{T_j}}$
- $P(0,T_j)[F_jN(d_1)-KN(d_2)]$ with $d_{1,2}=\frac{\ln(F_j/K)\pm\frac12\sigma^2T_{j-1}}{\sigma\sqrt{T_{j-1}}}$
<!-- YW5zOjA= -->
> The payoff $\tau_j(F_j(T_{j-1})-K)^+$ is paid at $T_j$, so with numeraire $P(t,T_j)$ the price is $\tau_jP(0,T_j)\mathbb E^{T_j}[(F_j-K)^+]$, and $F_j$ stops diffusing at its fixing, so the variance is $\sigma^2T_{j-1}$. Discounting from the fixing date, or using the payment date for the variance, is the timing pitfall; dropping $\tau_j$ forgets the accrual.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Market models (Hull ch. 29)) and Common pitfalls; Hull 9th Global ch. 29 (Standard market models); Pelsser ch. 4 (Forward-risk-adjusted measure)
> Similar: rules/14_short-rate-hjm-lmm.md, Self-check question 1

Q: With normal (Bachelier) vol $\sigma_N$, a caplet on $F_j$ (accrual $\tau_j$, fixing $T_{j-1}$, payment $T_j$, strike $K$) has $d=\frac{F_j-K}{\sigma_N\sqrt{T_{j-1}}}$; $N$ and $n$ are the normal CDF and density. Which price is correct?
- $\tau_jP(0,T_j)\big[(F_j-K)N(d)-\sigma_N\sqrt{T_{j-1}}\,n(d)\big]$
- $\tau_jP(0,T_j)\big[(F_j-K)n(d)+\sigma_N\sqrt{T_{j-1}}\,N(d)\big]$
- $\tau_jP(0,T_j)\big[(F_j-K)N(d)+\sigma_N^2T_{j-1}\,n(d)\big]$
- $\tau_jP(0,T_j)\big[(F_j-K)N(d)+\sigma_N\sqrt{T_{j-1}}\,n(d)\big]$
<!-- YW5zOjM= -->
> Under $\mathbb Q^{T_j}$, $F_j(T_{j-1})\sim N(F_j,\sigma_N^2T_{j-1})$, and for $X\sim N(\mu,s^2)$, $\mathbb E[(X-K)^+]=(\mu-K)N(d)+s\,n(d)$ with $d=(\mu-K)/s$. The time-value term is added (an option is worth at least its intrinsic forward value), scaled by the standard deviation $s=\sigma_N\sqrt{T_{j-1}}$, not the variance. Swapping $N$ and $n$ breaks the deep-in-the-money limit.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Market models (Hull ch. 29)); Hull 9th Global ch. 29 (Standard market models)
> Similar: rules/14_short-rate-hjm-lmm.md, Self-check question 8

Q: A payer swaption expiring at $T_0$ is on the swap rate $S=\frac{P(t,T_0)-P(t,T_n)}{A(t)}$ with annuity $A(t)=\sum_{i=1}^n\tau_iP(t,T_i)$; its payoff at $T_0$ is $A(T_0)(S(T_0)-K)^+$. Which price and which numeraire make $S$ a lognormal martingale?
- $\text{PS}=P(0,T_0)\,[SN(d_1)-KN(d_2)]$, numeraire the bond $P(t,T_0)$ maturing at expiry
- $\text{PS}=A(0)\,[SN(d_1)-KN(d_2)]$, numeraire $A(t)=\sum_i\tau_iP(t,T_i)$
- $\text{PS}=A(0)\,[SN(d_1)-KN(d_2)]$, numeraire $B(t)=e^{\int_0^tr_s\,ds}$
- $\text{PS}=P(0,T_n)\,[SN(d_1)-KN(d_2)]$, numeraire the bond $P(t,T_n)$ maturing at the swap end
<!-- YW5zOjE= -->
> $S$ is a traded portfolio ($P(t,T_0)-P(t,T_n)$) divided by $A$, so it is a martingale under the annuity measure; the payoff divided by $A(T_0)$ is $(S-K)^+$, hence $V_0=A(0)\mathbb E^A[(S-K)^+]$. The bank-account option keeps the right formula but names the wrong numeraire: under $\mathbb Q$, $S$ is not a martingale, so Black's formula cannot be derived there. A single bond numeraire values one cash flow, not the strip.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Market models (Hull ch. 29)); deck class-14, "Swaptions via the annuity measure"; Hull 9th Global ch. 29 (Standard market models)

## hwhjm

Q: Under $\mathbb Q$ the instantaneous forwards follow $df(t,T)=\alpha(t,T)\,dt+\sigma(t,T)\cdot dW_t$ and $P(t,T)=e^{-\int_t^Tf(t,u)du}$. Requiring $P(t,T)/B_t$ to be a martingale for every $T$ forces which drift?
- $\alpha(t,T)=-\sigma(t,T)\cdot\int_t^T\sigma(t,u)\,du$
- $\alpha(t,T)=\tfrac12\Big|\int_t^T\sigma(t,u)\,du\Big|^2$
- $\alpha(t,T)=\sigma(t,T)\cdot\int_t^T\sigma(t,u)\,du$
- $\alpha(t,T)=\sigma(t,T)\cdot\int_0^t\sigma(u,T)\,du$
<!-- YW5zOjI= -->
> With $\alpha^*=\int_t^T\alpha(t,u)du$ and $\sigma^*=\int_t^T\sigma(t,u)du$, Itô gives $dP/P=(r-\alpha^*+\frac12|\sigma^*|^2)dt-\sigma^*\cdot dW$; the martingale condition is $\alpha^*=\frac12|\sigma^*|^2$, and differentiating in $T$ gives $\alpha=\sigma\cdot\sigma^*$. The second option is the *integrated* condition stated as if it were $\alpha$ itself. Under $\mathbb Q$ only volatilities are modelled.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (HJM (S-II 10.3; Hull ch. 32)); deck class-14, "HJM: the drift condition"; Shreve II ch. 10 (10.3 HJM)
> Similar: rules/14_short-rate-hjm-lmm.md, Self-check question 2

Q: In HJM with one factor and forward volatility $\sigma(t,T)=\sigma e^{-a(T-t)}$ ($a>0$), what does the no-arbitrage drift $\alpha(t,T)=\sigma(t,T)\int_t^T\sigma(t,u)\,du$ evaluate to?
- $\alpha(t,T)=\frac{\sigma^2}{a}\big(e^{-a(T-t)}-e^{-2a(T-t)}\big)$
- $\alpha(t,T)=\frac{\sigma^2}{a}\big(1-e^{-a(T-t)}\big)$
- $\alpha(t,T)=\frac{\sigma^2}{2a}\big(1-e^{-2a(T-t)}\big)$
- $\alpha(t,T)=\frac{\sigma^2}{a^2}\big(1-e^{-a(T-t)}\big)e^{-a(T-t)}$
<!-- YW5zOjA= -->
> $\int_t^T\sigma e^{-a(u-t)}du=\frac\sigma a(1-e^{-a(T-t)})$; multiplying by $\sigma e^{-a(T-t)}$ gives $\frac{\sigma^2}a(e^{-a(T-t)}-e^{-2a(T-t)})$. The second option forgets to multiply by $\sigma(t,T)$; the third is the variance of the Hull–White short rate, a different object; the $1/a^2$ version integrates the volatility twice. This volatility gives the Hull–White model (Gaussian HJM).
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (HJM (S-II 10.3; Hull ch. 32)); Henrard Appendix A (Gaussian HJM); Shreve II ch. 10 (10.3 HJM)
> Similar: rules/14_short-rate-hjm-lmm.md, Self-check question 3

Q: In Hull–White $dr=(\theta(t)-ar)\,dt+\sigma\,dW$ with $P(t,T)=A(t,T)e^{-B(t,T)r_t}$ and $B(t,T)=\frac{1-e^{-a(T-t)}}{a}$, a European option expiring at $T$ on a zero-coupon bond maturing at $S>T$ has lognormal volatility parameter $\sigma_p$. Which is it?
- $\sigma_p=\frac{\sigma}{a}\big(1-e^{-a(S-T)}\big)\sqrt T$
- $\sigma_p=\frac{\sigma}{a}\big(1-e^{-aS}\big)\sqrt{\frac{1-e^{-2aT}}{2a}}$
- $\sigma_p=\frac{\sigma}{a}\big(1-e^{-a(S-T)}\big)\sqrt{\frac{1-e^{-2aT}}{2a}}$
- $\sigma_p=\sigma\big(1-e^{-a(S-T)}\big)\sqrt{\frac{1-e^{-2aT}}{2a}}$
<!-- YW5zOjI= -->
> At expiry $\ln P(T,S)=\ln A(T,S)-B(T,S)r_T$, so its standard deviation is $B(T,S)\cdot\operatorname{sd}(r_T)=\frac{1-e^{-a(S-T)}}{a}\cdot\sigma\sqrt{\frac{1-e^{-2aT}}{2a}}$. Using $\sqrt T$ ignores mean reversion of $r$ up to expiry; $e^{-aS}$ measures the bond's duration from today instead of from expiry; dropping $1/a$ mis-scales $B$.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Hull–White (Pelsser ch. 5; Hull ch. 31)); Pelsser ch. 5 (Hull–White model); Hull 9th Global ch. 31 (Models of the short rate)

Q: The Hull–White tree for $dx=-ax\,dt+\sigma\,dW$ uses $\Delta x=\sigma\sqrt{3\Delta t}$, node $x=j\Delta x$ and $M=-a\Delta t$. Normal branching must match $\mathbb E[\Delta x]=jM\Delta x$ and $\mathbb E[\Delta x^2]=\sigma^2\Delta t+j^2M^2\Delta x^2$. Which probabilities do that?
- $p_u=\tfrac16+\tfrac12(j^2M^2-jM)$, $p_m=\tfrac23-j^2M^2$, $p_d=\tfrac16+\tfrac12(j^2M^2+jM)$
- $p_u=\tfrac16+\tfrac12(j^2M^2+jM)$, $p_m=\tfrac23+j^2M^2$, $p_d=\tfrac16+\tfrac12(j^2M^2-jM)$
- $p_u=\tfrac13+\tfrac12(j^2M^2+jM)$, $p_m=\tfrac13-j^2M^2$, $p_d=\tfrac13+\tfrac12(j^2M^2-jM)$
- $p_u=\tfrac16+\tfrac12(j^2M^2+jM)$, $p_m=\tfrac23-j^2M^2$, $p_d=\tfrac16+\tfrac12(j^2M^2-jM)$
<!-- YW5zOjM= -->
> Mean: $(p_u-p_d)\Delta x=jM\Delta x$. Second moment: $(p_u+p_d)\Delta x^2=\frac13\Delta x^2+j^2M^2\Delta x^2$ since $\sigma^2\Delta t=\Delta x^2/3$. Only the last set satisfies both and sums to one. The first reverses the mean; the second does not sum to one; the third has $p_u+p_d=\frac23+j^2M^2$. Beyond $j_{\max}$ these go negative, hence the switch in branching.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Trinomial tree (Pelsser 5.3; Hull ch. 31)); Pelsser ch. 5 (5.3 trinomial tree)
> Similar: rules/14_short-rate-hjm-lmm.md, Self-check question 4

## lmm

Q: In the LMM, forwards $L_k$ on $[T_k,T_{k+1}]$ (accrual $\tau_k$) follow $dL_k/L_k=\mu_k\,dt+\sigma_k\,dW_k$ with $d\langle W_j,W_k\rangle=\rho_{jk}dt$. Under the terminal measure $\mathbb Q^{T_N}$, which drift does $L_j$ have?
- $\mu_j=+\sigma_j\sum_{k=j+1}^{N-1}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k}$
- $\mu_j=-\sigma_j\sum_{k=j+1}^{N-1}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k}$
- $\mu_j=-\sigma_j\sum_{k=\eta(t)}^{j}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k}$
- $\mu_j=-\sigma_j\sum_{k=j+1}^{N-1}\tau_k\rho_{jk}\sigma_kL_k\,(1+\tau_kL_k)$
<!-- YW5zOjE= -->
> $L_j$ is driftless under $\mathbb Q^{T_{j+1}}$; moving to $\mathbb Q^{T_N}$ changes numeraire through $P(t,T_{j+1})/P(t,T_N)=\prod_{k=j+1}^{N-1}(1+\tau_kL_k)$, whose log-volatility is $\sum_k\frac{\tau_k\sigma_kL_k}{1+\tau_kL_k}$, and the drift picks up minus its covariance with $L_j$. Multiplying by $1+\tau_kL_k$ instead of dividing gets the volatility of $\ln(1+\tau_kL_k)$ wrong; the plus sign and the $\eta(t)$ sum belong to the spot measure. The last forward, $L_{N-1}$, is driftless.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (LMM (Pelsser ch. 8; Glasserman 3.7; Jäckel "BGM/J")); Pelsser ch. 8 (LIBOR and Swap Market Models)
> Similar: rules/14_short-rate-hjm-lmm.md, Self-check question 5

Q: In the LMM with forwards $L_k$ on $[T_k,T_{k+1}]$, vols $\sigma_k$, correlations $\rho_{jk}$ and $\eta(t)$ the index of the next reset, the spot (rolling) measure uses the discretely rebalanced bank account as numeraire. Which drift does $L_j$ have?
- $\mu_j=\sigma_j\sum_{k=j+1}^{N-1}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k}$
- $\mu_j=-\sigma_j\sum_{k=\eta(t)}^{j}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k}$
- $\mu_j=\sigma_j\sum_{k=\eta(t)}^{j-1}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k}$
- $\mu_j=\sigma_j\sum_{k=\eta(t)}^{j}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k}$
<!-- YW5zOjM= -->
> Between resets the spot numeraire is proportional to $P(t,T_{\eta(t)})$; moving from $\mathbb Q^{T_{j+1}}$ (where $L_j$ is driftless) to it divides by $\prod_{k=\eta(t)}^{j}(1+\tau_kL_k)$, which adds a *positive* covariance term over $k=\eta(t),\dots,j$, including $k=j$. Stopping at $j-1$ drops $L_j$'s own term, which is there because the numeraire change runs up to $T_{j+1}$; the negative sign is the terminal-measure pattern.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (LMM (Pelsser ch. 8; Glasserman 3.7; Jäckel "BGM/J")); Glasserman 3.6–3.7 (forward rate models)

Q: A log-Euler predictor–corrector step for LMM forward $L_j$ (vol $\sigma_j$, state-dependent drift $\mu_j(L)$, standard normal $Z_j$) first predicts $\tilde L$ with the drift at $L(t)$. Which corrector step is correct?
- $\ln L_j(t+\Delta)=\ln L_j(t)+\big[\tfrac12(\mu_j(L(t))+\mu_j(\tilde L))-\tfrac12\sigma_j^2\big]\Delta+\sigma_j\sqrt\Delta Z_j$, same $Z_j$
- $\ln L_j(t+\Delta)=\ln L_j(t)+\big[\tfrac12(\mu_j(L(t))+\mu_j(\tilde L))+\tfrac12\sigma_j^2\big]\Delta+\sigma_j\sqrt\Delta Z_j$, same $Z_j$
- $\ln L_j(t+\Delta)=\ln L_j(t)+\big[\tfrac12(\mu_j(L(t))+\mu_j(\tilde L))-\tfrac12\sigma_j^2\big]\Delta+\sigma_j\sqrt\Delta Z_j'$, fresh $Z_j'$
- $L_j(t+\Delta)=L_j(t)\big[1+\tfrac12(\mu_j(L(t))+\mu_j(\tilde L))\Delta+\sigma_j\sqrt\Delta Z_j\big]$, same $Z_j$ as the predictor
<!-- YW5zOjA= -->
> Stepping $\ln L$ needs the Itô correction $-\frac12\sigma_j^2$ and keeps $L>0$; the corrector replaces the frozen drift with the average of the drifts at $L(t)$ and at the prediction, and it must reuse the *same* Gaussian increment, otherwise the predictor describes a different path. The arithmetic Euler step in $L$ can make forwards negative.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (LMM: predictor–corrector) and Common pitfalls; deck class-14, "Simulating the LMM: log-Euler with predictor–corrector"; Glasserman 3.6–3.7 (forward rate models)
