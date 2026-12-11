---
quiz: "Class 05 — SDEs, PDEs and Feynman–Kac: derivations"
tags:
  sde: "SDE solutions and transition laws"
  fk: "Generator and Feynman–Kac"
  numerics: "Euler/Milstein, finite differences and the American LCP"
---

## sde

Q: An Ornstein–Uhlenbeck process solves $dX_t=\kappa(\theta-X_t)\,dt+\sigma\,dW_t$ with $\kappa>0$, long-run level $\theta$ and volatility $\sigma$. What is the law of $X_t$ given $X_0$?
- $N\bigl(\theta+(X_0-\theta)e^{-\kappa t},\ \tfrac{\sigma^2}{\kappa}(1-e^{-\kappa t})\bigr)$
- $N\bigl(\theta+(X_0-\theta)e^{-\kappa t},\ \tfrac{\sigma^2}{2\kappa}(1-e^{-2\kappa t})\bigr)$
- $N\bigl(X_0e^{-\kappa t},\ \tfrac{\sigma^2}{2\kappa}(1-e^{-2\kappa t})\bigr)$
- $N\bigl(\theta+(X_0-\theta)e^{-\kappa t},\ \sigma^2t\bigr)$
<!-- YW5zOjE= -->
> From $X_t=\theta+(X_0-\theta)e^{-\kappa t}+\sigma\int_0^te^{-\kappa(t-u)}dW_u$, the isometry gives variance $\sigma^2\int_0^te^{-2\kappa(t-u)}du=\tfrac{\sigma^2}{2\kappa}(1-e^{-2\kappa t})$. The $e^{-\kappa t}$ variant integrates the kernel instead of its square; $X_0e^{-\kappa t}$ is the mean only when $\theta=0$.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Closed forms); Shreve II (S-II) 6.2

Q: A CIR rate follows $dr_t=\kappa(\theta-r_t)\,dt+\sigma\sqrt{r_t}\,dW_t$, and $r_t$ given $r_0$ is a scaled non-central $\chi^2$ with $4\kappa\theta/\sigma^2$ degrees of freedom. Which Feller condition keeps $r$ strictly positive, written both ways?
- $\kappa\theta\ge\sigma^2$, i.e. $4\kappa\theta/\sigma^2\ge4$
- $2\kappa\theta\ge\sigma^2$, i.e. $4\kappa\theta/\sigma^2\ge1$
- $4\kappa\theta\ge\sigma^2$, i.e. $4\kappa\theta/\sigma^2\ge1$
- $2\kappa\theta\ge\sigma^2$, i.e. $4\kappa\theta/\sigma^2\ge2$
<!-- YW5zOjM= -->
> Feller is $2\kappa\theta\ge\sigma^2$, which multiplied by $2/\sigma^2$ is exactly "degrees of freedom $\ge2$" (a squared Bessel process of dimension $\ge2$ does not hit 0). The second option writes the right inequality but translates it wrongly, which is the check that catches it.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Closed forms, CIR); Shreve II (S-II) 6.2

## fk

Q: Under Vasicek, $dr_t=\kappa(\theta-r_t)\,dt+\sigma\,dW_t$, and the zero-coupon bond is $P(t,r)=\mathbb E^{t,r}\bigl[e^{-\int_t^Tr_u\,du}\bigr]$. Which PDE and terminal condition does Feynman–Kac give?
- $P_t+\kappa(\theta-r)P_r+\tfrac12\sigma^2P_{rr}-rP=0$, $P(T,r)=1$
- $P_t+\kappa(\theta-r)P_r+\tfrac12\sigma^2P_{rr}=0$, $P(T,r)=1$
- $P_t+\kappa(\theta-r)P_r+\tfrac12\sigma^2r^2P_{rr}-rP=0$, $P(T,r)=1$
- $P_t+\kappa(\theta-r)P_r+\sigma^2P_{rr}-rP=0$, $P(T,r)=1$
<!-- YW5zOjA= -->
> The generator of the Vasicek SDE is $\kappa(\theta-r)\partial_r+\tfrac12\sigma^2\partial_{rr}$, and the state-dependent discount adds $-rP$; the payoff is $h\equiv1$. Omitting $-rP$ prices the undiscounted payoff; $\sigma^2r^2$ is the GBM-style diffusion, not Vasicek's constant one.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Feynman–Kac); Shreve II (S-II) 6.4

Q: Under the risk-neutral measure an index follows $dS=(r-q)S\,dt+\sigma S\,dW$ with rate $r$, yield $q$ and volatility $\sigma$, and $V(t,S)=\mathbb E^{t,S}[e^{-r(T-t)}h(S_T)]$. Which PDE does Feynman–Kac give for $V$?
- $V_t+(r-q)SV_S+\tfrac12\sigma^2S^2V_{SS}-(r-q)V=0$
- $V_t+rSV_S+\tfrac12\sigma^2S^2V_{SS}-(r-q)V=0$
- $V_t+(r-q)SV_S+\tfrac12\sigma^2S^2V_{SS}-rV=0$
- $V_t+(r-q)SV_S+\tfrac12\sigma^2SV_{SS}-rV=0$
<!-- YW5zOjI= -->
> Feynman–Kac uses the SDE's drift $\beta=(r-q)x$ and diffusion $\gamma=\sigma x$ in the generator, and the discount rate $r$ in the $-rV$ term; the yield enters only the drift. Discounting at $r-q$ mixes the asset's carry with the cash rate; $\tfrac12\sigma^2S$ forgets that $\gamma^2=\sigma^2S^2$.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Feynman–Kac); Shreve II (S-II) 6.4

Q: Let $X$ solve $dX=\beta(t,X)\,dt+\gamma(t,X)\,dW$, $r(t,x)$ be a discount rate and $f(t,x)=\mathbb E^{t,x}\bigl[e^{-\int_t^Tr\,du}h(X_T)\bigr]$. The proof of Feynman–Kac sets the $dt$ coefficient of $d\bigl(e^{-\int_0^tr_u\,du}f(t,X_t)\bigr)$ to zero. What is that coefficient?
- $e^{-\int_0^tr_u\,du}\bigl(f_t+\beta f_x+\tfrac12\gamma^2f_{xx}\bigr)$
- $e^{-\int_0^tr_u\,du}\bigl(f_t+\beta f_x+\tfrac12\gamma^2f_{xx}+rf\bigr)$
- $e^{-\int_0^tr_u\,du}\bigl(f_t+\beta f_x+\tfrac12\gamma f_{xx}-rf\bigr)$
- $e^{-\int_0^tr_u\,du}\bigl(f_t+\beta f_x+\tfrac12\gamma^2f_{xx}-rf\bigr)$
<!-- YW5zOjM= -->
> The product rule gives $-r\,e^{-\int r}f\,dt$ from the discount factor plus $e^{-\int r}df$, and Itô on $f$ contributes $f_t+\beta f_x+\tfrac12\gamma^2f_{xx}$; the process is a martingale, so the sum must vanish. The $+rf$ option differentiates $e^{-\int r}$ with the wrong sign.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Feynman–Kac, proof idea); Shreve II (S-II) 6.4

## numerics

Q: For GBM, $dX=\mu X\,dt+\sigma X\,dW$, the Milstein scheme adds $\tfrac12\gamma\gamma_x\,h\,(Z_{k+1}^2-1)$ to the Euler step of size $h$, where $\gamma(x)$ is the diffusion coefficient. What is that correction?
- $\tfrac12\sigma\hat X_k\,h\,(Z_{k+1}^2-1)$
- $\tfrac12\sigma^2\hat X_k\,h\,(Z_{k+1}^2-1)$
- $\tfrac12\sigma^2\hat X_k^2\,h\,(Z_{k+1}^2-1)$
- $\tfrac12\sigma^2\hat X_k\,\sqrt h\,(Z_{k+1}^2-1)$
<!-- YW5zOjE= -->
> With $\gamma=\sigma x$, $\gamma\gamma_x=\sigma x\cdot\sigma=\sigma^2x$. The correction comes from $\tfrac12\gamma\gamma_x[(\Delta W)^2-h]$ and $(\Delta W)^2=hZ^2$, so it scales with $h$, not $\sqrt h$; $\hat X_k^2$ squares $\gamma$ instead of multiplying it by its derivative.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Euler and Milstein); Glasserman (GL) ch. 6

Q: For an SDE with smooth coefficients discretised with step $h$, which strong orders ($\mathbb E|X_T-\hat X_T|$) and weak orders ($|\mathbb Ef(X_T)-\mathbb Ef(\hat X_T)|$) hold for Euler and Milstein?
- Euler $O(h)$ strong, $O(h^{1/2})$ weak; Milstein $O(h)$ strong, $O(h^2)$ weak
- Euler $O(h^{1/2})$ strong, $O(h^{1/2})$ weak; Milstein $O(h)$ strong, $O(h)$ weak
- Euler $O(h^{1/2})$ strong, $O(h)$ weak; Milstein $O(h)$ strong, $O(h)$ weak
- Euler $O(h^{1/2})$ strong, $O(h)$ weak; Milstein $O(h)$ strong, $O(h^2)$ weak
<!-- YW5zOjI= -->
> Euler's pathwise error is driven by the neglected $\tfrac12\gamma\gamma_x[(\Delta W)^2-h]$ terms of size $O(h)$ per step with mean zero, which add up to $O(h^{1/2})$; in expectation they cancel, so the weak order is 1. Milstein removes that term and lifts the strong order to 1, but its weak order stays 1.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Euler and Milstein); Glasserman (GL) ch. 6

Q: The Black–Scholes PDE is solved in $\tau=T-t$ and $x=\ln S$ with steps $\Delta\tau,\Delta x$ and volatility $\sigma$. Which stability condition for the explicit scheme and which Crank–Nicolson error (smooth data) are correct?
- explicit needs $\Delta\tau\le\Delta x^2/\sigma^2$; CN error $O(\Delta\tau^2+\Delta x^2)$
- explicit needs $\Delta\tau\le\Delta x/\sigma$; CN error $O(\Delta\tau^2+\Delta x^2)$
- explicit needs $\Delta\tau\le\Delta x^2/\sigma^2$; CN error $O(\Delta\tau+\Delta x^2)$
- explicit needs $\Delta\tau\le\sigma^2\Delta x^2$; CN error $O(\Delta\tau^2+\Delta x)$
<!-- YW5zOjA= -->
> The diffusion term $\tfrac12\sigma^2\partial_{xx}$ limits the explicit step to $\Delta\tau\lesssim\Delta x^2/\sigma^2$ (a parabolic CFL condition), while CN ($\theta=\tfrac12$) is unconditionally stable and second order in both steps. $\Delta x/\sigma$ is the hyperbolic (advection) form; $O(\Delta\tau)$ is the fully implicit scheme's error.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (Crank–Nicolson); Hull 9th Global (HU) 21.8

Q: For an American put with payoff $g=(K-S)^+$, Black–Scholes operator $\mathcal LV=rSV_S+\tfrac12\sigma^2S^2V_{SS}-rV$ and exercise boundary $S^*(t)$, which linear complementarity problem and boundary condition are correct?
- $V_t+\mathcal LV\ge0$, $V\ge g$, $(V_t+\mathcal LV)(V-g)=0$, and $V_S(t,S^*)=-1$
- $V_t+\mathcal LV\le0$, $V\ge g$, $(V_t+\mathcal LV)(V-g)=0$, and $V_S(t,S^*)=-1$
- $V_t+\mathcal LV\le0$, $V\le g$, $(V_t+\mathcal LV)(V-g)=0$, and $V_S(t,S^*)=-1$
- $V_t+\mathcal LV\le0$, $V\ge g$, $(V_t+\mathcal LV)(V-g)=0$, and $V_S(t,S^*)=0$
<!-- YW5zOjE= -->
> The discounted price is a supermartingale, so its drift $V_t+\mathcal LV$ is $\le0$; the price dominates intrinsic value, and in each region one of the two holds with equality. Smooth fit matches the slope of $K-S$, which is $-1$; a zero slope would describe the far-field of the put, not the exercise boundary.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (American put as an LCP); Shreve II (S-II) ch. 8, 8.4

Q: At each time step the discrete American put solves $Au\ge b$, $u\ge g$, $(Au-b)^\top(u-g)=0$. If $y_i$ is the Gauss–Seidel value for node $i$ and $\omega$ the relaxation factor, which projected SOR update is correct?
- $u_i\leftarrow\max\bigl(g_i,\ y_i+\omega(u_i-y_i)\bigr)$
- $u_i\leftarrow\min\bigl(g_i,\ u_i+\omega(y_i-u_i)\bigr)$
- $u_i\leftarrow\max\bigl(g_i,\ u_i\bigr)+\omega(y_i-u_i)$
- $u_i\leftarrow\max\bigl(g_i,\ u_i+\omega(y_i-u_i)\bigr)$
<!-- YW5zOjM= -->
> PSOR takes the over-relaxed step from $u_i$ toward the Gauss–Seidel value and then projects onto $u\ge g$, so the max wraps the whole relaxed value. Projecting before relaxing can leave $u_i<g_i$; a min enforces the wrong constraint.
> Ref: rules/05_sdes-pdes-feynman-kac.md, Key concepts (American put as an LCP, PSOR); Shreve II (S-II) ch. 8, 8.4
