---
quiz: "Class 04 — Itô Calculus: derivations"
tags:
  integral: "Itô integral, isometry and evaluation point"
  ito-formula: "Itô–Doeblin formula in one dimension"
  multi: "Several dimensions, Lévy and martingale representation"
---

## integral

Q: Let $W$ be a standard Brownian motion and $I_T=\int_0^TW_t\,dW_t$ the Itô integral. What does the Itô isometry give for $\mathbb E[I_T^2]$?
- $\tfrac12T^2$
- $\int_0^TW_t^2\,dt$
- $T$
- $\tfrac13T^3$
<!-- YW5zOjA= -->
> The isometry gives $\mathbb E[I_T^2]=\mathbb E\int_0^TW_t^2\,dt=\int_0^Tt\,dt=\tfrac12T^2$. $\int_0^TW_t^2\,dt$ is the quadratic variation $[I,I]_T$, a random variable; confusing it with the second moment is the pitfall the rule file names.
> Ref: rules/04_ito-calculus.md, Key concepts (Properties, Itô isometry); Shreve II (S-II) ch. 4, 4.2–4.3

Q: For a standard Brownian motion on $[0,T]$, left-point sums $\sum_jW_{t_j}\Delta W_j$ and midpoint sums $\sum_j\tfrac12(W_{t_j}+W_{t_{j+1}})\Delta W_j$ are computed on finer and finer partitions. What are their limits?
- Itô $\tfrac12W_T^2$; midpoint $\tfrac12W_T^2+\tfrac12T$
- Itô $\tfrac12W_T^2-\tfrac12T$; midpoint $\tfrac12W_T^2-\tfrac14T$
- Itô $\tfrac12W_T^2-\tfrac12T$; midpoint $\tfrac12W_T^2$
- Itô $\tfrac12W_T^2+\tfrac12T$; midpoint $\tfrac12W_T^2$
<!-- YW5zOjI= -->
> The midpoint sum telescopes exactly to $\tfrac12W_T^2$; the left-point sum differs from it by $\tfrac12\sum(\Delta W_j)^2\to\tfrac12[W,W]_T=\tfrac12T$. The Itô limit must have mean zero (it is a martingale started at 0), which rules out $\tfrac12W_T^2$ and $\tfrac12W_T^2+\tfrac12T$.
> Ref: rules/04_ito-calculus.md, Key concepts (Canonical example); Shreve II (S-II) ch. 4, 4.3

## ito-formula

Q: For a standard Brownian motion $W$, apply the Itô–Doeblin formula to $f(x)=x^3$. Which expression equals $\int_0^TW_t^2\,dW_t$?
- $\tfrac13W_T^3$
- $\tfrac13W_T^3-\int_0^TW_t\,dt$
- $\tfrac13W_T^3-\tfrac12\int_0^TW_t\,dt$
- $\tfrac13W_T^3+\int_0^TW_t\,dt$
<!-- YW5zOjE= -->
> $d(W^3)=3W^2dW+\tfrac12\cdot6W\,dt=3W^2dW+3W\,dt$, so $\int_0^TW^2dW=\tfrac13W_T^3-\int_0^TW_t\,dt$. Ordinary calculus gives $\tfrac13W_T^3$, dropping the $\tfrac12f''\,dW\,dW$ term; forgetting that $f''=6x$ already absorbs the $\tfrac12$ gives the half-weight option.
> Ref: rules/04_ito-calculus.md, Key concepts (Itô–Doeblin formula); Shreve II (S-II) ch. 4, 4.4

Q: The stock follows $dS_t=\alpha S_t\,dt+\sigma S_t\,dW_t$ with constants $\alpha,\sigma$. Applying the Itô–Doeblin formula to $\ln S_t$ gives which $d\ln S_t$?
- $\alpha\,dt+\sigma\,dW_t$
- $(\alpha+\tfrac12\sigma^2)\,dt+\sigma\,dW_t$
- $(\alpha-\tfrac12\sigma^2)\,dt+\sigma S_t\,dW_t$
- $(\alpha-\tfrac12\sigma^2)\,dt+\sigma\,dW_t$
<!-- YW5zOjM= -->
> With $f=\ln x$, $f'=1/x$ and $f''=-1/x^2$, so $d\ln S=\frac{dS}{S}-\frac{1}{2S^2}\sigma^2S^2dt=(\alpha-\tfrac12\sigma^2)dt+\sigma\,dW$. Dropping the $-\tfrac12\sigma^2$ is the classic missing Itô correction; keeping $S_t$ in the diffusion forgets that $f'=1/S$ cancels it.
> Ref: rules/04_ito-calculus.md, Key concepts (Itô–Doeblin formula, GBM example); Shreve II (S-II) ch. 4, 4.4

Q: Let $X$ be an Itô process $dX_t=\Delta_t\,dW_t+\Theta_t\,dt$ with adapted $\Delta,\Theta$. What is $d(X_t^2)$?
- $2X_t\Theta_t\,dt+2X_t\Delta_t\,dW_t$
- $(2X_t\Theta_t+\tfrac12\Delta_t^2)\,dt+2X_t\Delta_t\,dW_t$
- $(2X_t\Theta_t+\Delta_t^2)\,dt+2X_t\Delta_t\,dW_t$
- $(2X_t\Theta_t+\Delta_t^2)\,dt+2\Delta_t\,dW_t$
<!-- YW5zOjI= -->
> $f=x^2$ has $f'=2x$, $f''=2$, so $d(X^2)=2X\,dX+\tfrac12\cdot2\,dX\,dX=2X(\Theta\,dt+\Delta\,dW)+\Delta^2dt$. The $\tfrac12\Delta^2$ option applies the $\tfrac12$ twice; the first option drops the $dX\,dX=\Delta^2dt$ term altogether.
> Ref: rules/04_ito-calculus.md, Key concepts (Itô process, Itô–Doeblin formula); Shreve II (S-II) ch. 4, 4.4

Q: An Ornstein–Uhlenbeck process solves $dX_t=\kappa(\theta-X_t)\,dt+\sigma\,dW_t$ with constants $\kappa,\theta,\sigma$. By the product rule, what is $d\bigl(e^{\kappa t}X_t\bigr)$?
- $e^{\kappa t}(\kappa\theta\,dt+\sigma\,dW_t)$
- $e^{\kappa t}(\kappa(\theta-X_t)\,dt+\sigma\,dW_t)$
- $e^{\kappa t}(\kappa\theta\,dt+\sigma\,dW_t)+\tfrac12\kappa^2e^{\kappa t}X_t\,dt$
- $e^{\kappa t}(\kappa\theta-2\kappa X_t)\,dt+e^{\kappa t}\sigma\,dW_t$
<!-- YW5zOjA= -->
> $d(e^{\kappa t}X)=\kappa e^{\kappa t}X\,dt+e^{\kappa t}dX$, and the $\pm\kappa e^{\kappa t}X\,dt$ terms cancel; $e^{\kappa t}$ has finite variation, so there is no cross term and no second-order correction. That cancellation is what makes the OU SDE solvable in closed form. The $-2\kappa X_t$ option comes from a sign error on $d(e^{\kappa t})$.
> Ref: rules/04_ito-calculus.md, Key concepts (Product rule); Shreve II (S-II) ch. 4, 4.4

## multi

Q: $W^1$ and $W^2$ are Brownian motions with $dW^1_t\,dW^2_t=\rho\,dt$. What do the product rule and the expectation of $W^1_tW^2_t$ give?
- $d(W^1W^2)=W^1dW^2+W^2dW^1$, so $\mathbb E[W^1_tW^2_t]=0$
- $d(W^1W^2)=W^1dW^2+W^2dW^1+dt$, so $\mathbb E[W^1_tW^2_t]=t$
- $d(W^1W^2)=W^1dW^2+W^2dW^1+\rho^2dt$, so $\mathbb E[W^1_tW^2_t]=\rho^2t$
- $d(W^1W^2)=W^1dW^2+W^2dW^1+\rho\,dt$, so $\mathbb E[W^1_tW^2_t]=\rho t$
<!-- YW5zOjM= -->
> $d(XY)=X\,dY+Y\,dX+dX\,dY$ with $dW^1dW^2=\rho\,dt$; the two stochastic integrals have mean zero, leaving $\mathbb E[W^1_tW^2_t]=\rho t$. Dropping the cross term is ordinary calculus; $dt$ alone treats the two motions as identical.
> Ref: rules/04_ito-calculus.md, Key concepts (Multidimensional, Product rule); Shreve II (S-II) ch. 4, 4.6

Q: Let $W^1,W^2$ be independent Brownian motions, $\rho\in(-1,1)$ and $B=\rho W^1+\sqrt{1-\rho^2}\,W^2$. Which quadratic and cross variations show, via Lévy's characterisation, that $B$ is a Brownian motion correlated $\rho$ with $W^1$?
- $[B,B]_t=t$ and $[B,W^1]_t=\rho^2t$
- $[B,B]_t=t$ and $[B,W^1]_t=\rho t$
- $[B,B]_t=(1+2\rho\sqrt{1-\rho^2})\,t$ and $[B,W^1]_t=\rho t$
- $[B,B]_t=\rho^2t$ and $[B,W^1]_t=\rho t$
<!-- YW5zOjE= -->
> Since $dW^1dW^2=0$, $dB\,dB=(\rho^2+1-\rho^2)dt=dt$, and $B$ is a continuous martingale from 0, so Lévy makes it a Brownian motion; $dB\,dW^1=\rho\,dt$. The $(1+2\rho\sqrt{1-\rho^2})$ option keeps a cross term that independence kills.
> Ref: rules/04_ito-calculus.md, Key concepts (Lévy's characterisation); Shreve II (S-II) ch. 4, 4.6

Q: Let $W$ be a Brownian motion with its natural filtration and $F=W_T^2$. Martingale representation writes $F=\mathbb EF+\int_0^T\Gamma_u\,dW_u$ with adapted $\Gamma$. Which pair is correct?
- $\mathbb EF=T$ and $\Gamma_u=2W_u$
- $\mathbb EF=0$ and $\Gamma_u=2W_u$
- $\mathbb EF=T$ and $\Gamma_u=W_u$
- $\mathbb EF=T$ and $\Gamma_u=2W_T$
<!-- YW5zOjA= -->
> Itô on $W^2$ gives $W_T^2=T+\int_0^T2W_u\,dW_u$, so $\mathbb EF=T$ and $\Gamma_u=2W_u$. $\Gamma_u=2W_T$ is not adapted (it looks into the future), and $\Gamma_u=W_u$ misses the factor 2 from $f'=2x$.
> Ref: rules/04_ito-calculus.md, Key concepts (Martingale representation); Øksendal (ØK) ch. 4

Q: Let $B_t=\int_0^t\mathrm{sgn}(W_s)\,dW_s$ for a standard Brownian motion $W$. What do its quadratic variation and Lévy's characterisation give?
- $[B,B]_t=\int_0^t\mathrm{sgn}(W_s)\,ds$, so $B$ is not a Brownian motion
- $[B,B]_t=\int_0^t|W_s|\,ds$, so $B$ is not a Brownian motion
- $[B,B]_t=\int_0^t\mathrm{sgn}(W_s)^2ds=t$, so $B$ is a Brownian motion
- $[B,B]_t=t$, but $B$ is not a Brownian motion since $\mathrm{sgn}$ jumps
<!-- YW5zOjI= -->
> $[B,B]_t=\int_0^t\mathrm{sgn}(W_s)^2ds=t$ because $\mathrm{sgn}^2=1$ except on a Lebesgue-null set of times, and $B$ is a continuous martingale from 0, so Lévy applies. A discontinuous integrand does not make the integral discontinuous; the Itô integral is continuous in $t$.
> Ref: rules/04_ito-calculus.md, Key concepts (Lévy's characterisation); Shreve II (S-II) ch. 4, 4.6
