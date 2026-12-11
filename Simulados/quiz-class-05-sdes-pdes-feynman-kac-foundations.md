---
quiz: "Class 05 — SDEs, PDEs and Feynman–Kac: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: Given a Brownian motion $W$ on $(\Omega,\mathcal F,\{\mathcal F_t\},\mathbb P)$ and coefficients $\beta(t,x),\gamma(t,x)$, what is a strong solution of $dX_u=\beta(u,X_u)\,du+\gamma(u,X_u)\,dW_u$, $X_t=x$?
- Any process with the same law as $x+\int_t^T\beta\,du+\int_t^T\gamma\,dW_u$, driven by some Brownian motion built for it
- An adapted process with $X_T=x+\int_t^T\beta(u,X_u)\,du+\int_t^T\gamma(u,X_u)\,dW_u$ for the given $W$
- A deterministic function $x(u)$ solving $\dot x=\beta(u,x)+\gamma(u,x)$, with the noise averaged out
- A transition density $p(t,x;T,y)$ solving $\partial_Tp=-\partial_y(\beta p)+\tfrac12\partial_{yy}(\gamma^2p)$
<!-- YW5zOjE= -->
> A strong solution lives on the given space with the given $W$: it is adapted and satisfies the integral equation path by path. A process built with its own Brownian motion and only matching the law is a weak solution; the Fokker–Planck density describes the law, not the process; dropping the noise solves an ODE.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Existence and uniqueness); Øksendal (ØK) ch. 5, Theorem 5.2.1

Q: Which pair of conditions on $\beta(t,x)$ and $\gamma(t,x)$ guarantees a unique strong solution of $dX=\beta\,dt+\gamma\,dW$ on $[0,T]$ with square-integrable start?
- $|\beta|+|\gamma|\le C$ (bounded) and $\beta,\gamma$ jointly continuous in $(t,x)$ on $[0,T]\times\mathbb R$
- $|\beta|+|\gamma|\le C(1+|x|^2)$ and $\beta,\gamma$ locally Lipschitz in $x$ on bounded sets
- $|\beta|+|\gamma|\le C(1+|x|)$ and $|\beta(s,x)-\beta(t,x)|+|\gamma(s,x)-\gamma(t,x)|\le D|s-t|$
- $|\beta|+|\gamma|\le C(1+|x|)$ and $|\beta(t,x)-\beta(t,y)|+|\gamma(t,x)-\gamma(t,y)|\le D|x-y|$
<!-- YW5zOjM= -->
> Global Lipschitz in $x$ gives uniqueness (a Gronwall argument on the difference of two solutions); linear growth prevents explosion in finite time. Continuity alone gives existence of weak solutions at best; quadratic growth allows blow-up (e.g. $\dot x=x^2$); Lipschitz in $t$ does not control two solutions that differ in $x$.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Existence and uniqueness); Øksendal (ØK) ch. 5, Theorem 5.2.1

## formal-setup

Q: Black–Scholes model with rate $r$, volatility $\sigma$, real drift $\alpha$ and a call with strike $K$ and expiry $T$. Which formulation of the pricing problem is correct?
- $c(t,x)=\mathbb E^{t,x}[e^{-\alpha(T-t)}(S_T-K)^+]$ under $\mathbb P$, with $dS=\alpha S\,dt+\sigma S\,dW$
- $c(0,x)=\tilde{\mathbb E}[e^{-rT}(S_T-K)^+]$ only, with $dS=rS\,dt+\sigma S\,d\tilde W$ and no function of $(t,x)$
- $c(t,x)=\tilde{\mathbb E}^{t,x}[e^{-r(T-t)}(S_T-K)^+]$, with $dS=rS\,dt+\sigma S\,d\tilde W$
- $c(t,x)=\mathbb E^{t,x}[e^{-r(T-t)}(S_T-K)^+]$ under $\mathbb P$, with $dS=\alpha S\,dt+\sigma S\,dW$
<!-- YW5zOjI= -->
> The price is a function of the current state $(t,x)$, computed as a discounted expectation under the pricing measure, where the drift is $r$; Feynman–Kac then gives $c_t+rxc_x+\tfrac12\sigma^2x^2c_{xx}=rc$. Discounting the $\mathbb P$-expectation at $r$ or at $\alpha$ mixes measures; keeping only $t=0$ loses the PDE and the hedge $c_x$.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Feynman–Kac); Shreve II (S-II) ch. 6, 6.4

Q: Let $g(x)=(K-x)^+$ and $\mathcal L_{BS}v=v_t+rxv_x+\tfrac12\sigma^2x^2v_{xx}-rv$. Which system defines the American put value $v(t,x)$?
- $\mathcal L_{BS}v\le0$, $v\ge g$, and $(\mathcal L_{BS}v)(v-g)=0$, with $v(T,\cdot)=g$
- $\mathcal L_{BS}v=0$ on the whole domain and $v\ge g$, with $v(T,\cdot)=g$
- $\mathcal L_{BS}v\ge0$, $v\le g$, and $(\mathcal L_{BS}v)(v-g)=0$, with $v(T,\cdot)=g$
- $\mathcal L_{BS}v\le0$ and $v\ge g$ only, with no third condition and $v(T,\cdot)=g$
<!-- YW5zOjA= -->
> The linear complementarity problem says: the discounted value is a supermartingale ($\mathcal L_{BS}v\le0$), it dominates the payoff, and at every point one of the two holds with equality (continuation or exercise). Without complementarity any larger supersolution qualifies; $\mathcal L_{BS}v=0$ everywhere is the European put, which violates $v\ge g$ deep in the money.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (American put as an LCP); Shreve II (S-II) ch. 8, 8.4

## conditions

Q: The CIR model is $dr=\kappa(\theta-r)\,dt+\sigma\sqrt r\,dW$ with $\kappa,\theta,\sigma>0$. Which condition keeps $r$ strictly positive?
- $\kappa\theta\ge\sigma^2$
- $2\kappa\theta\ge\sigma$
- $\kappa\ge\tfrac12\sigma^2$
- $2\kappa\theta\ge\sigma^2$
<!-- YW5zOjM= -->
> The Feller condition compares the pull away from zero, $\kappa\theta$, with the diffusion near zero, $\tfrac12\sigma^2$. Without it the process touches zero (and is reflected); dimensionally $\sigma$ must enter squared, and $\kappa$ alone ignores the level $\theta$.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Closed forms); Shreve II (S-II) ch. 4, 4.4 (CIR example)

Q: For the perpetual American put in the Black–Scholes model (rate $r$, volatility $\sigma$, strike $K$), with exercise boundary $L_*$, which conditions pin $L_*$ down and what do they give?
- Value matching $v(L_*)=K-L_*$ alone, at any trial boundary, giving $L_*=\dfrac{rK}{r+\sigma^2}$
- Value matching $v(L_*)=K-L_*$ and smooth pasting $v'(L_*)=-1$, giving $L_*=\dfrac{2rK}{2r+\sigma^2}$
- Value matching $v(L_*)=K-L_*$ and smooth pasting $v'(L_*)=0$, giving $L_*=\dfrac{2rK}{2r-\sigma^2}$
- Smooth pasting $v'(L_*)=-1$ alone, with no value matching, giving $L_*=\dfrac{2rK}{\sigma^2}$
<!-- YW5zOjE= -->
> In continuation the ODE is solved by $x^{-2r/\sigma^2}$. Value matching fixes the constant for any trial boundary; smooth pasting (slope $-1$, the payoff's slope) then selects the optimal one, $L_*=\frac{2rK}{2r+\sigma^2}<K$. A slope of $0$ ignores that the payoff $K-x$ has slope $-1$; one condition alone cannot fix two unknowns (the constant and $L_*$).
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (American put as an LCP); Shreve II (S-II) ch. 8, 8.3

## assumptions

Q: The diffusion coefficient of CIR, $\gamma(r)=\sigma\sqrt r$, is not Lipschitz at $0$. What does that change, in theory and in simulation?
- Nothing in theory, since $\sqrt r$ is Lipschitz away from $0$; Euler stays positive if $\Delta t$ is small enough
- The standard theorem fails, so CIR has no unique solution; simulation must use reflection $|\hat r|$ to restore it
- The standard theorem does not apply (uniqueness via Yamada–Watanabe); Euler can go negative, so use full truncation $\hat r^+$
- The standard theorem does not apply, but linear growth still gives it; Euler can go negative, so absorb $\hat r$ at $0$
<!-- YW5zOjI= -->
> The Lipschitz hypothesis is sufficient, not necessary: for CIR uniqueness comes from Yamada–Watanabe-type results. Numerically, a Gaussian Euler increment can push $\hat r$ below zero at any $\Delta t$, and $\sqrt{\hat r}$ then fails; full truncation uses $\hat r^+$ in drift and diffusion while keeping the unclipped state, which has better bias than reflection or absorption.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Existence and uniqueness; Euler and Milstein) and Common pitfalls; Glasserman (GL) ch. 6

Q: Feynman–Kac assumes that $f(t,x)=\mathbb E^{t,x}[e^{-\int_t^Tr\,du}h(X_T)]$ is $C^{1,2}$ and satisfies growth/integrability conditions. What do these assumptions buy?
- They make the PDE solution in that growth class unique, so it equals the expectation
- They make the underlying SDE Markov, so the expectation depends on $(t,x)$ only
- They make the PDE linear, so superposition of payoffs holds for every solution
- They make the generator self-adjoint, so the forward and backward equations coincide
<!-- YW5zOjA= -->
> $C^{1,2}$ lets Itô–Doeblin be applied to $f(t,X_t)$, and growth conditions make the local martingale a true martingale; together they identify the PDE solution with the expectation. Without them the PDE can have other (fast-growing) solutions. The Markov property comes from the SDE itself, and linearity of the PDE does not depend on these conditions.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Feynman–Kac) and Common pitfalls; Shreve II (S-II) ch. 6, 6.4

## formal-results

Q: Which statement of the discounted Feynman–Kac theorem is correct, for $dX=\beta(t,X)\,dt+\gamma(t,X)\,dW$, payoff $h$ and discount rate $r(t,x)$?
- $f=\mathbb E^{t,x}[e^{-\int_t^Tr\,du}h(X_T)]$ solves $f_t+\beta f_x+\tfrac12\gamma^2f_{xx}+rf=0$, $f(T,x)=h(x)$
- $f=\mathbb E^{t,x}[e^{-\int_t^Tr\,du}h(X_T)]$ solves $f_t+\beta f_x+\tfrac12\gamma f_{xx}-rf=0$, $f(T,x)=h(x)$
- $f=\mathbb E^{t,x}[e^{-\int_t^Tr\,du}h(X_T)]$ solves $f_t+\beta f_x+\tfrac12\gamma^2f_{xx}-rf=0$, $f(T,x)=h(x)$
- $f=\mathbb E^{t,x}[e^{-\int_t^Tr\,du}h(X_T)]$ solves $f_t+\beta f_x+\tfrac12\gamma^2f_{xx}-rf=0$, $f(0,x)=h(x)$
<!-- YW5zOjI= -->
> $e^{-\int_0^tr}f(t,X_t)$ is a martingale, so its $dt$ term $-rf+f_t+\beta f_x+\tfrac12\gamma^2f_{xx}$ vanishes. The generator carries $\gamma^2$ (from $dX\,dX$), discounting gives $-rf$, and the condition is terminal: the payoff is known at $T$ and the PDE runs backward.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Feynman–Kac); Shreve II (S-II) ch. 6, Theorem 6.4.3

Q: With step $h$, strong order $p_s$ means $\mathbb E|X_T-\hat X_T|\le Ch^{p_s}$ and weak order $p_w$ means $|\mathbb Ef(X_T)-\mathbb Ef(\hat X_T)|\le Ch^{p_w}$ for smooth $f$. Under smoothness, which orders hold?
- Euler $p_s=1,\ p_w=1$; Milstein $p_s=1,\ p_w=2$
- Euler $p_s=\tfrac12,\ p_w=1$; Milstein $p_s=1,\ p_w=1$
- Euler $p_s=\tfrac12,\ p_w=\tfrac12$; Milstein $p_s=1,\ p_w=1$
- Euler $p_s=\tfrac12,\ p_w=1$; Milstein $p_s=1,\ p_w=2$
<!-- YW5zOjE= -->
> The Milstein correction $\tfrac12\gamma\gamma_x h(Z^2-1)$ fixes the pathwise error and raises strong order to $1$, but adds nothing to weak order, which is already $1$ for Euler. Hence for plain prices Milstein buys nothing; it matters for pathwise quantities (path-dependent payoffs, pathwise Greeks, multilevel MC).
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Euler and Milstein); Glasserman (GL) ch. 6

## empirics

Q: A lab measures the strong error of Euler for GBM, $\mathbb E|S_T-\hat S_T|$, at several steps $h$ and fits the slope of $\log$ error on $\log h$. Which design is correct?
- Draw fresh normals for the exact $S_T$ at each $h$, so that the comparison is unbiased, and expect slope $\tfrac12$ in $h$
- Use the same paths at each $h$ but fit the slope even where the Monte Carlo error exceeds the bias, and expect slope $1$
- Use one simulated path per $h$, since strong error is a pathwise notion, and expect slope $\tfrac12$ from that single path
- Sum fine increments into coarse ones (same path at every $h$), keep MC error well below the bias, expect slope $\tfrac12$
<!-- YW5zOjM= -->
> Strong error compares paths, so exact and approximate solutions must share the Brownian increments (coarse increments are sums of fine ones). Fresh normals measure the spread of two independent draws, which does not shrink with $h$; slopes fitted where statistical error dominates are flat and wrong; one path gives no expectation at all.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Euler and Milstein) and Common pitfalls; Glasserman (GL) ch. 6

Q: A Crank–Nicolson solver for the Black–Scholes call is tested against the closed form on grids $(\Delta\tau,\Delta S)$. Which test is correct?
- Refine $\Delta\tau$ and $\Delta S$ together, with a few Rannacher steps and $K$ on a node, and check a slope near $2$
- Refine only $\Delta\tau$ at fixed $\Delta S$, and check a slope near $2$ in $\Delta\tau$ whatever the spatial error
- Refine both, start with plain CN steps and $K$ anywhere, and accept a slope near $1$ as the effect of the payoff kink
- Refine both, but first raise $\Delta\tau$ until $\Delta\tau>\Delta S^2/\sigma^2$, the condition CN needs for stability
<!-- YW5zOjA= -->
> CN has error $O(\Delta\tau^2+\Delta S^2)$, so both steps must shrink together to see slope $2$; at fixed $\Delta S$ the spatial error floors the curve. The kink of the payoff causes oscillations unless damped by Rannacher steps and the strike is placed on a node or midway. CN is unconditionally stable; $\Delta\tau\le\Delta S^2/\sigma^2$-type bounds are for the explicit scheme.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Crank–Nicolson) and Common pitfalls; Hull (HU) 21.8; Duffy (DU) ch. 20–21
