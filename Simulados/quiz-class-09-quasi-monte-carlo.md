---
quiz: "Class 09 — Quasi-Monte Carlo: derivations"
tags:
  kh: "Discrepancy and Koksma–Hlawka"
  lds: "Halton, Sobol and randomised QMC"
  paths: "Path construction and effective dimension"
---

## kh

Q: Let $P_N=\{x_1,\dots,x_N\}\subset[0,1)^d$, $\hat I_N=\frac1N\sum_i f(x_i)$ estimate $I(f)=\int_{[0,1)^d}f$, $V_{HK}(f)$ be the Hardy–Krause variation of $f$ and $D_N^*$ the star discrepancy of $P_N$. Which inequality is Koksma–Hlawka, and what error rate does it give for a low-discrepancy sequence?
- $|\hat I_N-I(f)|\le V_{HK}(f)\,D_N^*(P_N)$, so the error is $O\big((\log N)^d/N\big)$
- $|\hat I_N-I(f)|\le V_{HK}(f)\sqrt{D_N^*(P_N)}$, so the error is $O\big((\log N)^{d/2}/\sqrt N\big)$
- $|\hat I_N-I(f)|\le V_{HK}(f)^2\,D_N^*(P_N)$, so the error is $O\big((\log N)^d/N^2\big)$
- $|\hat I_N-I(f)|\le V_{HK}(f)\,D_N^*(P_N)/\sqrt N$, so the error is $O\big((\log N)^d/N^{3/2}\big)$
<!-- YW5zOjA= -->
> The bound is the product of a property of the integrand ($V_{HK}$) and a property of the points ($D_N^*$); a low-discrepancy sequence has $D_N^*=O((\log N)^d/N)$, and that rate passes straight to the error. The square-root version mixes in the i.i.d. Monte Carlo rate, which belongs to random points (whose discrepancy is $O(\sqrt{\log\log N/N})$), not to the inequality. Remember it is a worst-case bound, not an error estimate.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Star discrepancy; Koksma–Hlawka inequality); Glasserman ch. 5 (5.1 General Principles)
> Similar: rules/09_quasi-monte-carlo.md, Self-check question 1

Q: In one dimension, let $f\in C^1[0,1]$, points $x_1,\dots,x_N\in[0,1)$ and the local discrepancy $\Delta(u)=\frac1N\sum_i\mathbf 1\{x_i<u\}-u$. Using $\int_0^1f'(u)\mathbf 1\{x_i<u\}\,du=f(1)-f(x_i)$ and integration by parts, which identity yields the 1-D Koksma–Hlawka bound?
- $\frac1N\sum_if(x_i)-\int_0^1f(u)\,du=\int_0^1f(u)\,\Delta(u)\,du$
- $\int_0^1f(u)\,du-\frac1N\sum_if(x_i)=\int_0^1f'(u)\,u\,\Delta(u)\,du$
- $\int_0^1f(u)\,du-\frac1N\sum_if(x_i)=\int_0^1f'(u)\,\Delta(u)\,du$
- $\int_0^1f(u)\,du-\frac1N\sum_if(x_i)=f(1)\,\Delta(1)-\int_0^1f'(u)\,du$
<!-- YW5zOjI= -->
> Average the first identity over $i$ to get $\int f'(u)\frac1N\sum_i\mathbf 1\{x_i<u\}du=f(1)-\frac1N\sum_if(x_i)$; integration by parts gives $\int f'(u)\,u\,du=f(1)-\int f$. Subtracting, $\int_0^1f'(u)\Delta(u)\,du=\int f-\frac1N\sum_if(x_i)$, and then $|\cdot|\le\sup|\Delta|\int|f'|=D_N^*V(f)$. The option with $f(u)\Delta(u)$ forgets that the integration by parts moves the derivative onto $f$; bounding it would need $\int|f|$, not the variation.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Koksma–Hlawka inequality); deck class-09, "Proof in one dimension (step by step)"; Glasserman ch. 5 (5.1 General Principles)

## lds

Q: Write $n=\sum_{k\ge0}a_kb^k$ with digits $a_k\in\{0,\dots,b-1\}$. Which is the radical inverse $\phi_b(n)$, and which stratification property does the van der Corput sequence $x_n=\phi_b(n)$ have?
- $\phi_b(n)=\sum_ka_k\,b^{-k}$, and any $b^m$ consecutive points put one point in each interval $[jb^{-m},(j+1)b^{-m})$
- $\phi_b(n)=\sum_ka_k\,b^{-k-1}$, and any $b^m$ consecutive points put one point in each interval $[jb^{-m},(j+1)b^{-m})$
- $\phi_b(n)=\sum_ka_k\,b^{-k-1}$, and any $b^m$ consecutive points put $b$ points in each interval $[jb^{-m},(j+1)b^{-m})$
- $\phi_b(n)=\sum_ka_{K-k}\,b^{-k-1}$ with $K$ the top digit, and each block of $b^m$ points fills every $[jb^{-m},(j+1)b^{-m})$
<!-- YW5zOjE= -->
> The radical inverse reflects the digits about the radix point, so digit $a_k$ moves to position $b^{-k-1}$ (e.g. $6=110_2\mapsto0.011_2=3/8$). Over $b^m$ consecutive $n$ the last $m$ digits run through every combination, and those fix the first $m$ digits of $\phi_b(n)$, so each interval of length $b^{-m}$ gets exactly one point. With $b^{-k}$ the leading digit $a_0$ lands in front of the radix point and the point leaves $[0,1)$.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Halton); Jäckel, "Low-discrepancy numbers" (Halton); Glasserman ch. 5 (5.2 Low-Discrepancy Sequences)
> Similar: rules/09_quasi-monte-carlo.md, Self-check question 2

Q: For Sobol coordinate $j$ with direction numbers $v_{j,k}$ and $\oplus$ the bitwise XOR, the $n$-th point in Gray-code order is the XOR of the $v_{j,k}$ selected by the bits of $g(n)=n\oplus(n\gg1)$. Which recurrence produces the next point?
- $x_{n+1,j}=x_{n,j}\oplus v_{j,c(n)}$, with $c(n)$ the index of the highest set bit of $n$
- $x_{n+1,j}=\{x_{n,j}+v_{j,c(n)}\}$ (mod 1), with $c(n)$ the index of the lowest zero bit of $n$
- $x_{n+1,j}=x_{n,j}\oplus v_{j,c(n)}$, with $c(n)$ the index of the lowest set bit of $n$
- $x_{n+1,j}=x_{n,j}\oplus v_{j,c(n)}$, with $c(n)$ the index of the lowest zero bit of $n$
<!-- YW5zOjM= -->
> Going from $n$ to $n+1$ flips the trailing ones of $n$ and its lowest zero bit; in Gray code only one bit changes, the one at the index of that lowest zero bit, so one XOR with $v_{j,c(n)}$ updates the point. "Lowest set bit of $n$" is the common slip: it is the lowest set bit of $n+1$ that matches (for $n=1$, $g$ changes in bit 1, while the lowest set bit of 1 is bit 0). Addition mod 1 is the lattice/shift operation, not the digital one.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Sobol (base-2 digital net)); Glasserman ch. 5 (5.2 Low-Discrepancy Sequences)
> Similar: rules/09_quasi-monte-carlo.md, Self-check question 3

Q: You draw $R$ independent randomisations of one $N$-point low-discrepancy set; replicate $r$ gives $\hat I^{(r)}=\frac1N\sum_if(\tilde x_i^{(r)})$ and $\bar I=\frac1R\sum_r\hat I^{(r)}$. Which 95% interval for $I$ is valid?
- $\bar I\pm t_{R-1,0.975}\,s_R/\sqrt R$, with $s_R^2$ the sample variance of the $R$ replicate means $\hat I^{(r)}$
- $\bar I\pm t_{NR-1,0.975}\,s_f/\sqrt{NR}$, with $s_f^2$ the sample variance of all $NR$ values $f(\tilde x_i^{(r)})$
- $\bar I\pm t_{R-1,0.975}\,s_R/\sqrt{NR}$, with $s_R^2$ the sample variance of the $R$ replicate means $\hat I^{(r)}$
- $\bar I\pm t_{N-1,0.975}\,s_f/\sqrt N$, with $s_f^2$ the sample variance of the $N$ values $f(\tilde x_i^{(r)})$ in one replicate
<!-- YW5zOjA= -->
> Each $\tilde x_i^{(r)}$ is $U[0,1)^d$, so every $\hat I^{(r)}$ is unbiased, and the $R$ replicates are i.i.d.: the standard error of their mean is $s_R/\sqrt R$ with $R-1$ degrees of freedom. The pooled $s_f/\sqrt{NR}$ treats the points inside a replicate as independent, which they are not (they are built to be negatively dependent), so it badly overstates the error. Dividing $s_R$ by $\sqrt{NR}$ double-counts $N$, which is already inside each replicate mean.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (RQMC error bars); Glasserman ch. 5 (5.4 Randomized QMC)

Q: For a smooth integrand on $[0,1)^d$ and $N$ points of an Owen-scrambled $(t,m,d)$-net, what is the order of the RQMC variance, and the implied RMSE rate?
- $\operatorname{Var}=O(N^{-1})$, so the RMSE is $O(N^{-1/2})$ as for plain Monte Carlo
- $\operatorname{Var}=O\big(N^{-3}(\log N)^{d-1}\big)$, so the RMSE is close to $N^{-3/2}$
- $\operatorname{Var}=O\big(N^{-2}(\log N)^{2d}\big)$, so the RMSE is close to $N^{-1}$
- $\operatorname{Var}=O\big(N^{-3}(\log N)^{d-1}\big)$, so the RMSE is close to $N^{-3}$
<!-- YW5zOjE= -->
> Owen (1997): for smooth $f$ nested uniform scrambling gives $\operatorname{Var}=O(N^{-3}(\log N)^{d-1})$, and the RMSE is its square root, near $N^{-3/2}$ (asymptotically, with a dimension-dependent log factor). The last option keeps the right variance but forgets the square root. The $N^{-1}$ RMSE is the unrandomised Koksma–Hlawka rate, not the scrambled-net rate.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Randomised QMC (GL 5.4)); Glasserman ch. 5 (5.4 Randomized QMC)

Q: Plain-MC payoff variance is $\hat\sigma_f^2$; an RQMC run uses $R$ replicates of $N$ points with replicate-mean sample variance $s_R^2$. At equal total cost $n=NR$, which is the variance-reduction factor of RQMC over plain MC?
- $\text{VRF}=\hat\sigma_f^2/(R\,s_R^2)$
- $\text{VRF}=\hat\sigma_f^2/s_R^2$
- $\text{VRF}=\hat\sigma_f^2/(N\,s_R^2)$
- $\text{VRF}=N\hat\sigma_f^2/s_R^2$
<!-- YW5zOjI= -->
> Plain MC with $NR$ draws has variance $\hat\sigma_f^2/(NR)$; the RQMC mean has variance $s_R^2/R$. Their ratio is $\hat\sigma_f^2/(N s_R^2)$, so $R$ cancels. Dividing by $R$ instead of $N$ compares at the wrong budget; omitting $N$ compares a single replicate against one MC draw.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (RQMC error bars); deck class-09, "RQMC error bars: derivation"; Glasserman ch. 5 (5.4 Randomized QMC)
> Similar: rules/09_quasi-monte-carlo.md, Self-check question 5

## paths

Q: For a standard Brownian motion $W$ and times $s<t<u$, the Brownian-bridge construction draws $W(t)$ given $W(s)$ and $W(u)$ from $N(\mu_t,v_t)$. Which mean and variance are correct?
- $\mu_t=\frac{(t-s)W(s)+(u-t)W(u)}{u-s}$ and $v_t=\frac{(t-s)(u-t)}{u-s}$
- $\mu_t=\frac{(u-t)W(s)+(t-s)W(u)}{u-s}$ and $v_t=t-s$
- $\mu_t=\frac{(u-t)W(s)+(t-s)W(u)}{u-s}$ and $v_t=\frac{(t-s)(u-t)}{u}$
- $\mu_t=\frac{(u-t)W(s)+(t-s)W(u)}{u-s}$ and $v_t=\frac{(t-s)(u-t)}{u-s}$
<!-- YW5zOjM= -->
> The conditional mean interpolates linearly, so $W(s)$ gets weight $(u-t)/(u-s)$ (large when $t$ is near $s$); swapping the weights puts the endpoint values on the wrong side. The conditional variance comes from Gaussian conditioning: $(t-s)-(t-s)^2/(u-s)=(t-s)(u-t)/(u-s)$, zero at both ends. $v_t=t-s$ is the unconditional increment variance and ignores the information in $W(u)$.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Path construction); Glasserman 3.1 (Brownian-bridge construction)

Q: For the PCA construction of Brownian motion on $[0,T]$ (covariance $C(s,t)=\min(s,t)$), in the continuous limit, what share of the total path variance does the first factor carry, and from which eigenvalue and trace?
- $\lambda_1/\sum_k\lambda_k=4/\pi^2$, from $\lambda_1=2T^2/\pi^2$ and $\sum_k\lambda_k=T^2/2$
- $\lambda_1/\sum_k\lambda_k=4/\pi^2$, from $\lambda_1=4T^2/\pi^2$ and $\sum_k\lambda_k=T^2$
- $\lambda_1/\sum_k\lambda_k=8/\pi^2$, from $\lambda_1=4T^2/\pi^2$ and $\sum_k\lambda_k=T^2/2$
- $\lambda_1/\sum_k\lambda_k=6/\pi^2$, from $\lambda_1=T^2/\pi^2$ and $\sum_k\lambda_k=T^2/6$
<!-- YW5zOjI= -->
> The eigenvalues are $\lambda_k=T^2/((k-\frac12)^2\pi^2)$, so $\lambda_1=4T^2/\pi^2$, and the trace is $\int_0^TC(t,t)\,dt=\int_0^Tt\,dt=T^2/2$; the ratio is $8/\pi^2\approx0.81$. The $6/\pi^2$ option uses $k$ instead of $k-\frac12$ (and the matching sum $\sum1/k^2=\pi^2/6$); the $T^2$ trace forgets that the variance of $W_t$ is $t$, not $T$.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Path construction); deck class-09, "PCA construction and how much variance the first factor carries"; Glasserman 3.1

Q: For $f$ on $[0,1)^d$ with mean $I$, draw $u,z$ independent $U[0,1)^d$ and define $\underline\tau^2_{1:s}=\operatorname{Var}\big(\mathbb E[f\mid u_{1:s}]\big)$, the variance explained by the first $s$ coordinates. Which pick–freeze identity estimates it?
- $\underline\tau^2_{1:s}=\mathbb E[f(u)f(w)]-I^2$ with $w=(z_{1:s},u_{s+1:d})$
- $\underline\tau^2_{1:s}=\mathbb E[f(u)f(w)]-I^2$ with $w=(u_{1:s},z_{s+1:d})$
- $\underline\tau^2_{1:s}=\mathbb E[f(u)^2]-\mathbb E[f(u)f(w)]$ with $w=(u_{1:s},z_{s+1:d})$
- $\underline\tau^2_{1:s}=\mathbb E\big[(f(u)-f(w))^2\big]$ with $w=(u_{1:s},z_{s+1:d})$
<!-- YW5zOjE= -->
> Freezing the first $s$ coordinates and redrawing the rest makes $f(u)$ and $f(w)$ independent given $u_{1:s}$, so $\mathbb E[f(u)f(w)]=\mathbb E\big[\mathbb E[f\mid u_{1:s}]^2\big]$; subtracting $I^2$ gives the variance of the conditional mean. The option with $\mathbb E[f^2]-\mathbb E[f(u)f(w)]$ is the complement $\mathbb E[\operatorname{Var}(f\mid u_{1:s})]$, the variance *not* explained. Freezing the last coordinates measures the wrong set. The truncation dimension is the smallest $s$ with $\underline\tau^2_{1:s}\ge p\,\sigma^2$.
> Ref: rules/09_quasi-monte-carlo.md, Key concepts (Effective dimension (ANOVA)); deck class-09, "Effective dimension (ANOVA)"
> Similar: rules/09_quasi-monte-carlo.md, Self-check question 6
