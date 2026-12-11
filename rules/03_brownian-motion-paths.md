# Unit 03 - Brownian motion and path construction

> **Class** - 03 (deck: Aula/class-03/class-03-brownian-motion-paths.pdf; lab: Labs/lab-03-brownian-motion-paths/)
> **Main book** - Shreve II (S-II) Ch. 3 "Brownian Motion" (3.1–3.7) and 4.7 "Brownian Bridge"; Glasserman (GL) 3.1 "Brownian Motion" (random walk, Brownian bridge and PCA constructions)
> **Other refs** - Arguin (AR) Ch. 2 "Gaussian Processes" and Ch. 3 "Properties of Brownian Motion"; Klebaner (KL) Ch. 3; Steele (ST) Ch. 3 and Ch. 5 (richness of paths); Karatzas–Shreve (KS) Ch. 2; Baxter–Rennie (BR) Ch. 3; GL 6.4 (discrete-monitoring correction). Haugh, "Introduction to Stochastic Calculus" notes: <https://martin-haugh.github.io/files/ContinuousFE/stochastic_calculus.pdf>; Goodman, NYU Courant Stochastic Calculus (BM module): <https://math.nyu.edu/~goodman/teaching/StochCalc2019/details.html>
> **Model course** - Columbia IEOR E4707 (Haugh) T2 "stochastic calculus"; NYU FRE-GY 6233 (Spring 2026) weeks 1–2 (S-II Ch. 2–3); E4703 block (1) "generating RVs and processes"

---
## Learning goals
- Obtain Brownian motion as the limit of scaled random walks and as the centred Gaussian process with covariance $\min(s,t)$.
- Prove $[W,W]_T=T$ and explain why it makes Itô calculus differ from ordinary calculus.
- Use the Markov property, the reflection principle and first-passage distributions.
- Build discrete paths three ways (incremental/Cholesky, **Brownian bridge**, **PCA**) and know which one concentrates variance in the first coordinates (this feeds Unit 9, QMC).
- Correct barrier/maximum probabilities for **discrete monitoring**.

## Key concepts

**Definition.** $W$ on $(\Omega,\mathcal F,\{\mathcal F_t\},\mathbb P)$ is a Brownian motion if $W_0=0$, paths are continuous, and for $0=t_0<\dots<t_m$ the increments $W_{t_{j+1}}-W_{t_j}$ are independent with law $N(0,t_{j+1}-t_j)$; it is an $\{\mathcal F_t\}$-BM if each $W_t-W_s$ is independent of $\mathcal F_s$. Equivalently: a centred Gaussian process with continuous paths and $\mathrm{Cov}(W_s,W_t)=\min(s,t)$.

**Scaled random walk (S-II 3.2).** $W^{(n)}(t)=n^{-1/2}M_{nt}$ for $nt\in\mathbb Z$, with $M$ a symmetric $\pm1$ walk. By the CLT $W^{(n)}(t)\Rightarrow N(0,t)$; the process converges in law to $W$ (Donsker).

**Quadratic variation.** For partitions $\Pi$ of $[0,T]$ with mesh $\|\Pi\|\to0$,
$$
\sum_j (W_{t_{j+1}}-W_{t_j})^2\ \xrightarrow{L^2}\ T,\qquad
\mathbb E\Bigl[\sum_j(\Delta W_j)^2\Bigr]=T,\quad \mathrm{Var}\Bigl[\sum_j(\Delta W_j)^2\Bigr]=2\sum_j(\Delta t_j)^2\le 2T\|\Pi\| .
$$
So "$dW\,dW=dt$", $dW\,dt=0$, $dt\,dt=0$. Paths have infinite first variation and are nowhere differentiable. On a uniform grid with $n$ steps the realised QV has standard deviation $T\sqrt{2/n}$: error $\propto n^{-1/2}$.

**Martingales.** $W_t$, $W_t^2-t$ and $\exp(\sigma W_t-\tfrac12\sigma^2t)$ are martingales. **Markov property:** for bounded $f$, $\mathbb E[f(W_t)\mid\mathcal F_s]=g(W_s)$ with $g(x)=\mathbb E f(x+W_{t-s})$.

**Reflection principle (S-II 3.7).** For $a>0$, $\tau_a=\inf\{t:W_t=a\}$ and $M_T=\max_{s\le T}W_s$:
$$
\mathbb P(M_T\ge a)=2\,\mathbb P(W_T\ge a)=2\Bigl(1-\Phi\bigl(a/\sqrt T\bigr)\Bigr),\qquad
f_{\tau_a}(t)=\frac{a}{t\sqrt{2\pi t}}\,e^{-a^2/(2t)},\qquad \mathbb E e^{-\lambda\tau_a}=e^{-a\sqrt{2\lambda}} .
$$
Joint density for $w\le m$, $m>0$: $f_{M_T,W_T}(m,w)=\frac{2(2m-w)}{T\sqrt{2\pi T}}e^{-(2m-w)^2/(2T)}$.

**Discrete monitoring.** A maximum taken over a grid of step $\Delta t$ underestimates $M_T$. The continuity correction used in GL 6.4 (Broadie–Glasserman–Kou) shifts the barrier away from the start by $\beta\sigma\sqrt{\Delta t}$ with $\beta=-\zeta(1/2)/\sqrt{2\pi}\approx0.5826$:
$$
\mathbb P\Bigl(\max_{k}W_{k\Delta t}\ge a\Bigr)\approx 2\Bigl(1-\Phi\bigl((a+\beta\sqrt{\Delta t})/\sqrt T\bigr)\Bigr)\quad(\sigma=1).
$$
**Brownian bridge (S-II 4.7, GL 3.1).** For $s<t<u$, conditional on $W_s=x$, $W_u=y$:
$$
W_t\mid(W_s=x,W_u=y)\sim N\!\left(\frac{(u-t)x+(t-s)y}{u-s},\ \frac{(t-s)(u-t)}{u-s}\right).
$$
Bridge construction: draw $W_T=\sqrt T Z_1$, then $W_{T/2}$ from the bridge between $0$ and $W_T$, then the quarter points, and so on. $Z_1$ alone carries the variance of the terminal value.

**PCA construction.** On the grid $t_i=i\Delta t$, $i=1..n$, $C_{ij}=\min(t_i,t_j)=V\Lambda V^\top$ and $W=V\Lambda^{1/2}Z$. In closed form (GL 3.1):
$$
\lambda_k=\frac{\Delta t}{4}\sin^{-2}\!\left(\frac{(2k-1)\pi}{2(2n+1)}\right),\qquad
v_k(i)=\frac{2}{\sqrt{2n+1}}\sin\!\left(\frac{(2k-1)i\pi}{2n+1}\right),\quad k=1..n .
$$
PCA maximises the variance explained by the first $k$ coordinates ($\sum_{j\le k}\lambda_j/\sum_j\lambda_j$); the bridge comes close at $O(n\log n)$ cost vs $O(n^2)$ for the PCA matrix–vector product. All three constructions give the same law; they differ in **which normal drives which feature of the path**, which matters only for QMC and stratification.

## Common pitfalls
- Scaling increments by $\Delta t$ instead of $\sqrt{\Delta t}$.
- Checking covariance only on the diagonal; check $\min(s,t)$ off the diagonal too.
- Comparing a simulated grid maximum with the continuous reflection formula without the discrete-monitoring correction.
- Building the bridge with the wrong conditional variance (forgetting the $(u-s)$ denominator) or in the wrong order (a point conditioned on non-adjacent known points).
- Assuming bridge/PCA reduce variance for plain MC: they do not; with i.i.d. normals the estimator is identical in law.

## Code patterns

Python: three generators, same interface (`Z` has shape `(paths, n)`).
```python
import numpy as np
def incremental(Z, dt):   return np.cumsum(np.sqrt(dt) * Z, axis=1)
def pca_matrix(n, dt):
    t = dt * np.arange(1, n+1); lam, V = np.linalg.eigh(np.minimum.outer(t, t))
    idx = lam.argsort()[::-1]; return V[:, idx] * np.sqrt(lam[idx])   # A with A A^T = C
def bridge(Z, T):                       # n = 2^m steps
    paths, n = Z.shape; W = np.zeros((paths, n+1)); W[:, n] = np.sqrt(T) * Z[:, 0]
    k, h = 1, n
    while h > 1:
        for left in range(0, n, h):
            mid, right = left + h//2, left + h
            W[:, mid] = 0.5*(W[:, left] + W[:, right]) + np.sqrt(T*h/(4*n)) * Z[:, k]; k += 1
        h //= 2
    return W[:, 1:]
```

C++20 (`Labs/qlib/include/qlib/paths.hpp`): one interface, three builders.
```cpp
namespace qlib {
struct PathGenerator {                 // fills w[0..n-1] = W(t_1..t_n) from normals z[0..n-1]
    virtual void build(std::span<const double> z, std::span<double> w) const = 0;
    virtual ~PathGenerator() = default;
};
struct Incremental final : PathGenerator {
    double sqdt;
    void build(std::span<const double> z, std::span<double> w) const override {
        double s = 0; for (size_t i = 0; i < z.size(); ++i) w[i] = (s += sqdt * z[i]);
    }
};
}  // namespace qlib
```

## Self-check questions
1. Show that $W_t^2-t$ is a martingale and use it to compute $\mathbb E[\tau]$ for the exit time of $(-a,b)$.
2. Prove $\mathrm{Var}\sum_j(\Delta W_j)^2=2\sum_j(\Delta t_j)^2$.
3. Derive $\mathbb P(M_T\ge a)$ from the reflection principle. Where does the strong Markov property enter?
4. Derive the Brownian-bridge conditional mean and variance from the bivariate normal.
5. For $n=64$, what share of variance do the first 4 PCA factors carry? Compute it from the closed form.
6. Why does the discretely monitored maximum need a correction of order $\sqrt{\Delta t}$ and not $\Delta t$?
7. Which construction would you use for an arithmetic Asian option priced by Sobol points, and why?
