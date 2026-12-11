---
quiz: "Class 06 — Girsanov, BSM and the Greeks: derivations"
tags:
  girsanov: "Girsanov and the risk-neutral measure"
  bsm: "BSM price and first-order Greeks"
  hedging: "Higher-order Greeks, hedging P&L and implied volatility"
---

## girsanov

Q: Under $\mathbb P$ the stock follows $dS=\alpha S\,dt+\sigma S\,dW$ and the bank account $dB=rB\,dt$. Which Girsanov kernel $\Theta$ and which $\tilde W$ make $dS=rS\,dt+\sigma S\,d\tilde W$ with $\tilde W$ a $\tilde{\mathbb P}$-Brownian motion?
- $\Theta=(r-\alpha)/\sigma$ and $\tilde W_t=W_t+\Theta t$
- $\Theta=(\alpha-r)/\sigma^2$ and $\tilde W_t=W_t+\Theta t$
- $\Theta=(\alpha-r)/\sigma$ and $\tilde W_t=W_t+\Theta t$
- $\Theta=(\alpha-r)/\sigma$ and $\tilde W_t=W_t-\Theta t$
<!-- YW5zOjI= -->
> Substituting $dW=d\tilde W-\Theta\,dt$ gives drift $(\alpha-\sigma\Theta)S$, which equals $rS$ iff $\Theta=(\alpha-r)/\sigma$, the market price of risk. Flipping the sign of $\Theta$ (or of the shift) moves the drift to $2\alpha-r$ instead of $r$; dividing by $\sigma^2$ mixes up a Sharpe ratio with a drift correction.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (Girsanov, Risk-neutral measure); Shreve II (S-II) 5.2

Q: Girsanov is applied with a constant kernel $\Theta$ on $[0,T]$, so that $\tilde W_t=W_t+\Theta t$ is a Brownian motion under $d\tilde{\mathbb P}=Z_T\,d\mathbb P$. What is $Z_T$?
- $\exp\bigl(-\Theta W_T-\tfrac12\Theta^2T\bigr)$
- $\exp\bigl(-\Theta W_T+\tfrac12\Theta^2T\bigr)$
- $\exp\bigl(\Theta W_T-\tfrac12\Theta^2T\bigr)$
- $\exp\bigl(-\Theta W_T-\Theta^2T\bigr)$
<!-- YW5zOjA= -->
> $Z_t=\exp(-\int\Theta\,dW-\tfrac12\int\Theta^2du)$ is the exponential martingale with mean 1, and the minus sign on $W$ is what removes the drift $+\Theta$ from $\tilde W$. $\exp(\Theta W_T-\tfrac12\Theta^2T)$ is also a density but it makes $W_t-\Theta t$ a Brownian motion, the opposite shift.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (Girsanov); Shreve II (S-II) 5.2

Q: A stock pays a continuous dividend yield $q$ and under $\mathbb P$ its price follows $dS=\alpha S\,dt+\sigma S\,dW$; the rate is $r$. Which risk-neutral dynamics and which market price of risk are consistent?
- $dS=rS\,dt+\sigma S\,d\tilde W$ and $\Theta=(\alpha-r)/\sigma$
- $dS=(r+q)S\,dt+\sigma S\,d\tilde W$ and $\Theta=(\alpha-q-r)/\sigma$
- $dS=(r-q)S\,dt+\sigma S\,d\tilde W$ and $\Theta=(\alpha-q-r)/\sigma$
- $dS=(r-q)S\,dt+\sigma S\,d\tilde W$ and $\Theta=(\alpha+q-r)/\sigma$
<!-- YW5zOjM= -->
> The discounted value of the stock with dividends reinvested must be a martingale, so the price drifts at $r-q$ under $\tilde{\mathbb P}$; then $\alpha-\sigma\Theta=r-q$ gives $\Theta=(\alpha+q-r)/\sigma$, i.e. total return $\alpha+q$ minus $r$. The third option has the right dynamics but solves for $\Theta$ with a sign error on $q$.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (FTAPs, Dividends); Shreve II (S-II) 5.5

## bsm

Q: For the BSM call $C=Se^{-qT}N(d_1)-Ke^{-rT}N(d_2)$ with $d_2=d_1-\sigma\sqrt T$ and $\varphi$ the standard normal pdf, what is $\partial C/\partial S$, and which identity makes the remaining terms cancel?
- $e^{-qT}N(d_1)-e^{-rT}N(d_2)$, because $\varphi(d_1)\ne\varphi(d_2)$
- $e^{-qT}N(d_1)$, because $Se^{-qT}\varphi(d_1)=Ke^{-rT}\varphi(d_2)$
- $N(d_1)$, because $S\varphi(d_1)=K\varphi(d_2)$ for every $q$
- $e^{-qT}N(d_2)$, because $Se^{-qT}\varphi(d_1)=Ke^{-rT}\varphi(d_2)$
<!-- YW5zOjE= -->
> Differentiating gives $e^{-qT}N(d_1)+\bigl[Se^{-qT}\varphi(d_1)-Ke^{-rT}\varphi(d_2)\bigr]\partial_Sd_1$, and the bracket is zero by the identity. The version without $e^{-qT}$ is the pitfall for index and FX options; the identity itself fails without the dividend and discount factors.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (First-order Greeks); Hull 9th Global (HU) ch. 19

Q: Under BSM with yield $q$, rate $r$ and $d_1$ as usual, which put delta is correct, and what does put–call parity then imply for $\Delta_C-\Delta_P$?
- $\Delta_P=-e^{-qT}N(-d_1)$, so $\Delta_C-\Delta_P=e^{-qT}$
- $\Delta_P=-e^{-qT}N(d_1)$, so $\Delta_C-\Delta_P=2e^{-qT}N(d_1)$
- $\Delta_P=e^{-qT}N(-d_1)$, so $\Delta_C-\Delta_P=e^{-qT}(2N(d_1)-1)$
- $\Delta_P=-N(-d_1)$, so $\Delta_C-\Delta_P=1$
<!-- YW5zOjA= -->
> Parity $C-P=Se^{-qT}-Ke^{-rT}$ differentiates to $\Delta_C-\Delta_P=e^{-qT}$, and with $\Delta_C=e^{-qT}N(d_1)$ this gives $\Delta_P=-e^{-qT}(1-N(d_1))=-e^{-qT}N(-d_1)$. The last option is right only when $q=0$.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (First-order Greeks); Hull 9th Global (HU) ch. 19

Q: Any option priced under BSM with rate $r$, yield $q$ and volatility $\sigma$ satisfies the PDE written in Greeks. Solving it for theta $\Theta=\partial V/\partial t$, with value $V$, delta $\Delta$ and gamma $\Gamma$, gives what?
- $\Theta=rV-(r-q)S\Delta+\tfrac12\sigma^2S^2\Gamma$
- $\Theta=rV-rS\Delta-\tfrac12\sigma^2S\Gamma$
- $\Theta=-rV+(r-q)S\Delta-\tfrac12\sigma^2S^2\Gamma$
- $\Theta=rV-(r-q)S\Delta-\tfrac12\sigma^2S^2\Gamma$
<!-- YW5zOjM= -->
> From $\Theta+\tfrac12\sigma^2S^2\Gamma+(r-q)S\Delta-rV=0$. For a delta-neutral position this says theta and gamma have opposite signs: long gamma pays theta. The $+\tfrac12\sigma^2S^2\Gamma$ option breaks exactly that trade-off.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (BS PDE in Greeks); Hull 9th Global (HU) ch. 19

## hedging

Q: An option is priced and delta-hedged at implied volatility $\sigma_I$ while the stock realises volatility $\sigma_R$; $\Gamma$ is the option's gamma and $\mathcal V$ its vega. What is the P&L of the self-financed hedged position over $dt$?
- $\tfrac12\Gamma S^2(\sigma_R-\sigma_I)^2\,dt$
- $\tfrac12\Gamma S(\sigma_R^2-\sigma_I^2)\,dt$
- $\tfrac12\Gamma S^2(\sigma_R^2-\sigma_I^2)\,dt$
- $\tfrac12\mathcal V(\sigma_R-\sigma_I)\,dt$
<!-- YW5zOjI= -->
> The hedged position gains $\tfrac12\Gamma S^2\sigma_R^2dt$ from convexity and pays theta, which by the BS PDE equals $\tfrac12\Gamma S^2\sigma_I^2dt$; the difference is the gamma–theta P&L. A squared difference $(\sigma_R-\sigma_I)^2$ would always be non-negative, so selling options could never profit.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (BS PDE in Greeks, hedged P&L); Derman–Miller–Park (DE) ch. 5

Q: BSM vega is $\mathcal V=Se^{-qT}\varphi(d_1)\sqrt T$, with $\partial d_1/\partial S=1/(S\sigma\sqrt T)$, $\varphi'(x)=-x\varphi(x)$ and $d_2=d_1-\sigma\sqrt T$. Differentiating vega in $S$ gives which vanna?
- $-e^{-qT}\varphi(d_1)\,d_1/\sigma$
- $-e^{-qT}\varphi(d_1)\,d_2/\sigma$
- $e^{-qT}\varphi(d_1)\,d_2/\sigma$
- $-e^{-qT}\varphi(d_1)\,d_1d_2/\sigma$
<!-- YW5zOjE= -->
> $\partial_S\mathcal V=e^{-qT}\varphi(d_1)\sqrt T-Se^{-qT}d_1\varphi(d_1)\frac{\sqrt T}{S\sigma\sqrt T}=e^{-qT}\varphi(d_1)\frac{\sigma\sqrt T-d_1}{\sigma}=-e^{-qT}\varphi(d_1)\frac{d_2}{\sigma}$. Forgetting the product rule (keeping only the $\varphi'$ term) gives the $d_1$ version.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (Higher-order Greeks); Hull 9th Global (HU) ch. 19

Q: A BSM delta hedge is rebalanced $N=T/\Delta t$ times; each step leaves an error $\tfrac12\Gamma S^2\sigma^2\Delta t\,(Z^2-1)$ with $Z$ standard normal. How do the per-step variance, the total variance and the standard deviation of the hedging P&L scale?
- per step $O(\Delta t)$, total $O(N\Delta t)=O(1)$, sd $\propto N^{0}$
- per step $O(\Delta t^2)$, total $O(\Delta t^2)=O(1/N^2)$, sd $\propto N^{-1}$
- per step $O(\Delta t^3)$, total $O(N\Delta t^3)=O(1/N^2)$, sd $\propto N^{-1}$
- per step $O(\Delta t^2)$, total $O(N\Delta t^2)=O(1/N)$, sd $\propto N^{-1/2}$
<!-- YW5zOjM= -->
> $\mathrm{Var}(Z^2-1)=2$, so each error has variance $O(\Delta t^2)$; they are roughly independent with mean zero, so $N$ of them add to $O(N\Delta t^2)=O(T^2/N)$. Forgetting to multiply by $N$ gives the $N^{-1}$ rate, the tempting wrong answer.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (Discrete hedging); Derman–Miller–Park (DE) ch. 6

Q: To invert a market call price $C^{\text{mkt}}$ for implied volatility you iterate on $\sigma$ using the BSM price $C(\sigma)$, its vega $\mathcal V(\sigma)>0$ and its delta $\Delta(\sigma)$. Which Newton step is correct?
- $\sigma_{k+1}=\sigma_k-\bigl(C(\sigma_k)-C^{\text{mkt}}\bigr)/\mathcal V(\sigma_k)$
- $\sigma_{k+1}=\sigma_k+\bigl(C(\sigma_k)-C^{\text{mkt}}\bigr)/\mathcal V(\sigma_k)$
- $\sigma_{k+1}=\sigma_k-\bigl(C(\sigma_k)-C^{\text{mkt}}\bigr)\,\mathcal V(\sigma_k)$
- $\sigma_{k+1}=\sigma_k-\bigl(C(\sigma_k)-C^{\text{mkt}}\bigr)/\Delta(\sigma_k)$
<!-- YW5zOjA= -->
> Newton divides the residual by the derivative in the unknown, and $\partial C/\partial\sigma=\mathcal V$; when $\mathcal V$ is tiny (deep ITM/OTM, short $T$) the step explodes, which is why the rule file falls back to Brent on a bracket. Delta is the derivative in $S$, not in $\sigma$.
> Ref: rules/06_girsanov-bsm-greeks.md, Key concepts (Implied volatility); Duffy (DU) Appendix 2
