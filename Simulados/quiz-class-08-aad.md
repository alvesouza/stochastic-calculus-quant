---
quiz: "Class 08 — Algorithmic and Adjoint Differentiation: derivations"
tags:
  modes: "Computational graph, tangent and adjoint modes"
  mc-aad: "AAD inside Monte Carlo and payoff smoothing"
  ift: "Calibration risk and the implicit function theorem"
---

## modes

Q: The program computes $v_1=e^{x_2}$, $v_2=x_1v_1$, $v_3=x_2^2$, $y=v_2+v_3$. Seeding $\bar y=1$ and sweeping backwards, what adjoints $\bar x_1,\bar x_2$ come out?
- $\bar x_1=e^{x_2}$, $\bar x_2=x_1e^{x_2}+2x_2$
- $\bar x_1=e^{x_2}$, $\bar x_2=x_1e^{x_2}$
- $\bar x_1=x_1e^{x_2}$, $\bar x_2=e^{x_2}+2x_2$
- $\bar x_1=e^{x_2}+2x_2$, $\bar x_2=x_1e^{x_2}+2x_2$
<!-- YW5zOjA= -->
> $\bar v_2=\bar v_3=1$; $\bar x_1=\bar v_2v_1=e^{x_2}$, $\bar v_1=\bar v_2x_1$; $x_2$ has two children, so $\bar x_2=\bar v_1e^{x_2}+\bar v_3\cdot2x_2=x_1e^{x_2}+2x_2$. Forgetting to sum over all children of $x_2$ drops the $2x_2$ path, the most common hand-sweep error.
> Ref: rules/08_aad.md, Key concepts (Computational graph, Adjoint mode); Henrard (HE) Appendix C.3

Q: A program maps inputs $x\in\mathbb R^n$ to outputs $y\in\mathbb R^m$ with Jacobian $J$. What does one tangent sweep (seed $\dot x$) and one adjoint sweep (seed $\bar y$) compute?
- tangent $\dot y=J^\top\dot x$, a row per sweep; adjoint $\bar x=J\bar y$, a column per sweep
- tangent $\dot y=J\dot x$, a row per sweep; adjoint $\bar x=J^\top\bar y$, a column per sweep
- tangent $\dot y=J\dot x$, a column per sweep; adjoint $\bar x=J^\top\bar y$, a row per sweep
- tangent $\dot y=J\dot x$, a column per sweep; adjoint $\bar x=J\bar y$, a row per sweep
<!-- YW5zOjI= -->
> Forward propagation applies the chain rule input-to-output, so seeding $\dot x=e_k$ returns column $k$ of $J$. The reverse sweep applies the transposed chain rule, so seeding $\bar y=e_l$ returns row $l$, the gradient of output $l$ with respect to every input.
> Ref: rules/08_aad.md, Key concepts (Tangent mode, Adjoint mode); Henrard (HE) Appendix C.3

Q: A pricer with $n$ inputs and one output costs $C$ per evaluation. With $k$ a small constant (the rule file cites about 4 for operation counts), what is the cost of the full gradient by one-sided bumping, tangent mode and adjoint mode?
- bump $(n+1)C$, tangent $\approx kC$, adjoint $\approx k\,nC$, for small $k$
- bump $(n+1)C$, tangent $\approx k\,nC$, adjoint $\approx kC$, for small $k$
- bump $2C$, tangent $\approx k\,nC$, adjoint $\approx k\,nC$, for small $k$
- bump $(n+1)C$, tangent $\approx k\,nC$, adjoint $\approx kC$, with $k\approx n$
<!-- YW5zOjE= -->
> Bumping and tangent mode each need one pass per input; adjoint mode needs one forward pass plus one reverse sweep per output, a bounded multiple of $C$ independent of $n$. Saying $k\approx n$ would erase the whole advantage: the cost result is that the constant does not grow with $n$.
> Ref: rules/08_aad.md, Key concepts (Cost result); Henrard (HE) Appendix C.3

Q: A 50-asset basket option is priced by Monte Carlo, and you want all 50 deltas and all 50 vegas (100 inputs, one output). How many passes does each method need?
- one-sided FD $51$ pricings, tangent $50$ sweeps, adjoint $1$ reverse sweep
- one-sided FD $101$ pricings, tangent $1$ sweep, adjoint $100$ reverse sweeps
- one-sided FD $101$ pricings, tangent $100$ sweeps, adjoint $2$ reverse sweeps
- one-sided FD $101$ pricings, tangent $100$ sweeps, adjoint $1$ reverse sweep
<!-- YW5zOjM= -->
> FD needs a base run plus one bump per input; tangent mode needs one seed per input; adjoint mode gets the gradient of the single price with respect to all 100 inputs in one reverse sweep. Deltas and vegas are not separate outputs, so they do not need separate sweeps.
> Ref: rules/08_aad.md, Key concepts (Cost result); Henrard (HE) Appendix C.3

## mc-aad

Q: An Euler scheme $X_{k+1}=F_k(X_k,\theta)$ with $d$ state variables ends in a payoff $P(X_N)$, and $D_k=\partial F_k/\partial X_k$. With $\bar X_N=\partial P/\partial X_N$, which adjoint recursion and per-step costs are correct?
- adjoint $\bar X_k=D_k\bar X_{k+1}$, $O(d^3)$ per step; forward $O(d^2)$ per step
- adjoint $\bar X_k=\bar X_{k+1}D_k^{-1}$, $O(d^2)$ per step; forward $O(d^3)$ per step
- adjoint $\bar X_k=\bar X_{k+1}D_k$, $O(d^2)$ per step; forward $O(d^3)$ per step
- adjoint $\bar X_k=\bar X_{k+1}D_k$, $O(d^3)$ per step; forward $O(d^2)$ per step
<!-- YW5zOjI= -->
> $\partial P/\partial X_0=\bar X_ND_{N-1}\cdots D_0$; multiplying a row vector from the left is a matrix–vector product, $O(d^2)$, while the forward mode carries the full $d\times d$ matrix product, $O(d^3)$, to get all deltas. This is the Giles–Glasserman "smoking adjoints" result; no inverse appears anywhere.
> Ref: rules/08_aad.md, Key concepts (AAD and pathwise MC); Glasserman (GL) 7.2

Q: For AAD, a digital $\mathbb 1_{\{x>K\}}$ is replaced by a call spread of half-width $\varepsilon$. Which smoothed payoff matches the digital's unit jump, and how do its bias and pathwise variance scale, assuming a smooth density?
- $\bigl[(x-K+\varepsilon)^+-(x-K-\varepsilon)^+\bigr]/(2\varepsilon)$: bias $O(\varepsilon^2)$, variance $O(\varepsilon^{-1})$
- $\bigl[(x-K+\varepsilon)^+-(x-K-\varepsilon)^+\bigr]/\varepsilon$: bias $O(\varepsilon^2)$, variance $O(\varepsilon^{-1})$
- $\bigl[(x-K+\varepsilon)^+-(x-K-\varepsilon)^+\bigr]/(2\varepsilon)$: bias $O(\varepsilon)$, variance $O(\varepsilon^{-2})$
- $\bigl[(x-K+\varepsilon)^+-(x-K-\varepsilon)^+\bigr]/(2\varepsilon)$: bias $O(\varepsilon^2)$, variance $O(1)$
<!-- YW5zOjA= -->
> The two calls differ by at most $2\varepsilon$, so dividing by $2\varepsilon$ gives a ramp from 0 to 1; dividing by $\varepsilon$ doubles the payoff. The symmetric ramp's error cancels to first order, leaving $O(\varepsilon^2)$, and its pathwise derivative is $1/(2\varepsilon)$ on a set of probability $O(\varepsilon)$, giving variance $O(\varepsilon^{-1})$.
> Ref: rules/08_aad.md, Key concepts (Payoff regularisation); Glasserman (GL) 7.2

Q: A pathwise-adjoint Monte Carlo prices with $n$ paths and wants $\partial\hat V/\partial\theta$, where $\hat V=\frac1n\sum_iP^{(i)}$ and $\bar\theta^{(i)}$ is the adjoint from path $i$. Which accumulation and tape memory are right?
- $\bar\theta=\frac1n\sum_i\bar\theta^{(i)}$, with tape memory $O(n\times\text{ops per path})$
- $\bar\theta=\bar\theta^{(n)}$ from the last path, with tape memory $O(\text{ops per path})$
- one sweep over all $n$ paths at the end, with tape memory $O(\text{ops per path})$
- $\bar\theta=\frac1n\sum_i\bar\theta^{(i)}$, with tape memory $O(\text{ops per path})$
<!-- YW5zOjM= -->
> Differentiation is linear, so the gradient of the average is the average of per-path gradients; recording, sweeping and rewinding one path at a time keeps the tape at the size of one path. Keeping the whole tape until the end is correct but costs memory proportional to $n$; a single sweep at the end cannot have one-path memory.
> Ref: rules/08_aad.md, Key concepts (Tape and memory); Henrard (HE) Appendix C.3

## ift

Q: Calibrated parameters $\theta^*(m)$ solve $R(\theta^*(m),m)=0$ for market quotes $m$, with $\partial_\theta R$ invertible. Differentiating this identity in $m$ gives which $d\theta^*/dm$?
- $d\theta^*/dm=(\partial_\theta R)^{-1}\partial_mR$
- $d\theta^*/dm=-(\partial_\theta R)^{-1}\partial_mR$
- $d\theta^*/dm=-(\partial_mR)^{-1}\partial_\theta R$
- $d\theta^*/dm=-\partial_\theta R\,(\partial_mR)^{-1}$
<!-- YW5zOjE= -->
> $\partial_\theta R\,\frac{d\theta^*}{dm}+\partial_mR=0$, so $\frac{d\theta^*}{dm}=-(\partial_\theta R)^{-1}\partial_mR$. The version without the minus sign forgets that the residual must stay at zero as $m$ moves; the swapped versions invert the wrong block.
> Ref: rules/08_aad.md, Key concepts (Calibration and the implicit function theorem); Henrard (HE) Appendix C.3

Q: A price $V(\theta,m)$ depends on market quotes $m$ directly and through calibrated parameters $\theta^*(m)$, defined by $R(\theta^*,m)=0$. Which adjoint formula gives the total risk $dV/dm$?
- $dV/dm=\partial_mV+\lambda^\top\partial_mR$, with $\lambda^\top\partial_\theta R=\partial_\theta V$
- $dV/dm=\partial_mV-\lambda^\top\partial_mR$, with $\lambda^\top\partial_mR=\partial_\theta V$
- $dV/dm=\partial_mV-\lambda^\top\partial_mR$, with $\lambda^\top\partial_\theta R=\partial_\theta V$
- $dV/dm=\partial_\theta V-\lambda^\top\partial_\theta R$, with $\lambda^\top\partial_mR=\partial_mV$
<!-- YW5zOjI= -->
> $dV/dm=\partial_mV+\partial_\theta V\,d\theta^*/dm=\partial_mV-\partial_\theta V(\partial_\theta R)^{-1}\partial_mR$; naming $\lambda^\top=\partial_\theta V(\partial_\theta R)^{-1}$ gives one linear solve $\lambda^\top\partial_\theta R=\partial_\theta V$. The plus-sign version drops the minus from the implicit function theorem.
> Ref: rules/08_aad.md, Key concepts (Calibration and the implicit function theorem); Henrard (HE) Appendix C.3

Q: Calibration risk of one price $V$ to $\dim m$ market quotes goes through $R(\theta^*,m)=0$. How many linear solves does the forward approach (via $d\theta^*/dm$) need, and how many the adjoint approach (via $\lambda$)?
- forward $\dim m$ solves with $\partial_\theta R$; adjoint $1$ solve with $(\partial_\theta R)^\top$
- forward $1$ solve with $\partial_\theta R$; adjoint $\dim m$ solves with $(\partial_\theta R)^\top$
- forward $\dim\theta$ solves with $\partial_mR$; adjoint $1$ solve with $(\partial_mR)^\top$
- forward $\dim m$ solves with $\partial_\theta R$; adjoint $\dim\theta$ solves with $(\partial_\theta R)^\top$
<!-- YW5zOjA= -->
> $d\theta^*/dm$ has one column per quote, each needing a solve with $\partial_\theta R$; the adjoint needs one transposed solve per output, here one, then every quote's risk follows from $\partial_mV-\lambda^\top\partial_mR$. This is how DV01s and vega buckets are obtained without re-calibrating.
> Ref: rules/08_aad.md, Key concepts (Calibration and the implicit function theorem); Henrard (HE) Appendix C.3
