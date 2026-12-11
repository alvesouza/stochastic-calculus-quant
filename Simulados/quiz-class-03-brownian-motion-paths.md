---
quiz: "Class 03 — Brownian Motion and Path Construction: derivations"
tags:
  bm-qv: "Covariance, martingales and quadratic variation"
  passage: "Reflection principle, first passage and discrete monitoring"
  construction: "Brownian bridge, Cholesky and PCA constructions"
---

## bm-qv

Q: Let $W$ be a standard Brownian motion and $0<s<t$. Using $\mathrm{Cov}(W_s,W_t)=\min(s,t)$, what is $\mathrm{Var}(W_t-2W_s)$?
- $t+4s$
- $4s-3t$
- $t-2s$
- $t$
<!-- YW5zOjM= -->
> $\mathrm{Var}(W_t)+4\mathrm{Var}(W_s)-4\mathrm{Cov}(W_s,W_t)=t+4s-4s=t$. Treating $W_s$ and $W_t$ as independent gives $t+4s$; using $\mathrm{Cov}=t$ (the larger time) gives $4s-3t$, which can be negative. This is why the rule file says to check $\min(s,t)$ off the diagonal too.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Definition); Shreve II (S-II) ch. 3

Q: Let $W$ be a standard Brownian motion and $\sigma$ a constant. For which constant $c$ is $\exp(\sigma W_t-ct)$ a martingale?
- $c=\sigma^2$
- $c=\tfrac12\sigma^2$
- $c=0$
- $c=-\tfrac12\sigma^2$
<!-- YW5zOjE= -->
> $\mathbb E[e^{\sigma(W_t-W_s)}\mid\mathcal F_s]=e^{\frac12\sigma^2(t-s)}$ by independence of increments and the normal moment generating function, so the exponent must subtract $\tfrac12\sigma^2t$. With $c=0$ the process is a submartingale: Jensen pushes $\mathbb E e^{\sigma W_t}$ above 1.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Martingales); Shreve II (S-II) ch. 3

Q: On a uniform grid of $n$ steps over $[0,T]$, the realised quadratic variation of a standard Brownian path is $Q_n=\sum_j(\Delta W_j)^2$. What are its mean and standard deviation?
- mean $T$, standard deviation $T\sqrt{2/n}$
- mean $T$, standard deviation $T\sqrt2/n$
- mean $T$, standard deviation $\sqrt{2T/n}$
- mean $T/n$, standard deviation $T\sqrt{2/n}$
<!-- YW5zOjA= -->
> Each $(\Delta W_j)^2$ has mean $T/n$ and variance $2(T/n)^2$; summing $n$ independent terms gives mean $T$ and variance $2T^2/n$, so the error falls like $n^{-1/2}$. $\sqrt{2T/n}$ has the wrong dimension in $T$; $T\sqrt2/n$ would be the rate if the terms were perfectly correlated.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Quadratic variation); Shreve II (S-II) ch. 3

Q: Let $X_t=\mu t+\sigma W_t$ with constants $\mu,\sigma$ and $W$ a standard Brownian motion. What is the quadratic variation $[X,X]_T$ over $[0,T]$?
- $\sigma^2T+\mu^2T^2$
- $(\sigma+\mu)^2T$
- $\sigma^2T$
- $\sigma^2T+\mu^2T$
<!-- YW5zOjI= -->
> Expanding $(\mu\Delta t+\sigma\Delta W)^2$, the $dt\,dt$ and $dt\,dW$ terms vanish in the limit and only $\sigma^2\,dW\,dW=\sigma^2dt$ survives. Keeping the $\mu^2(\Delta t)^2$ term gives a sum $\mu^2T\|\Pi\|\to0$, not $\mu^2T^2$: drift never contributes to quadratic variation.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Quadratic variation); Shreve II (S-II) ch. 3

## passage

Q: For a standard Brownian motion, a level $a>0$ and $M_T=\max_{s\le T}W_s$, what does the reflection principle give for $\mathbb P(M_T\ge a)$, with $\Phi$ the standard normal CDF?
- $\bigl(1-\Phi(a/\sqrt T)\bigr)/2$
- $2\bigl(1-\Phi(a/\sqrt T)\bigr)$
- $2\bigl(1-\Phi(a/T)\bigr)$
- $2\bigl(1-\Phi(2a/\sqrt T)\bigr)$
<!-- YW5zOjE= -->
> Reflecting each path after it first hits $a$ maps paths ending below $a$ to paths ending above, so $\mathbb P(M_T\ge a)=2\mathbb P(W_T\ge a)$. Halving instead of doubling inverts the argument: the event $\{W_T\ge a\}$ is a subset of $\{M_T\ge a\}$, so the answer must exceed $\mathbb P(W_T\ge a)$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Reflection principle); Shreve II (S-II) 3.7

Q: Let $\tau_a=\inf\{t:W_t=a\}$ for $a>0$. Stopping the martingale $\exp(\sigma W_t-\tfrac12\sigma^2t)$ at $\tau_a$ and choosing $\sigma>0$ with $\tfrac12\sigma^2=\lambda$ gives which Laplace transform, for $\lambda>0$?
- $\mathbb Ee^{-\lambda\tau_a}=e^{-a\sqrt{\lambda/2}}$
- $\mathbb Ee^{-\lambda\tau_a}=e^{-2a\lambda}$
- $\mathbb Ee^{-\lambda\tau_a}=e^{a\sqrt{2\lambda}}$
- $\mathbb Ee^{-\lambda\tau_a}=e^{-a\sqrt{2\lambda}}$
<!-- YW5zOjM= -->
> Optional stopping gives $\mathbb E[e^{\sigma a-\frac12\sigma^2\tau_a}]=1$, so $\mathbb Ee^{-\lambda\tau_a}=e^{-\sigma a}$ with $\sigma=\sqrt{2\lambda}$. Solving $\tfrac12\sigma^2=\lambda$ as $\sigma=\sqrt{\lambda/2}$ is the algebra slip; a positive exponent would exceed 1, impossible for $\mathbb Ee^{-\lambda\tau}$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Reflection principle, first passage); Shreve II (S-II) 3.6

Q: A Brownian maximum ($\sigma=1$) is monitored only on a grid of step $\Delta t$ over $[0,T]$, and $\beta=-\zeta(1/2)/\sqrt{2\pi}\approx0.5826$. Which continuity-corrected approximation of $\mathbb P(\max_kW_{k\Delta t}\ge a)$, for $a>0$, is right?
- $2\bigl(1-\Phi\bigl((a+\beta\sqrt{\Delta t})/\sqrt T\bigr)\bigr)$
- $2\bigl(1-\Phi\bigl((a-\beta\sqrt{\Delta t})/\sqrt T\bigr)\bigr)$
- $2\bigl(1-\Phi\bigl((a+\beta\Delta t)/\sqrt T\bigr)\bigr)$
- $2\bigl(1-\Phi\bigl((a+\beta\sqrt{\Delta t})/T\bigr)\bigr)$
<!-- YW5zOjA= -->
> The grid maximum undershoots the continuous one, so the barrier is shifted away from the start, $a\to a+\beta\sqrt{\Delta t}$, lowering the probability. The shift is of order $\sqrt{\Delta t}$ because that is the typical size of a Brownian excursion within one step; a shift of $\beta\Delta t$ is far too small.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Discrete monitoring); Glasserman (GL) 6.4

## construction

Q: For a standard Brownian motion and $s<t<u$, what is the conditional law of $W_t$ given $W_s=x$ and $W_u=y$?
- $N\bigl(\tfrac{(t-s)x+(u-t)y}{u-s},\ \tfrac{(t-s)(u-t)}{u-s}\bigr)$
- $N\bigl(\tfrac{(u-t)x+(t-s)y}{u-s},\ (t-s)(u-t)\bigr)$
- $N\bigl(\tfrac{(u-t)x+(t-s)y}{u-s},\ \tfrac{(t-s)(u-t)}{u-s}\bigr)$
- $N\bigl(\tfrac{(u-t)x+(t-s)y}{u-s},\ \tfrac{(t-s)(u-t)}{u}\bigr)$
<!-- YW5zOjI= -->
> The mean interpolates linearly, so the weight on $x$ is the distance from $t$ to the far end, $u-t$; the variance $(t-s)(u-t)/(u-s)$ vanishes at both pinned points. Swapping the weights puts more weight on the far endpoint; dropping the $(u-s)$ denominator is the pitfall the rule file names.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (Brownian bridge); Shreve II (S-II) 4.7

Q: On the grid $t_i=i\Delta t$, $i=1,\dots,n$, the covariance of $(W_{t_1},\dots,W_{t_n})$ is $C_{ij}=\min(t_i,t_j)$, and $W=AZ$ with $Z$ standard normal needs $AA^\top=C$. Which $A$ gives the incremental (cumulative-sum, Cholesky) construction?
- $A_{ij}=\Delta t\,\mathbb 1_{\{j\le i\}}$
- $A_{ij}=\sqrt{\Delta t}\,\mathbb 1_{\{j\ge i\}}$
- $A_{ij}=\sqrt{\min(t_i,t_j)}$
- $A_{ij}=\sqrt{\Delta t}\,\mathbb 1_{\{j\le i\}}$
<!-- YW5zOjM= -->
> $W_{t_i}=\sum_{j\le i}\sqrt{\Delta t}Z_j$ is lower triangular, and $(AA^\top)_{ik}=\Delta t\cdot\#\{j\le\min(i,k)\}=\min(t_i,t_k)$. Using $\Delta t$ instead of $\sqrt{\Delta t}$ is the scaling pitfall; the upper-triangular version counts $j\ge\max(i,k)$ and does not reproduce $\min(t_i,t_k)$.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (PCA construction); Glasserman (GL) 3.1

Q: On the grid $t_i=i\Delta t$, $i=1,\dots,n$, the PCA construction diagonalises $C_{ij}=\min(t_i,t_j)=V\Lambda V^\top$. What is the total variance $\sum_k\lambda_k$ against which the explained share $\sum_{j\le k}\lambda_j/\sum_j\lambda_j$ is measured?
- $\Delta t\,n$
- $\Delta t\,n(n+1)/2$
- $\Delta t\,n(n+1)(2n+1)/6$
- $\Delta t\,n(n-1)/2$
<!-- YW5zOjE= -->
> The eigenvalues sum to the trace, $\sum_iC_{ii}=\sum_it_i=\Delta t\sum_{i=1}^ni=\Delta t\,n(n+1)/2$. $\Delta t\,n=T$ is only the variance of the endpoint $W_T$; $\Delta t\,n(n+1)(2n+1)/6$ is $\sum_it_i^2/\Delta t$, a sum of squares rather than the trace.
> Ref: rules/03_brownian-motion-paths.md, Key concepts (PCA construction); Glasserman (GL) 3.1
