---
quiz: "Class 11 — The FX volatility smile and FX Greeks: derivations"
tags:
  delta: "Delta conventions, ATM and strike from delta"
  smile: "Risk reversals, butterflies and smile interpolation"
  greeks: "FX Greeks and no-arbitrage checks"
---

## delta

Q: An FX option has value $V$ (domestic units), spot $X_0$ (domestic per foreign) and forward $F=X_0e^{(r_d-r_f)T}$. The spot delta is $\Delta_S=\partial V/\partial X_0$; the forward delta is the number of forward contracts settled at $T$ that hedge it, $\Delta_F=e^{r_dT}\,\partial V/\partial F$. How are they related?
- $\Delta_S=e^{-r_dT}\Delta_F$
- $\Delta_S=e^{(r_d-r_f)T}\Delta_F$
- $\Delta_S=e^{-r_fT}\Delta_F$
- $\Delta_S=e^{r_fT}\Delta_F$
<!-- YW5zOjI= -->
> Chain rule: $\Delta_S=\frac{\partial V}{\partial F}\frac{\partial F}{\partial X_0}=e^{-r_dT}\Delta_F\cdot e^{(r_d-r_f)T}=e^{-r_fT}\Delta_F$, which is why $\Delta_S=\phi e^{-r_fT}N(\phi d_1)$ and $\Delta_F=\phi N(\phi d_1)$. Stopping at $e^{-r_dT}$ forgets that the forward itself moves by $e^{(r_d-r_f)T}$ per unit of spot; the factor $e^{(r_d-r_f)T}$ alone forgets the discounting of the forward contract's payoff.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (Delta conventions (Wystup 1.4.6–1.4.10)); Wystup 1.4.6 (Quotation Conventions)

Q: A Garman–Kohlhagen call (spot $X_0$ domestic per foreign, $F=X_0e^{(r_d-r_f)T}$, value $C=X_0e^{-r_fT}N(d_1)-Ke^{-r_dT}N(d_2)$) has its premium paid in the foreign currency, so the premium-adjusted spot delta is $\Delta_S^{pa}=\Delta_S-C/X_0$. Which expression results?
- $\Delta_S^{pa}=e^{-r_fT}\frac{K}{F}N(d_2)$
- $\Delta_S^{pa}=e^{-r_dT}\frac{K}{F}N(d_2)$
- $\Delta_S^{pa}=e^{-r_fT}\frac{F}{K}N(d_1)$
- $\Delta_S^{pa}=e^{-r_fT}\big(N(d_1)+\frac{K}{F}N(d_2)\big)$
<!-- YW5zOjA= -->
> $C/X_0=e^{-r_fT}N(d_1)-\frac{K}{X_0}e^{-r_dT}N(d_2)$ and $\frac{K}{X_0}e^{-r_dT}=\frac{K}{F}e^{-r_fT}$, so subtracting from $\Delta_S=e^{-r_fT}N(d_1)$ leaves $e^{-r_fT}\frac KFN(d_2)$. Writing $e^{-r_dT}$ skips the step that converts $K e^{-r_dT}/X_0$ into $K/F$ units. Adding the premium term instead of subtracting gets the direction of the premium's currency exposure wrong: the seller already holds $C/X_0$ foreign units.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (Delta conventions); deck class-11, "Premium-adjusted delta: derivation"; Wystup 1.4.7–1.4.10 (strike/volatility in terms of delta)

Q: Use forward deltas with $d_{1,2}=\frac{\ln(F/K)\pm\frac12\sigma^2T}{\sigma\sqrt T}$. The delta-neutral straddle strike makes call delta equal minus put delta. Which strikes result for unadjusted and for premium-adjusted deltas?
- unadjusted $K=Fe^{-\frac12\sigma^2T}$; premium-adjusted $K=Fe^{+\frac12\sigma^2T}$
- unadjusted $K=F$; premium-adjusted $K=Fe^{-\frac12\sigma^2T}$
- unadjusted $K=Fe^{+\sigma^2T}$; premium-adjusted $K=Fe^{-\sigma^2T}$
- unadjusted $K=Fe^{+\frac12\sigma^2T}$; premium-adjusted $K=Fe^{-\frac12\sigma^2T}$
<!-- YW5zOjM= -->
> Unadjusted: $N(d_1)=N(-d_1)$ gives $d_1=0$, i.e. $\ln(F/K)=-\frac12\sigma^2T$, so $K=Fe^{+\frac12\sigma^2T}$. Premium-adjusted: deltas are $\phi\frac KFN(\phi d_2)$, so the condition is $d_2=0$ and $K=Fe^{-\frac12\sigma^2T}$. Swapping the two attaches $d_2$ to the unadjusted case; $K=F$ is the ATM-forward convention, a different ATM definition.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (ATM conventions (Wystup 1.5.6)); Wystup 1.5.6 (ATM definition)
> Similar: rules/11_fx-smile-greeks.md, Self-check question 1

Q: With $\phi=+1$ for a call and $-1$ for a put, $d_1=\frac{\ln(F/K)+\frac12\sigma^2T}{\sigma\sqrt T}$ and unadjusted spot delta $\Delta_S=\phi e^{-r_fT}N(\phi d_1)$, which closed form gives the strike from the delta?
- $K=F\exp\!\big(-\phi N^{-1}(\phi\Delta_Se^{-r_fT})\sigma\sqrt T+\tfrac12\sigma^2T\big)$
- $K=F\exp\!\big(-\phi N^{-1}(\phi\Delta_Se^{r_fT})\sigma\sqrt T+\tfrac12\sigma^2T\big)$
- $K=F\exp\!\big(+\phi N^{-1}(\phi\Delta_Se^{r_fT})\sigma\sqrt T+\tfrac12\sigma^2T\big)$
- $K=F\exp\!\big(-\phi N^{-1}(\phi\Delta_Se^{r_fT})\sigma\sqrt T-\tfrac12\sigma^2T\big)$
<!-- YW5zOjE= -->
> Invert: $N(\phi d_1)=\phi\Delta_Se^{r_fT}$, so $d_1=\phi N^{-1}(\phi\Delta_Se^{r_fT})$ (since $\phi^2=1$), and $\ln K=\ln F-d_1\sigma\sqrt T+\frac12\sigma^2T$. Multiplying by $e^{-r_fT}$ instead of dividing it out is the common slip. The sign flips in the other two options come from solving $d_1$ for $\ln K$ carelessly. No closed form exists for premium-adjusted delta; there one brackets the right root and uses Brent.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (Strike from delta); Wystup 1.4.7–1.4.10 (strike/volatility in terms of delta)

## smile

Q: Let $\sigma_{25C},\sigma_{25P}$ be the smile vols at the 25-delta call and put strikes, $\text{RR}=\sigma_{25C}-\sigma_{25P}$ and the smile butterfly $\text{BF}=\frac12(\sigma_{25C}+\sigma_{25P})-\sigma_{\text{ATM}}$. Which pair recovers the two wing vols?
- $\sigma_{25C}=\sigma_{\text{ATM}}+\text{BF}+\tfrac12\text{RR}$ and $\sigma_{25P}=\sigma_{\text{ATM}}+\text{BF}-\tfrac12\text{RR}$
- $\sigma_{25C}=\sigma_{\text{ATM}}+\tfrac12\text{BF}+\text{RR}$ and $\sigma_{25P}=\sigma_{\text{ATM}}+\tfrac12\text{BF}-\text{RR}$
- $\sigma_{25C}=\sigma_{\text{ATM}}+\text{BF}-\tfrac12\text{RR}$ and $\sigma_{25P}=\sigma_{\text{ATM}}+\text{BF}+\tfrac12\text{RR}$
- $\sigma_{25C}=\sigma_{\text{ATM}}-\text{BF}+\tfrac12\text{RR}$ and $\sigma_{25P}=\sigma_{\text{ATM}}-\text{BF}-\tfrac12\text{RR}$
<!-- YW5zOjA= -->
> The two definitions give $\sigma_{25C}+\sigma_{25P}=2(\sigma_{\text{ATM}}+\text{BF})$ and $\sigma_{25C}-\sigma_{25P}=\text{RR}$; solving, each wing is $\sigma_{\text{ATM}}+\text{BF}\pm\frac12\text{RR}$. The swapped signs would put a negative RR (put skew) on the call side. This holds for the *smile* butterfly only: the broker's $\text{BF}^{\text{mkt}}$ defines the market strangle and is not the same number.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (Risk reversal and butterfly (Wystup 1.6.2, 1.6.5; Castagna ch. 4)); Wystup 1.6.2 Risk Reversal, 1.6.5 Butterfly
> Similar: rules/11_fx-smile-greeks.md, Self-check question 4

Q: A smile quadratic in call forward delta $\Delta$ must return $\sigma_{\text{ATM}}$ at $\Delta=0.5$, $\sigma_{25C}$ at $\Delta=0.25$ and $\sigma_{25P}$ at $\Delta=0.75$, given $\text{RR}=\sigma_{25C}-\sigma_{25P}$ and smile butterfly $\text{BF}=\frac12(\sigma_{25C}+\sigma_{25P})-\sigma_{\text{ATM}}$. Which is the Malz-type quadratic?
- $\sigma(\Delta)=\sigma_{\text{ATM}}-2\,\text{RR}(\Delta-0.5)+8\,\text{BF}(\Delta-0.5)^2$
- $\sigma(\Delta)=\sigma_{\text{ATM}}+2\,\text{RR}(\Delta-0.5)+16\,\text{BF}(\Delta-0.5)^2$
- $\sigma(\Delta)=\sigma_{\text{ATM}}-2\,\text{RR}(\Delta-0.5)+16\,\text{BF}(\Delta-0.5)^2$
- $\sigma(\Delta)=\sigma_{\text{ATM}}-4\,\text{RR}(\Delta-0.5)+16\,\text{BF}(\Delta-0.5)^2$
<!-- YW5zOjI= -->
> At $\Delta=0.25$, $(\Delta-0.5)=-\frac14$: $-2\text{RR}(-\frac14)=+\frac12\text{RR}$ and $16\text{BF}\cdot\frac1{16}=\text{BF}$, giving $\sigma_{\text{ATM}}+\text{BF}+\frac12\text{RR}=\sigma_{25C}$; at $0.75$ the RR term flips sign. The $+2\text{RR}$ version forgets that the 25-delta *call* sits at the low-delta end. It is quick, but uses the smile BF and ignores the market strangle.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (Malz-type quadratic in delta); Castagna ch. 4 (The Volatility Surface)
> Similar: rules/11_fx-smile-greeks.md, Self-check question 4

Q: First-order vanna–volga interpolates $\sigma(K)\approx\sum_{i=1}^3y_i(K)\sigma_i$ through pivots $K_1<K_2<K_3$ (25-delta put, ATM, 25-delta call) with weights quadratic in $\ln K$ that equal 1 at their own pivot and 0 at the others. Which is $y_2(K)$?
- $y_2=\frac{\ln\frac{K}{K_1}\ln\frac{K}{K_3}}{\ln\frac{K_2}{K_1}\ln\frac{K_3}{K_2}}$
- $y_2=\frac{\ln\frac{K}{K_1}\ln\frac{K_3}{K}}{\ln\frac{K_2}{K_1}\ln\frac{K_3}{K_2}}$
- $y_2=\frac{\ln\frac{K}{K_1}\ln\frac{K_3}{K}}{\ln\frac{K_3}{K_1}\ln\frac{K_3}{K_2}}$
- $y_2=\frac{\ln\frac{K_2}{K}\ln\frac{K_3}{K}}{\ln\frac{K_2}{K_1}\ln\frac{K_3}{K_1}}$
<!-- YW5zOjE= -->
> $y_2$ is the Lagrange basis polynomial in $\ln K$: its numerator vanishes at $K_1$ and $K_3$, and at $K=K_2$ it equals $\ln\frac{K_2}{K_1}\ln\frac{K_3}{K_2}$, the denominator, so $y_2(K_2)=1$. With $\ln\frac{K}{K_3}$ the value at $K_2$ is $-1$. The denominator with $\ln\frac{K_3}{K_1}$ belongs to $y_1,y_3$; the last option is $y_1$ itself.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (Vanna–Volga (Castagna–Mercurio; Castagna ch. 4)); Castagna ch. 4 (The Volatility Surface)
> Similar: rules/11_fx-smile-greeks.md, Self-check question 5

## greeks

Q: A Garman–Kohlhagen call has vega $\mathcal V=X_0e^{-r_fT}\sqrt T\,n(d_1)$, with $d_{1,2}=\frac{\ln(X_0/K)+(r_d-r_f\pm\frac12\sigma^2)T}{\sigma\sqrt T}$ and $n$ the normal density. What is vanna, $\partial^2V/\partial X_0\partial\sigma$?
- $\text{vanna}=-e^{-r_fT}n(d_1)\frac{d_1}{\sigma}$
- $\text{vanna}=e^{-r_fT}n(d_1)\frac{d_2}{\sigma}$
- $\text{vanna}=-e^{-r_dT}n(d_2)\frac{d_1}{\sigma}$
- $\text{vanna}=-e^{-r_fT}n(d_1)\frac{d_2}{\sigma}$
<!-- YW5zOjM= -->
> $\partial\mathcal V/\partial X_0=e^{-r_fT}\sqrt T\,n(d_1)\big[1-d_1\cdot\frac{1}{\sigma\sqrt T}\big]=e^{-r_fT}n(d_1)\frac{\sigma\sqrt T-d_1}{\sigma}=-e^{-r_fT}n(d_1)\frac{d_2}{\sigma}$. Keeping $d_1$ forgets the "1" from differentiating the $X_0$ prefactor; dropping the minus sign reverses the skew exposure. Vanna proxies risk-reversal exposure.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (FX Greeks (Wystup 1.4.3)); Wystup 1.4.3 (Vanilla Greeks)
> Similar: rules/11_fx-smile-greeks.md, Self-check question 6

Q: A Garman–Kohlhagen option has vega $\mathcal V=X_0e^{-r_fT}\sqrt T\,n(d_1)$, with $\partial d_1/\partial\sigma=-d_2/\sigma$. What is volga, $\partial^2V/\partial\sigma^2$, and which quoted instrument does it proxy?
- $\text{volga}=\mathcal V\frac{d_1d_2}{\sigma}$, the butterfly exposure
- $\text{volga}=-\mathcal V\frac{d_1d_2}{\sigma}$, the butterfly exposure
- $\text{volga}=\mathcal V\frac{d_1+d_2}{\sigma}$, the risk-reversal exposure
- $\text{volga}=\mathcal V\frac{d_1d_2}{\sigma^2}$, the risk-reversal exposure
<!-- YW5zOjA= -->
> Only $n(d_1)$ depends on $\sigma$: $\partial n(d_1)/\partial\sigma=-d_1n(d_1)\partial_\sigma d_1=n(d_1)\frac{d_1d_2}{\sigma}$, so volga $=\mathcal V d_1d_2/\sigma$. Wing options ($d_1d_2>0$) have positive volga, which is why it tracks the butterfly (convexity in vol). The minus-sign version uses $\partial d_1/\partial\sigma$ without its own minus.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (FX Greeks (Wystup 1.4.3)); Wystup 1.4.3 (Vanilla Greeks); Castagna ch. 8 (Risk Management Tools)

Q: Let $C(K)$ be time-$0$ call prices in domestic currency for expiry $T$ and domestic rate $r_d$. Which expression is the risk-neutral density $g(K)$ of $X_T$, and when is the smile free of butterfly arbitrage?
- $g(K)=e^{-r_dT}\,\partial^2C/\partial K^2$, and no butterfly arbitrage iff $g\ge0$ on the grid
- $g(K)=e^{r_fT}\,\partial^2C/\partial K^2$, and no butterfly arbitrage iff $g\ge0$ on the grid
- $g(K)=-e^{r_dT}\,\partial C/\partial K$, and no butterfly arbitrage iff $g\ge0$ on the grid
- $g(K)=e^{r_dT}\,\partial^2C/\partial K^2$, and no butterfly arbitrage iff $g\ge0$ on the grid
<!-- YW5zOjM= -->
> $C(K)=e^{-r_dT}\mathbb E[(X_T-K)^+]$, so $\partial_{KK}C=e^{-r_dT}g(K)$ and $g=e^{r_dT}\partial_{KK}C$ (Breeden–Litzenberger); a negative value means a butterfly with negative price and non-negative payoff. $-e^{r_dT}\partial_KC$ is $\mathbb Q^d(X_T>K)$, a probability, not a density. The discount is in the domestic rate because the call is paid in domestic currency.
> Ref: rules/11_fx-smile-greeks.md, Key concepts (No butterfly arbitrage (DE ch. 9)); Derman–Miller–Park ch. 8–9 (smile facts; no-arbitrage bounds)
> Similar: rules/11_fx-smile-greeks.md, Self-check question 7
