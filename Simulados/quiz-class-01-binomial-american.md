---
quiz: "Class 01 — Binomial Model and American Exercise: derivations"
tags:
  replication: "One-period replication and no-arbitrage"
  trees: "Multi-period trees and CRR/JR parameterisation"
  american: "American exercise and dividends"
---

## replication

Q: In a one-period binomial model the stock goes from $S_0$ to $uS_0$ or $dS_0$, the money market grows by $1+r$, and a claim pays $V_1(H)$ or $V_1(T)$. Matching both payoffs with $\Delta_0$ shares plus cash gives which $\Delta_0$?
- $\Delta_0=\frac{V_1(H)-V_1(T)}{(1+r)(u-d)S_0}$
- $\Delta_0=\frac{V_1(H)-V_1(T)}{(u-d)S_0}$
- $\Delta_0=\frac{V_1(H)+V_1(T)}{(u+d)S_0}$
- $\Delta_0=\frac{\tilde pV_1(H)-\tilde qV_1(T)}{(u-d)S_0}$
<!-- YW5zOjE= -->
> Subtracting the two replication equations $\Delta_0uS_0+(1+r)(X_0-\Delta_0S_0)=V_1(H)$ and the $T$ version kills the cash term, leaving $\Delta_0(u-d)S_0=V_1(H)-V_1(T)$. The $(1+r)$ in the denominator is the tempting error: the cash leg cancels exactly, so no discounting survives in the hedge ratio.
> Ref: rules/01_binomial-american.md, Key concepts (One-period model); Shreve I (S-I) ch. 1

Q: In a one-period binomial model with up factor $u$, down factor $d$ and one-period rate $r$, requiring $S_0=\frac{1}{1+r}\bigl[\tilde p\,uS_0+(1-\tilde p)\,dS_0\bigr]$ gives which risk-neutral up-probability?
- $\tilde p=\frac{u-(1+r)}{u-d}$
- $\tilde p=\frac{1+r-d}{u+d}$
- $\tilde p=\frac{r-d}{u-d}$
- $\tilde p=\frac{1+r-d}{u-d}$
<!-- YW5zOjM= -->
> Solving $1+r=\tilde pu+(1-\tilde p)d$ gives $\tilde p=(1+r-d)/(u-d)$. The first option is $\tilde q=1-\tilde p$, the down-probability, a common swap; $r-d$ drops the 1 in the gross return $1+r$.
> Ref: rules/01_binomial-american.md, Key concepts (One-period model); Shreve I (S-I) ch. 1

Q: A one-period binomial model has $0<d<u$ but $1+r\ge u$. Which trade is an arbitrage, and what happens to $\tilde p=\frac{1+r-d}{u-d}$?
- Short one share and lend $S_0$: payoff $S_0(1+r)-S_1\ge0$, and $\tilde p\ge1$
- Borrow $S_0$ and buy one share: payoff $S_1-S_0(1+r)\ge0$, and $\tilde p\ge1$
- Short one share and lend $S_0$: payoff $S_0(1+r)-S_1\ge0$, and $\tilde p\le0$
- Borrow $S_0$ and buy one share: payoff $S_1-S_0(1+r)\ge0$, and $\tilde p\le0$
<!-- YW5zOjA= -->
> With $1+r\ge u>d$, lending beats the stock in both states, so shorting the stock and lending costs nothing and pays $S_0(1+r-u)\ge0$ or $S_0(1+r-d)>0$. Then $1+r-d\ge u-d$, so $\tilde p\ge1$: no probability in $(0,1)$ exists, which is the no-arbitrage condition $0<d<1+r<u$ failing. Buying the stock on borrowed money pays $S_1-S_0(1+r)\le0$, the wrong side.
> Ref: rules/01_binomial-american.md, Key concepts (No-arbitrage); Shreve I (S-I) ch. 1

## trees

Q: In an $N$-period binomial model with constant one-period rate $r$, real-world measure $\mathbb P$ and risk-neutral measure $\tilde{\mathbb P}$, the backward-induction price of a European claim paying $V_N$ satisfies which identity at time $n$?
- $V_n=\mathbb E_n\bigl[V_N/(1+r)^{N-n}\bigr]$
- $V_n=\tilde{\mathbb E}_n\bigl[V_N/(1+r)^{N}\bigr]$
- $V_n=\tilde{\mathbb E}_n\bigl[V_N/(1+r)^{N-n}\bigr]$
- $V_n=\tilde{\mathbb E}_n\bigl[V_N\bigr]/(1+r)^{n}$
<!-- YW5zOjI= -->
> Each backward step discounts one period under $\tilde p$, so iterating from $N$ to $n$ discounts $N-n$ periods under $\tilde{\mathbb P}$; equivalently $V_n/(1+r)^n$ is a $\tilde{\mathbb P}$-martingale. The real-world expectation is the tempting wrong one: the stock's drift (through $p$) never enters the price.
> Ref: rules/01_binomial-american.md, Key concepts (Multi-period backward induction); Shreve I (S-I) ch. 1

Q: A CRR tree for an index with continuous dividend yield $q$, rate $r$, volatility $\sigma$ and step $\Delta t$ uses $u=e^{\sigma\sqrt{\Delta t}}$, $d=1/u$. Making the one-step risk-neutral growth of the index equal $e^{(r-q)\Delta t}$ gives which $\tilde p$?
- $\tilde p=\frac{e^{(r-q)\Delta t}-d}{u-d}$
- $\tilde p=\frac{e^{r\Delta t}-d}{u-d}$
- $\tilde p=\frac{e^{(r+q)\Delta t}-d}{u-d}$
- $\tilde p=\frac{u-e^{(r-q)\Delta t}}{u-d}$
<!-- YW5zOjA= -->
> Setting $\tilde pu+(1-\tilde p)d=e^{(r-q)\Delta t}$ and solving gives the first option. Dropping $q$ prices the index as if it paid no dividends (the pitfall the rule file names); the last option is the down-probability.
> Ref: rules/01_binomial-american.md, Key concepts (CRR and Jarrow–Rudd parameterisations); Hull 9th Global (HU) ch. 13

Q: A Jarrow–Rudd tree uses $\tilde p=\tfrac12$ and must match the risk-neutral mean $(r-q-\tfrac12\sigma^2)\Delta t$ and variance $\sigma^2\Delta t$ of $\log(S_{t+\Delta t}/S_t)$, where $r$ is the rate, $q$ the yield, $\sigma$ the volatility and $\Delta t$ the step. Which factors $u,d$ do this?
- $u,d=e^{(r-q)\Delta t\pm\sigma\sqrt{\Delta t}}$
- $u,d=e^{(r-q-\sigma^2/2)\Delta t\pm\sigma\sqrt{\Delta t}}$
- $u,d=e^{(r-q-\sigma^2/2)\Delta t\pm\sigma\Delta t}$
- $u,d=e^{(r-q+\sigma^2/2)\Delta t\pm\sigma\sqrt{\Delta t}}$
<!-- YW5zOjE= -->
> With $\tilde p=\tfrac12$ the log-step has mean equal to the common exponent and variance $(\sigma\sqrt{\Delta t})^2$, so the exponent must be $(r-q-\tfrac12\sigma^2)\Delta t$ and the spread $\pm\sigma\sqrt{\Delta t}$. Dropping $-\tfrac12\sigma^2$ matches the drift of $S$, not of $\log S$; a spread of $\sigma\Delta t$ gives variance $O(\Delta t^2)$.
> Ref: rules/01_binomial-american.md, Key concepts (CRR and Jarrow–Rudd parameterisations); Hull 9th Global (HU) ch. 13

## american

Q: In a binomial model with rate $r$, risk-neutral probabilities $\tilde p,\tilde q$, real-world probability $p$ and intrinsic value $G_n$, which backward recursion prices an American claim at node $n<N$?
- $V_n=\max\bigl(G_N,\ \tfrac{1}{1+r}[\tilde pV_{n+1}^H+\tilde qV_{n+1}^T]\bigr)$
- $V_n=\max\bigl(G_n,\ \tfrac{1}{1+r}[pV_{n+1}^H+(1-p)V_{n+1}^T]\bigr)$
- $V_n=\tfrac{1}{1+r}\max\bigl(G_n,\ \tilde pV_{n+1}^H+\tilde qV_{n+1}^T\bigr)$
- $V_n=\max\bigl(G_n,\ \tfrac{1}{1+r}[\tilde pV_{n+1}^H+\tilde qV_{n+1}^T]\bigr)$
<!-- YW5zOjM= -->
> At each node the holder compares exercising now ($G_n$, not discounted) with the risk-neutral discounted continuation value. Comparing with the intrinsic value only at expiry ($G_N$) is the pitfall the rule file warns about; discounting $G_n$ undervalues immediate exercise.
> Ref: rules/01_binomial-american.md, Key concepts (American claims); Shreve I (S-I) ch. 4

Q: Let $V_n$ be the American price in a binomial model with rate $r$ and intrinsic value $G_n$, and let $C_n=\tfrac{1}{1+r}\tilde{\mathbb E}_n[V_{n+1}]$ be the continuation value. Which relation holds for the discounted price under $\tilde{\mathbb P}$?
- $\tilde{\mathbb E}_n\bigl[\tfrac{V_{n+1}}{(1+r)^{n+1}}\bigr]=\tfrac{V_n}{(1+r)^n}$ at every node, as for a European claim
- $\tilde{\mathbb E}_n\bigl[\tfrac{V_{n+1}}{(1+r)^{n+1}}\bigr]\ge\tfrac{V_n}{(1+r)^n}$, strict at the nodes where $G_n>C_n$
- $\tilde{\mathbb E}_n\bigl[\tfrac{V_{n+1}}{(1+r)^{n+1}}\bigr]\le\tfrac{V_n}{(1+r)^n}$, strict at the nodes where $G_n>C_n$
- $\tilde{\mathbb E}_n\bigl[\tfrac{V_{n+1}}{(1+r)^{n+1}}\bigr]\le\tfrac{V_n}{(1+r)^n}$, strict at the nodes where $G_n<C_n$
<!-- YW5zOjI= -->
> $V_n=\max(G_n,C_n)\ge C_n$, and dividing by $(1+r)^n$ turns $C_n$ into the conditional expectation of the next discounted price: a supermartingale. The inequality is strict exactly where $V_n=G_n>C_n$, i.e. where exercise is optimal. The martingale option describes the European claim, which has no exercise choice.
> Ref: rules/01_binomial-american.md, Key concepts (American claims, Snell envelope); Shreve I (S-I) ch. 4

Q: For a non-dividend stock with one-period rate $r>0$, strike $K$, maturity $N$ and European call price $C_n$ at node $n<N$, which chain of inequalities shows that early exercise of the American call is never optimal?
- $C_n\ge S_n-K(1+r)^{N-n}>S_n-K$
- $C_n\ge S_n-K(1+r)^{-(N-n)}>S_n-K$
- $C_n\ge(S_n-K)(1+r)^{-(N-n)}>S_n-K$
- $C_n\le S_n-K(1+r)^{-(N-n)}<S_n-K$
<!-- YW5zOjE= -->
> $C_n\ge\tilde{\mathbb E}_n[(S_N-K)/(1+r)^{N-n}]=S_n-K(1+r)^{-(N-n)}$ because $(x)^+\ge x$ and $S_n/(1+r)^n$ is a $\tilde{\mathbb P}$-martingale; with $r>0$ the discounted strike is below $K$, so the European call strictly exceeds intrinsic value. Discounting the whole intrinsic $(S_n-K)$ gives something smaller than $S_n-K$, so that chain is false.
> Ref: rules/01_binomial-american.md, Key concepts (American claims); Shreve I (S-I) ch. 4

Q: A cash dividend $D$ is paid at $t_D$; the tree is built on $S^*=S-\mathrm{PV}(D)$ with nodes $S^*_0u^jd^{n-j}$, where $S^*_0=S_0-De^{-rt_D}$ and $r$ is the continuous rate. Which stock price is used at a node at time $t_n<t_D$?
- $S^*_0u^jd^{n-j}+De^{-r(t_D-t_n)}$
- $S^*_0u^jd^{n-j}-De^{-r(t_D-t_n)}$
- $S^*_0u^jd^{n-j}+De^{-rt_D}$
- $(S^*_0u^jd^{n-j}+D)\,e^{-r(t_D-t_n)}$
<!-- YW5zOjA= -->
> Before $t_D$ the stock is the escrowed part $S^*$ plus the present value of the dividend still to come, discounted from $t_D$ back to the node's own date $t_n$. Using $e^{-rt_D}$ discounts to time 0 instead of to $t_n$; subtracting double-counts the dividend.
> Ref: rules/01_binomial-american.md, Key concepts (Discrete dividends); Hull 9th Global (HU) ch. 21
