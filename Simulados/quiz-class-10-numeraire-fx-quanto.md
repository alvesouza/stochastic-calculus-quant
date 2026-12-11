---
quiz: "Class 10 — Change of numeraire, FX and quantos: derivations"
tags:
  numeraire: "Change of numeraire and forward measure"
  fx: "FX measures, CIP and Garman–Kohlhagen"
  quanto: "Quantos and the cupom cambial"
---

## numeraire

Q: Let $N$ and $M$ be strictly positive traded numeraires with martingale measures $\mathbb Q^N$ and $\mathbb Q^M$ (prices divided by the numeraire are martingales). Which is the Radon–Nikodým density $\left.d\mathbb Q^N/d\mathbb Q^M\right|_{\mathcal F_T}$?
- $\frac{M_T/M_0}{N_T/N_0}$
- $\frac{N_T/N_0}{M_T/M_0}$
- $\frac{N_T}{M_T}$
- $\frac{N_T/N_0}{M_T/M_0}\exp\!\big(-\tfrac12\int_0^T|\sigma^N_t-\sigma^M_t|^2dt\big)$
<!-- YW5zOjE= -->
> Pricing must agree under both measures: $V_0=M_0\mathbb E^M[V_T/M_T]=N_0\mathbb E^N[V_T/N_T]$ for every payoff, which forces $d\mathbb Q^N/d\mathbb Q^M=(N_T/N_0)/(M_T/M_0)$; it has $\mathbb E^M$-mean one because $N/M$ is a $\mathbb Q^M$-martingale. The inverted ratio is the density in the other direction. The extra exponential double-counts: the ratio of normalised numeraires *is* already the stochastic exponential, compensator included; without the $N_0,M_0$ normalisation the density does not have mean one.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Numeraire change (Shreve II 9.2)); Shreve II ch. 9 (9.2 numéraire)

Q: Under $\tilde{\mathbb P}$ with discount factor $D$ and Brownian motion $\tilde W$, let $d(DN)=DN\,\nu\cdot d\tilde W$ (numeraire $N$ with volatility vector $\nu$) and $d(DS)=DS\,\sigma\cdot d\tilde W$. Under the numeraire measure $\tilde{\mathbb P}^{(N)}$, which dynamics hold for $S/N$?
- $d(S/N)=(S/N)(\sigma+\nu)\cdot d\tilde W^{(N)}$, with $\tilde W^{(N)}_t=\tilde W_t+\int_0^t\nu\,du$
- $d(S/N)=(S/N)(\sigma-\nu)\cdot d\tilde W^{(N)}$, with $\tilde W^{(N)}_t=\tilde W_t+\int_0^t\nu\,du$
- $d(S/N)=(S/N)\big[|\nu|^2dt+(\sigma-\nu)\cdot d\tilde W^{(N)}\big]$, with $\tilde W^{(N)}_t=\tilde W_t-\int_0^t\nu\,du$
- $d(S/N)=(S/N)(\sigma-\nu)\cdot d\tilde W^{(N)}$, with $\tilde W^{(N)}_t=\tilde W_t-\int_0^t\nu\,du$
<!-- YW5zOjM= -->
> The density is $Z_t=\exp(\int\nu\cdot d\tilde W-\frac12\int|\nu|^2)$, so Girsanov gives $\tilde W^{(N)}=\tilde W-\int\nu\,du$. Itô's quotient rule gives $d(S/N)=(S/N)[(\sigma-\nu)\cdot d\tilde W-\nu\cdot(\sigma-\nu)dt]=(S/N)(\sigma-\nu)\cdot d\tilde W^{(N)}$: driftless, with relative volatility $\sigma-\nu$. The $+\int\nu$ shift is the sign error of applying Girsanov in the wrong direction; leaving a drift on $S/N$ contradicts the definition of the numeraire measure.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Numeraire change (Shreve II 9.2)); deck class-10, "Which Brownian motion? Volatility of the numeraire"; Shreve II ch. 9 (9.2 numéraire)

## fx

Q: Let $X_t$ be units of domestic currency per unit of foreign currency, with constant short rates $r_d,r_f$ and bank accounts $B^d_t=e^{r_dt}$, $B^f_t=e^{r_ft}$. Under the domestic risk-neutral measure $\mathbb Q^d$, $X_tB^f_t/B^d_t$ is a martingale. Which dynamics follow for $X$?
- $dX_t/X_t=(r_d-r_f)\,dt+\sigma_X\,dW^d_t$
- $dX_t/X_t=(r_f-r_d)\,dt+\sigma_X\,dW^d_t$
- $dX_t/X_t=(r_d-r_f+\sigma_X^2)\,dt+\sigma_X\,dW^d_t$
- $dX_t/X_t=r_d\,dt+\sigma_X\,dW^d_t$
<!-- YW5zOjA= -->
> The traded asset in domestic units is the foreign bank account $X_tB^f_t$, whose drift must be $r_d$; it earns $r_f$ by itself, so $X$ must drift at $r_d-r_f$. Writing drift $r_d$ for $X$ treats the foreign currency as a non-yielding asset (it is like a stock paying dividend yield $r_f$). The $+\sigma_X^2$ drift is the drift of $X$ under the *foreign* measure.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Domestic and foreign measures (9.3)); Shreve II ch. 9 (9.3 foreign and domestic risk-neutral measures)

Q: Let $X$ (domestic per foreign) satisfy $dX/X=(r_d-r_f)\,dt+\sigma_X\,dW^d$ under $\mathbb Q^d$, with constant $r_d,r_f,\sigma_X$, and let $F=X_0e^{(r_d-r_f)T}$. What is $\mathbb E^d[1/X_T]$?
- $1/F$
- $e^{-\sigma_X^2T}/F$
- $e^{\sigma_X^2T}/F$
- $e^{\sigma_X^2T/2}/F$
<!-- YW5zOjI= -->
> $X_T=F\exp(-\frac12\sigma_X^2T+\sigma_XW^d_T)$, so $1/X_T=F^{-1}\exp(\frac12\sigma_X^2T-\sigma_XW^d_T)$ and $\mathbb E^d[1/X_T]=F^{-1}e^{\frac12\sigma_X^2T}e^{\frac12\sigma_X^2T}=e^{\sigma_X^2T}/F$. The $e^{\sigma_X^2T/2}$ option keeps only the lognormal mean factor and forgets the drift term that $1/X$ inherits. $1/F$ would hold under $\mathbb Q^f$: each currency's forward is unbiased only under its own measure (Siegel's paradox, Jensen), which is not an arbitrage.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Domestic and foreign measures (9.3): Siegel); Shreve II ch. 9 (9.3 foreign and domestic risk-neutral measures)
> Similar: rules/10_numeraire-fx-quanto.md, Self-check question 2

Q: Let $X$ (domestic per foreign) follow $dX/X=(r_d-r_f)\,dt+\sigma_X\,dW^d$ under $\mathbb Q^d$, and let $\mathbb Q^f$ have density $d\mathbb Q^f/d\mathbb Q^d=X_TB^f_T/(X_0B^d_T)$, so $dW^f=dW^d-\sigma_X\,dt$. Which is the drift of $dX/X$ under $\mathbb Q^f$?
- $r_d-r_f-\sigma_X^2$
- $r_f-r_d$
- $r_d-r_f$
- $r_d-r_f+\sigma_X^2$
<!-- YW5zOjM= -->
> Substitute $dW^d=dW^f+\sigma_X\,dt$: $dX/X=(r_d-r_f+\sigma_X^2)\,dt+\sigma_X\,dW^f$. The numeraire $XB^f$ has volatility $\sigma_X$, and switching to it adds $\sigma_X\cdot\sigma_X$ to the drift of $X$. The sign $-\sigma_X^2$ comes from shifting the Brownian motion the wrong way. Consistently, $Y=1/X$ has drift $r_f-r_d$ under $\mathbb Q^f$, the mirror of the domestic result.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Domestic and foreign measures (9.3)); Shreve II ch. 9 (9.3 foreign and domestic risk-neutral measures)
> Similar: rules/10_numeraire-fx-quanto.md, Self-check question 1

Q: With continuously compounded domestic rate $r_d$, spot $X_0$ (domestic per foreign) and forward $F$ for maturity $T$, covered interest parity defines an implied foreign rate. Which expression is it?
- $r_f^{\text{impl}}=r_d+\frac1T\ln(F/X_0)$
- $r_f^{\text{impl}}=r_d-\frac1T\ln(F/X_0)$
- $r_f^{\text{impl}}=\frac1T\ln(F/X_0)-r_d$
- $r_f^{\text{impl}}=r_d-\frac1T\big(F/X_0-1\big)$
<!-- YW5zOjE= -->
> CIP by replication gives $F=X_0e^{(r_d-r_f)T}$, so $\ln(F/X_0)=(r_d-r_f)T$ and $r_f^{\text{impl}}=r_d-\frac1T\ln(F/X_0)$. The plus sign inverts the forward premium: a forward above spot means the foreign rate is *lower*. The $(F/X_0-1)$ version mixes a simple-compounding ratio into a continuously compounded parity. The cross-currency basis is then $r_f^{\text{impl}}-r_f^{\text{OIS}}$.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Covered interest parity); Hull 9th Global 5.10 (currency forwards/futures)

Q: In Garman–Kohlhagen, $C=X_0e^{-r_fT}N(d_1)-Ke^{-r_dT}N(d_2)$ with $d_{1,2}=\frac{\ln(X_0/K)+(r_d-r_f\pm\frac12\sigma^2)T}{\sigma\sqrt T}$. Using $X_0e^{-r_fT}n(d_1)=Ke^{-r_dT}n(d_2)$, what is the foreign rho $\partial C/\partial r_f$?
- $X_0Te^{-r_fT}N(d_1)$
- $-KTe^{-r_dT}N(d_2)$
- $-X_0Te^{-r_fT}N(d_1)$
- $-X_0Te^{-r_fT}N(d_1)+KTe^{-r_dT}N(d_2)$
<!-- YW5zOjI= -->
> Differentiating the explicit $e^{-r_fT}$ gives $-X_0Te^{-r_fT}N(d_1)$. The $d$-terms contribute $X_0e^{-r_fT}n(d_1)\partial_{r_f}d_1-Ke^{-r_dT}n(d_2)\partial_{r_f}d_2$, which vanishes because $\partial_{r_f}d_1=\partial_{r_f}d_2$ and the identity in the stem holds. The last option adds the domestic rho, which comes from $\partial/\partial r_d$, not $r_f$. Note $\rho_f=-TX_0\Delta_S$.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Garman–Kohlhagen); Hull 9th Global 17.2 and 17.5 (currency options)
> Similar: rules/10_numeraire-fx-quanto.md, Self-check question 3

## quanto

Q: A foreign asset $S$ (price in foreign currency, dividend yield $q$) has $dS/S=(r_f-q)\,dt+\sigma_S\,dW^{S,f}$ under $\mathbb Q^f$; $X$ (domestic per foreign) has volatility $\sigma_X$ and $d\langle W^S,W^X\rangle=\rho\,dt$. Which dynamics does $S$ have under the domestic measure $\mathbb Q^d$?
- $dS_t/S_t=(r_f-q-\rho\sigma_S\sigma_X)\,dt+\sigma_S\,dW^{S,d}_t$
- $dS_t/S_t=(r_f-q+\rho\sigma_S\sigma_X)\,dt+\sigma_S\,dW^{S,d}_t$
- $dS_t/S_t=(r_d-q-\rho\sigma_S\sigma_X)\,dt+\sigma_S\,dW^{S,d}_t$
- $dS_t/S_t=(r_d-q)\,dt+\sigma_S\,dW^{S,d}_t$
<!-- YW5zOjA= -->
> Going from $\mathbb Q^f$ to $\mathbb Q^d$ shifts each Brownian motion by its correlation with the numeraire ratio: $dW^{S,f}=dW^{S,d}-\rho\sigma_X\,dt$, so the drift of $S$ becomes $r_f-q-\rho\sigma_S\sigma_X$. $S$ is not a domestic traded asset, so there is no reason for its drift to be $r_d-q$; that would hold for $XS$, the asset converted at the floating rate. The plus sign is the shift in the wrong direction.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Quanto (Hull ch. 30; Wystup 1.7.10)); Hull 9th Global ch. 30 (Convexity, timing and quanto adjustments); Wystup 1.7.10 Quanto Options

Q: A foreign asset has plain forward $F_S=S_0e^{(r_f-q)T}$ and volatility $\sigma_S$. Quote the exchange rate as $Z$ = units of foreign currency per unit of domestic currency, with volatility $\sigma_Z$ and correlation $\rho'$ between $S$ and $Z$. What is the quanto forward of $S_T$ paid in domestic currency at a fixed rate?
- $F_S\,e^{-\rho'\sigma_S\sigma_ZT}$
- $F_S\,e^{-\frac12\rho'\sigma_S\sigma_ZT}$
- $F_S\,e^{+\rho'\sigma_S\sigma_ZT}$
- $S_0\,e^{(r_d-q)T}e^{+\rho'\sigma_S\sigma_ZT}$
<!-- YW5zOjI= -->
> With $X$ = domestic per foreign the quanto forward is $F_Se^{-\rho\sigma_S\sigma_XT}$. Since $Z=1/X$, $\sigma_Z=\sigma_X$ and the correlation flips sign, $\rho'=-\rho$, so the forward becomes $F_Se^{+\rho'\sigma_S\sigma_ZT}$. Keeping the minus sign is exactly the quoting-convention pitfall. The half factor confuses the covariance adjustment with an Itô correction, and $r_d$ does not enter the quanto forward at all.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Quanto: sign check) and Common pitfalls; Hull 9th Global ch. 30 (Convexity, timing and quanto adjustments); Wystup 1.7.10 Quanto Options
> Similar: rules/10_numeraire-fx-quanto.md, Self-check question 4

Q: Onshore CIP in Brazil prices the DOL future as $F_{\text{DOL}}=S\,(1+r_{\text{pre}})^{du/252}/(1+c\,dc/360)$, with $S$ the PTAX spot, $r_{\text{pre}}$ the DI1 rate, $du$ business days, $dc$ calendar days and $c$ the cupom cambial. Which expression recovers $c$?
- $c=\Big(\frac{S\,(1+r_{\text{pre}})^{du/252}}{F_{\text{DOL}}}-1\Big)\frac{360}{dc}$
- $c=\Big(\frac{F_{\text{DOL}}}{S\,(1+r_{\text{pre}})^{du/252}}-1\Big)\frac{360}{dc}$
- $c=\Big(\frac{S\,(1+r_{\text{pre}})^{dc/360}}{F_{\text{DOL}}}-1\Big)\frac{252}{du}$
- $c=\Big(\frac{S\,(1+r_{\text{pre}})^{du/252}}{F_{\text{DOL}}}\Big)^{360/dc}-1$
<!-- YW5zOjA= -->
> Rearranging, $1+c\,dc/360=S(1+r_{\text{pre}})^{du/252}/F_{\text{DOL}}$, and the cupom is linear ACT/360, so $c=(\cdot-1)\,360/dc$. The inverted ratio swaps which leg earns which rate. The third option applies the USD convention to the BRL leg and vice versa; the last compounds the cupom, which the market quotes as simple.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Brazil: the cupom cambial); Carreira–Brostowicz ch. 5 (FX in Brazil; DOL) and ch. 6 (USD onshore rates: DDI, FRC, cupom curve calibration)
> Similar: rules/10_numeraire-fx-quanto.md, Self-check question 5
