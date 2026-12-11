---
quiz: "Class 02 — Probability, Martingales and the Implied Rate: derivations"
tags:
  cond-exp: "Conditional expectation and martingales"
  measure: "Change of measure and state prices"
  parity: "Put–call parity, boxes and implied rates"
---

## cond-exp

Q: Let $X$ be $\mathcal G$-measurable and $Y$ be independent of $\mathcal G$, both square-integrable. What is $\mathbb E[XY+Y^2\mid\mathcal G]$?
- $\mathbb EX\,\mathbb EY+\mathbb E[Y^2]$
- $X\,\mathbb EY+(\mathbb EY)^2$
- $X\,\mathbb EY+\mathbb E[Y^2]$
- $XY+\mathbb E[Y^2]$
<!-- YW5zOjI= -->
> Taking out what is known gives $\mathbb E[XY\mid\mathcal G]=X\,\mathbb E[Y\mid\mathcal G]$, and independence turns $\mathbb E[Y\mid\mathcal G]$ into $\mathbb EY$ and $\mathbb E[Y^2\mid\mathcal G]$ into $\mathbb E[Y^2]$. Replacing $X$ by $\mathbb EX$ treats the conditional expectation as a number rather than a $\mathcal G$-measurable random variable; $(\mathbb EY)^2$ confuses $\mathbb E[Y^2]$ with the squared mean.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Conditional expectation); Shreve II (S-II) ch. 2

Q: Let $M_n=\sum_{k\le n}X_k$ be a symmetric random walk with i.i.d. steps $X_k=\pm1$ (probability $\tfrac12$ each) and natural filtration $\mathcal F_n$. Computing $\mathbb E[M_{n+1}^2\mid\mathcal F_n]$ shows which process is a martingale?
- $M_n^2-n$
- $M_n^2-n^2$
- $M_n^2+n$
- $M_n^3-n$
<!-- YW5zOjA= -->
> $\mathbb E[(M_n+X_{n+1})^2\mid\mathcal F_n]=M_n^2+2M_n\mathbb EX_{n+1}+\mathbb EX_{n+1}^2=M_n^2+1$, so $M_n^2$ gains exactly 1 per step and $M_n^2-n$ is a martingale. $M_n^2-n^2$ would need a compensator growing by $2n+1$ per step, which is wrong.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Martingales); Shreve I (S-I) ch. 5

Q: For $X\in L^2(\mathcal F)$ and a sub-$\sigma$-algebra $\mathcal G\subseteq\mathcal F$, which orthogonality condition characterises $\mathbb E[X\mid\mathcal G]$ as the projection that minimises $\mathbb E[(X-Y)^2]$ over $\mathcal G$-measurable $Y$?
- $\mathbb E\bigl[(X-\mathbb E[X\mid\mathcal G])\,X\bigr]=0$ for every $X\in L^2(\mathcal F)$
- $\mathbb E\bigl[(X-\mathbb E[X\mid\mathcal G])^2\bigr]=0$ for every $X\in L^2(\mathcal F)$
- $\mathbb E\bigl[(X-\mathbb E[X\mid\mathcal G])\,Y\bigr]=0$ for every $Y\in L^2(\mathcal F)$
- $\mathbb E\bigl[(X-\mathbb E[X\mid\mathcal G])\,Y\bigr]=0$ for every $Y\in L^2(\mathcal G)$
<!-- YW5zOjM= -->
> The error $X-\mathbb E[X\mid\mathcal G]$ is orthogonal to the subspace $L^2(\mathcal G)$ onto which we project; that follows from partial averaging plus taking out what is known. Orthogonality to all of $L^2(\mathcal F)$ would force the error to be zero, i.e. $X$ itself $\mathcal G$-measurable.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Conditional expectation, $L^2$ projection); Arguin (AR) 4.2

## measure

Q: Let $Z\ge0$ with $\mathbb EZ=1$ define $\tilde{\mathbb P}(A)=\mathbb E[Z\mathbb 1_A]$, and let $Z_t=\mathbb E[Z\mid\mathcal F_t]$. For $s\le t$ and an $\mathcal F_t$-measurable $Y$, which formula gives $\tilde{\mathbb E}[Y\mid\mathcal F_s]$?
- $Z_s\,\mathbb E[YZ_t\mid\mathcal F_s]$
- $\frac{1}{Z_s}\,\mathbb E[YZ_t\mid\mathcal F_s]$
- $\mathbb E[YZ_t\mid\mathcal F_s]$
- $\frac{1}{Z_t}\,\mathbb E[YZ_s\mid\mathcal F_s]$
<!-- YW5zOjE= -->
> Check partial averaging: for $A\in\mathcal F_s$, $\tilde{\mathbb E}[\mathbb 1_AY]=\mathbb E[\mathbb 1_AYZ_t]$, and the candidate $\frac{1}{Z_s}\mathbb E[YZ_t\mid\mathcal F_s]$ integrates under $\tilde{\mathbb P}$ to the same value because its $\tilde{\mathbb P}$-weight on $\mathcal F_s$ is $Z_s$. Omitting $1/Z_s$ forgets to renormalise by the density already revealed at time $s$.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Change of measure); Shreve II (S-II) 1.6

Q: In an $N$-period binomial model with rate $r$, let $Z(\omega)=\tilde{\mathbb P}(\omega)/\mathbb P(\omega)$. Which state-price density $\zeta$ prices every claim $V_N$ by $V_0=\mathbb E[\zeta V_N]$ under the real-world $\mathbb P$?
- $\zeta=Z/(1+r)^N$
- $\zeta=Z\,(1+r)^N$
- $\zeta=1/[Z\,(1+r)^N]$
- $\zeta=\tilde{\mathbb P}(\omega)/(1+r)^N$
<!-- YW5zOjA= -->
> $V_0=\tilde{\mathbb E}[V_N/(1+r)^N]=\mathbb E[ZV_N/(1+r)^N]$, so $\zeta=Z/(1+r)^N$. The last option is the Arrow–Debreu state price itself, which prices by a plain sum over states, not by an expectation under $\mathbb P$; using it inside $\mathbb E$ multiplies by $\mathbb P(\omega)$ twice.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (State prices); Shreve I (S-I) ch. 3

Q: In a two-period binomial model with real-world up-probability $p$ ($q=1-p$) and risk-neutral up-probability $\tilde p$ ($\tilde q=1-\tilde p$), $Z_2(\omega)=\tilde{\mathbb P}(\omega)/\mathbb P(\omega)$. What is $Z_1(H)=\mathbb E_1[Z_2](H)$ after a head on the first toss?
- $(\tilde p/p)^2$
- $p/\tilde p$
- $\tilde p/p$
- $\tilde p/q$
<!-- YW5zOjI= -->
> $\mathbb E_1[Z_2](H)=p\,\frac{\tilde p^2}{p^2}+q\,\frac{\tilde p\tilde q}{pq}=\frac{\tilde p(\tilde p+\tilde q)}{p}=\frac{\tilde p}{p}$: the density process only reflects the tosses revealed so far. $(\tilde p/p)^2$ is $Z_2(HH)$, the value at the end of a particular path, not its conditional average.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Change of measure, State prices); Shreve I (S-I) ch. 3

## parity

Q: Across strikes $K_i$ of one European expiry $T$, the parity regression is $C_i-P_i=\alpha-\beta K_i+\varepsilon_i$. Which estimates of the discount factor, the forward and the continuously compounded rate follow?
- $\hat D=\hat\beta$, $\hat F=\hat\alpha\hat\beta$, $\hat r_T=-\ln\hat\beta/T$
- $\hat D=\hat\alpha$, $\hat F=\hat\beta/\hat\alpha$, $\hat r_T=-\ln\hat\alpha/T$
- $\hat D=\hat\beta$, $\hat F=\hat\alpha/\hat\beta$, $\hat r_T=\ln\hat\beta/T$
- $\hat D=\hat\beta$, $\hat F=\hat\alpha/\hat\beta$, $\hat r_T=-\ln\hat\beta/T$
<!-- YW5zOjM= -->
> Parity $C-P=D(T)F-D(T)K$ makes the slope $\beta=D(T)$ and the intercept $\alpha=D(T)F$, so $F=\alpha/\beta$ and $D=e^{-rT}$ gives $r_T=-\ln D/T$. Dropping the minus sign returns a negative rate whenever $D<1$.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Put–call parity); Hull 9th Global (HU) ch. 11

Q: The implied rate is $\hat r_T=-\ln\hat\beta/T$, where $\hat\beta$ is the estimated discount factor with standard error $\mathrm{se}(\hat\beta)$. What does the delta method give for $\mathrm{se}(\hat r_T)$?
- $\mathrm{se}(\hat\beta)\,\hat\beta/T$
- $\mathrm{se}(\hat\beta)/(\hat\beta T)$
- $\mathrm{se}(\hat\beta)/T$
- $\mathrm{se}(\hat\beta)/(\hat\beta^2T)$
<!-- YW5zOjE= -->
> $|d\hat r_T/d\hat\beta|=1/(\hat\beta T)$, so $\mathrm{se}(\hat r_T)\approx\mathrm{se}(\hat\beta)/(\hat\beta T)$. Dividing by $T$ alone ignores the derivative of the logarithm; it is close only when $\hat\beta\approx1$.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Put–call parity, delta method); Hull 9th Global (HU) ch. 11

Q: A box on strikes $K_1<K_2$ with expiry $T$ is a long call spread plus a long put spread, built from European calls $C(K)$ and puts $P(K)$. Which price $B$ and which continuously compounded box rate are correct?
- $B=[C(K_1)-C(K_2)]-[P(K_1)-P(K_2)]$, $r=-\tfrac1T\ln\tfrac{B}{K_2-K_1}$
- $B=[C(K_1)-C(K_2)]+[P(K_1)-P(K_2)]$, $r=-\tfrac1T\ln\tfrac{B}{K_2-K_1}$
- $B=[C(K_1)-C(K_2)]-[P(K_1)-P(K_2)]$, $r=\tfrac1T\ln\tfrac{B}{K_2-K_1}$
- $B=[C(K_2)-C(K_1)]-[P(K_2)-P(K_1)]$, $r=-\tfrac1T\ln\tfrac{B}{K_2-K_1}$
<!-- YW5zOjA= -->
> The long put spread is $P(K_2)-P(K_1)=-[P(K_1)-P(K_2)]$, and the combined payoff is $K_2-K_1$ in every state, so $B=D(T)(K_2-K_1)$ and $r=-\tfrac1T\ln\frac{B}{K_2-K_1}$. Adding $P(K_1)-P(K_2)$ sells the put spread instead, and the payoff is no longer constant.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Box spread); Passarelli (PA) ch. 9

Q: A money-market rate $R$ is quoted simple ACT/360 over a period of $d$ calendar days. To compare it with an option-implied rate, you convert it to a continuously compounded ACT/365 rate. Which expression is correct?
- $\frac{360}{d}\ln\bigl(1+R\,\tfrac{d}{365}\bigr)$
- $\frac{365}{d}\ln\bigl(1+R\,\tfrac{d}{365}\bigr)$
- $\frac{365}{d}\ln\bigl(1+R\,\tfrac{d}{360}\bigr)$
- $\frac{365}{360}\ln\bigl(1+R\,\tfrac{d}{360}\bigr)$
<!-- YW5zOjI= -->
> The growth factor over the period is $1+R\,d/360$ (ACT/360 simple accrual), and a continuous ACT/365 rate $r_c$ must give $e^{r_c\,d/365}$, so $r_c=\frac{365}{d}\ln(1+R\,d/360)$. Swapping 360 and 365 is the classic basis error, worth several bp on its own.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Box spread: convert all rates to the same basis); NY Fed SOFR reference-rate page
