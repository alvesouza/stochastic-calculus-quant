---
quiz: "Class 01 — Binomial Model and American Exercise: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: One-period binomial model: the stock goes from $S_0$ to $uS_0$ (state $H$) or $dS_0$ (state $T$), one unit in the money market grows to $1+r$, and a claim pays $V_1(H)$ or $V_1(T)$. How is the no-arbitrage price $V_0$ of the claim defined?
- As $\frac{1}{1+r}[pV_1(H)+(1-p)V_1(T)]$, the discounted payoff averaged under the real probability $p$ of state $H$
- As the initial wealth $X_0$ of a portfolio of $\Delta_0$ shares and $X_0-\Delta_0S_0$ in cash with $X_1=V_1$ in both states $H$ and $T$
- As the initial wealth $X_0$ of a portfolio of $\Delta_0$ shares and $X_0-\Delta_0S_0$ in cash with $\mathbb E[X_1]=\mathbb E[V_1]$ under the real measure
- As the stock leg $\Delta_0S_0$ alone, with $\Delta_0=\frac{V_1(H)-V_1(T)}{(u-d)S_0}$, since the cash leg $X_0-\Delta_0S_0$ nets to zero at time $0$
<!-- YW5zOjE= -->
> The price is defined by replication: the cost of a portfolio whose value equals the payoff in every state. Matching only the real-world mean leaves a residual risk, so no price is forced; using $p$ prices risk incorrectly (the drift never enters); the stock leg alone omits the cash position $X_0-\Delta_0S_0$, which is generally non-zero.
> Ref: rules/01_binomial-american.md, Key concepts (One-period model); Shreve I (S-I) ch. 1, 1.1

Q: Which pair (definition of an arbitrage, no-arbitrage condition of the one-period binomial model with up factor $u$, down factor $d$ and rate $r$) is correct?
- Arbitrage: $X_0=0$ and $\mathbb E[X_1]>0$ under the real measure; the model is arbitrage-free iff $d<u$ and the real probability satisfies $p\in(0,1)$
- Arbitrage: $X_0<0$ and $X_1\ge0$ in every state; the model is arbitrage-free iff the weak chain $0<d\le1+r\le u$ holds
- Arbitrage: $X_0=0$ and $X_1>0$ in every state; the model is arbitrage-free iff the chain $0<d<u<1+r$ holds
- Arbitrage: $X_0=0$, $X_1\ge0$ in every state and $\mathbb P(X_1>0)>0$; the model is arbitrage-free iff $0<d<1+r<u$
<!-- YW5zOjM= -->
> An arbitrage costs nothing, never loses and gains with positive probability. If $d\ge1+r$, borrowing to buy the stock is an arbitrage; if $u\le1+r$, shorting it is. Equality $d=1+r$ is already an arbitrage, so weak inequalities are wrong; a positive expected gain is not riskless; $u<1+r$ is exactly the case where shorting the stock wins.
> Ref: rules/01_binomial-american.md, Key concepts (No-arbitrage); Shreve I (S-I) ch. 1, Theorem 1.1

## formal-setup

Q: In the $N$-period binomial model, $\Omega=\{H,T\}^N$, $\omega=\omega_1\cdots\omega_N$, and $\mathcal F_n$ is the information in the first $n$ tosses. An American holder chooses an exercise time $\tau$. What must $\tau$ satisfy to be admissible?
- $\{\tau=n\}$ is decided by $\omega_1\cdots\omega_n$ only, for every $n$, with $\tau$ valued in $\{0,\dots,N,\infty\}$
- $\{\tau=n\}$ is decided by $\omega_1\cdots\omega_{n+1}$, since settlement of the exercise happens one step after $n$
- $\tau$ is a deterministic date in $\{0,\dots,N\}$ fixed at time $0$, since the holder signs the contract then
- $\{\tau=n\}$ is decided by the terminal price $S_N(\omega)$, since the payoff of the put is $(K-S_N)^+$ at the end
<!-- YW5zOjA= -->
> An exercise rule must be a stopping time: the decision at $n$ uses only $\mathcal F_n$ (no peeking at future tosses). Allowing $\omega_{n+1}$ or $S_N$ lets the holder see the future and overstates the value; restricting to deterministic dates throws away the information the holder legitimately has and understates it.
> Ref: rules/01_binomial-american.md, Key concepts (American claims); Shreve I (S-I) ch. 4, 4.3

Q: In the $N$-period binomial model with rate $r$, risk-neutral measure $\tilde{\mathbb P}$, intrinsic value $G_n$ and $\mathcal S_n$ the stopping times valued in $\{n,\dots,N,\infty\}$, which expression defines the American price $V_n$?
- $V_n=\max_{\tau\in\mathcal S_n}\mathbb E_n\!\left[\mathbb 1_{\{\tau\le N\}}(1+r)^{-(\tau-n)}G_\tau\right]$ under the real measure $\mathbb P$
- $V_n=\tilde{\mathbb E}_n\!\left[\max_{n\le k\le N}(1+r)^{-(k-n)}G_k\right]$, the pathwise best exercise date
- $V_n=\max_{\tau\in\mathcal S_n}\tilde{\mathbb E}_n\!\left[\mathbb 1_{\{\tau\le N\}}(1+r)^{-(\tau-n)}G_\tau\right]$
- $V_n=\max_{\tau\in\mathcal S_n}\tilde{\mathbb E}_n\!\left[\mathbb 1_{\{\tau\le N\}}(1+r)^{-(N-n)}G_\tau\right]$
<!-- YW5zOjI= -->
> The American price is an optimal-stopping problem under the pricing measure, discounting from the exercise date $\tau$. The maximum inside the expectation lets the holder pick the best date after seeing the whole path (a lookback, too valuable); $\mathbb P$ prices with the wrong measure; discounting by $N-n$ ignores when the cash is actually received.
> Ref: rules/01_binomial-american.md, Key concepts (American claims); Shreve I (S-I) ch. 4, Theorem 4.4.2

## conditions

Q: In the $N$-period binomial model, a portfolio holds $\Delta_n$ shares from $n$ to $n+1$ and keeps the rest of its wealth $X_n$ in the money market at rate $r$. Which wealth equation expresses the self-financing condition?
- $X_{n+1}=\Delta_nS_{n+1}+(1+r)X_n$
- $X_{n+1}=\Delta_n(S_{n+1}-S_n)+X_n$
- $X_{n+1}=\Delta_{n+1}S_{n+1}+(1+r)(X_n-\Delta_nS_n)$
- $X_{n+1}=\Delta_nS_{n+1}+(1+r)(X_n-\Delta_nS_n)$
<!-- YW5zOjM= -->
> Self-financing means no cash in or out: the shares bought at $n$ are paid from $X_n$, the remainder $X_n-\Delta_nS_n$ earns $1+r$. The first option counts the money spent on shares twice; the second forgets interest (right only if $r=0$); the third values the new position $\Delta_{n+1}$ that is chosen only after $S_{n+1}$ is seen.
> Ref: rules/01_binomial-american.md, Key concepts (Multi-period backward induction); Shreve I (S-I) ch. 1, 1.2

Q: A CRR tree has step $\Delta t$, factors $u=e^{\sigma\sqrt{\Delta t}}$ and $d=1/u$, rate $r$ and continuous dividend yield $q$. The pricing measure must make the discounted total return of the stock a martingale. Which $\tilde p$ does that condition give?
- $\tilde p=\dfrac{e^{(r-q)\Delta t}-d}{u-d}$
- $\tilde p=\dfrac{e^{r\Delta t}-d}{u-d}$
- $\tilde p=\dfrac{u-e^{(r-q)\Delta t}}{u-d}$
- $\tilde p=\dfrac{e^{(r+q)\Delta t}-d}{u-d}$
<!-- YW5zOjA= -->
> The martingale condition is $\tilde pu+(1-\tilde p)d=e^{(r-q)\Delta t}$: price growth plus dividend yield must earn $r$. Dropping $q$ prices index or FX options as if there were no carry; $\frac{u-e^{(r-q)\Delta t}}{u-d}$ is $\tilde q$, the down probability; $r+q$ has the carry with the wrong sign.
> Ref: rules/01_binomial-american.md, Key concepts (CRR and Jarrow–Rudd parameterisations); Hull (HU) ch. 21, 21.1

## assumptions

Q: The binomial model has two states per step and two traded assets (stock and money market), which makes every claim replicable. Suppose instead a one-period model with three states $uS_0$, $mS_0$, $dS_0$ and $0<d<m<1+r<u$, still with only the stock and the money market. What changes?
- Replication still works with $\Delta_0$ set to the average of the two difference quotients, and the no-arbitrage price $V_0$ stays unique
- Replication gives three equations in two unknowns, so most claims are not replicable and no-arbitrage only bounds $V_0$ in an interval
- No risk-neutral measure exists any more, so the price falls back to the discounted expectation of $V_1$ under the real probabilities
- No-arbitrage fails automatically, because at least one of the three risk-neutral weights must lie outside $(0,1)$ when $m<1+r$
<!-- YW5zOjE= -->
> Two states and two assets give a complete market: the replicating system is square and solvable, so the price is unique. With three states the market is incomplete: risk-neutral measures still exist (no arbitrage holds since $d<1+r<u$) but are not unique, so no-arbitrage gives a price interval rather than a point.
> Ref: rules/01_binomial-american.md, Key concepts (No-arbitrage); Shreve I (S-I) ch. 1, 1.1; Baxter–Rennie (BR) ch. 2

Q: The proof that an American call on a non-dividend stock is never exercised early uses: the payoff $g(x)=(x-K)^+$ is convex with $g(0)=0$, $r\ge0$, and $S_n/(1+r)^n$ is a $\tilde{\mathbb P}$-martingale. Which hypothesis fails when the stock pays a cash dividend, and with what consequence?
- Convexity of $g$ fails, since the dividend shifts the strike to $K+D$, so exercise is optimal at every node
- $g(0)=0$ fails, since the dividend makes $g(0)=D>0$, so the call should be exercised at time $0$
- The martingale property fails, since $S$ drops at the ex-date, so exercise just before it can be optimal
- $r\ge0$ fails, since the dividend acts as a negative rate, so the call becomes worth the same as the put
<!-- YW5zOjI= -->
> The chain $\frac{1}{1+r}\tilde{\mathbb E}_n[g(S_{n+1})]\ge g(\tilde{\mathbb E}_n[\frac{S_{n+1}}{1+r}])=g(S_n)$ needs the discounted price to be a martingale. A dividend makes $\tilde{\mathbb E}_n[S_{n+1}/(1+r)]<S_n$ across the ex-date, so the discounted intrinsic value is no longer a submartingale and exercising just before the dividend can be optimal. The payoff stays convex with $g(0)=0$ and $r$ is unchanged.
> Ref: rules/01_binomial-american.md, Key concepts (American claims); Shreve I (S-I) ch. 4, 4.5; Hull (HU) ch. 21, 21.3

## formal-results

Q: Which is the complete statement of the multi-period replication theorem in the $N$-period binomial model with factors $u,d$ and rate $r$?
- If $0<d<1+r<u$ and $V_N=g(S_N)$ is path-independent, then with $X_0=V_0$ and the recursive $\Delta_n$, $X_N(\omega)=V_N(\omega)$ for every $\omega$
- If $0<d<1+r<u$ and $p=\tilde p$, then with $X_0=V_0$ and the recursive $\Delta_n$, $X_N=V_N$ holds $\mathbb P$-almost surely
- If $0<d<1+r<u$, then for any $\mathcal F_N$-measurable $V_N$, with $X_0=V_0$ and the recursive $\Delta_n$, $X_N(\omega)=V_N(\omega)$ for every $\omega$
- If $0<d<1+r<u$, then for any $\mathcal F_N$-measurable $V_N$, with $X_0=V_0$ and the recursive $\Delta_n$, $\tilde{\mathbb E}[X_N]=\tilde{\mathbb E}[V_N]$
<!-- YW5zOjI= -->
> Replication holds path by path for any payoff that is known at $N$, path-dependent ones included, because each node is a one-period model. Path-independence only buys the recombining $O(N^2)$ implementation; $p$ plays no role; equality in expectation is far weaker than replication and does not force a price.
> Ref: rules/01_binomial-american.md, Key concepts (Multi-period backward induction); Shreve I (S-I) ch. 1, Theorem 1.2.2

Q: In the $N$-period binomial model with rate $r$, let $V_n$ be the American price and $G_n$ the intrinsic value. Which statement characterises the discounted price $V_n/(1+r)^n$ under $\tilde{\mathbb P}$?
- It is the smallest $\tilde{\mathbb P}$-submartingale dominating $G_n/(1+r)^n$, and $\tau^*=\max\{n:V_n=G_n\}$ is optimal
- It is the smallest $\tilde{\mathbb P}$-supermartingale dominating $G_n/(1+r)^n$, and $\tau^*=\min\{n:V_n=G_n\}$ is optimal
- It is a $\tilde{\mathbb P}$-martingale dominating $G_n/(1+r)^n$, and the first time $\tau^*=\min\{n:V_n>G_n\}$ is optimal
- It is the largest $\tilde{\mathbb P}$-supermartingale below $G_n/(1+r)^n$, and holding to $\tau^*=N$ is always optimal
<!-- YW5zOjE= -->
> The discounted American price is the Snell envelope: the smallest supermartingale above the discounted intrinsic value. It falls in expectation exactly at nodes where waiting is suboptimal, which is why it is not a martingale; the first time it touches $G_n$ is an optimal exercise time.
> Ref: rules/01_binomial-american.md, Key concepts (American claims); Shreve I (S-I) ch. 4, 4.4

## empirics

Q: A CRR engine should converge to the Black–Scholes price $C_{BS}$. Let $\varepsilon_N$ be the tree error with $N$ steps. Which test checks convergence correctly?
- Compute $\varepsilon_N$ once at a large $N$; if $|\varepsilon_N|$ is small there, the error is $O(1/N)$ for every larger $N$
- Compute $\varepsilon_N$ on a grid of $N$ and check that $\log|\varepsilon_N|$ has slope near $-\tfrac12$ in $\log N$, the sampling rate
- Compute $\varepsilon_N$ on a grid of $N$ and check that $|\varepsilon_N|$ falls monotonically, step after step, as $N$ rises
- Compute $\varepsilon_N$ on a grid of $N$ of both parities and check a slope near $-1$ of $\log|\varepsilon_N|$ in $\log N$
<!-- YW5zOjM= -->
> The CRR error is $O(1/N)$ with an odd/even oscillation, because the strike sits at a different place relative to the terminal nodes. A single $N$ can look better or worse by luck, and monotone decrease is false by construction; slope $-\tfrac12$ is the Monte Carlo rate, not the tree rate.
> Ref: rules/01_binomial-american.md, Common pitfalls; Hull (HU) ch. 13 appendix and 21.4

Q: To price a vanilla on a CRR tree with inputs $(S_0,K,T,r,q,\sigma)$, which quantities must be estimated from market data, and which may be skipped?
- Estimate $\sigma$, $r$ and $q$ from market quotes; the real drift $\mu$ of the stock may be skipped, since it never enters $\tilde p$
- Estimate $\mu$, $r$ and $q$ from market quotes; the volatility $\sigma$ may be skipped, since $u$ and $d$ only scale the tree
- Estimate $\sigma$ and $\mu$ from returns; the rate $r$ and yield $q$ may be skipped, since $\tilde p\to\tfrac12$ as $\Delta t\to0$
- Estimate $\sigma$, $\mu$ and $r$ from returns; the yield $q$ may be skipped, since it only shifts $S_0$ by a known constant factor
<!-- YW5zOjA= -->
> The tree is pinned down by $\sigma$ (through $u,d$), $r$ and $q$ (through $\tilde p$); the real-world drift and the real probability $p$ never enter the price. $\tilde p\to\tfrac12$ does not remove $r-q$, which still sets the drift of the log price at order $\Delta t$, and $q$ enters $\tilde p$ directly.
> Ref: rules/01_binomial-american.md, Common pitfalls and Key concepts (CRR); Shreve I (S-I) ch. 1, 1.1
