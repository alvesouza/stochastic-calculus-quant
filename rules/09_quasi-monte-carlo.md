# Unit 09 - Quasi-Monte Carlo

> **Class** - 09 (deck: Aula/class-09/class-09-quasi-monte-carlo.pdf; lab: Labs/lab-09-quasi-monte-carlo/)
> **Main book** - Glasserman, *Monte Carlo Methods in Financial Engineering*, Ch. 5 (5.1 General Principles; 5.2 Low-Discrepancy Sequences; 5.3 Lattice Rules; 5.4 Randomized QMC; 5.5 The Finance Setting)
> **Other refs** - Jäckel, *Monte Carlo methods in finance*: "Low-discrepancy numbers" (Discrepancy, Halton, Sobol', Niederreiter, pairwise projections, empirical discrepancies) and the "Path construction" part of "Variance reduction techniques"; GL 3.1 (random-walk, Brownian-bridge and PCA constructions of Brownian motion); Oxford QMC lectures (M. Giles / C. Reisinger): <https://people.maths.ox.ac.uk/gilesm/mc/mc/lec13.pdf>, <https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8563>, <https://courses.maths.ox.ac.uk/mod/resource/view.php?id=8564>; Haugh E4703 "Other Topics" slides: <https://martin-haugh.github.io/files/MonteCarlo/MCS_Miscellany_MasterSlides.pdf>; `scipy.stats.qmc` documentation: <https://docs.scipy.org/doc/scipy/reference/stats.qmc.html>. Not on disk: Lemieux, *Monte Carlo and Quasi-Monte Carlo Sampling* (see `rules/99_course_program.md`). The on-disk "quasi-monte carlo" PDF was an econometric application and has been removed.
> **Model course** - Haugh IEOR E4703 (Spring 2017), block (8) "other topics: ... QMC/LDS"; Oxford QMC lectures for the finance setting (randomised QMC, bridge vs PCA)

---
## Learning goals
- State the Koksma–Hlawka inequality and explain why it is an error *bound*, not an error *estimate*.
- Build Halton and Sobol points by hand (radical inverse; direction numbers + Gray code) and know their failure modes.
- Randomise a low-discrepancy set (random shift, digital XOR shift, Owen scrambling) and get honest error bars from independent replicates.
- Reorder the Brownian increments (bridge, PCA) so that the first coordinates carry most of the variance, and measure the effect through the effective dimension.
- Decide when QMC beats MC for a given payoff and dimension, from a fitted RMSE slope rather than a belief.

## Key concepts

**Setting.** Estimate $I(f)=\int_{[0,1)^d} f(u)\,du$ by $\hat I_N=\frac1N\sum_{i=1}^N f(x_i)$ with a deterministic point set $P_N=\{x_1,\dots,x_N\}$. Every finance MC estimator is of this form after the inverse-CDF map $u\mapsto\Phi^{-1}(u)$ and a path construction.

**Star discrepancy.** For boxes anchored at the origin $[0,a)=\prod_j[0,a_j)$,
$$
D_N^*(P_N)=\sup_{a\in[0,1]^d}\left|\frac{\#\{x_i\in[0,a)\}}{N}-\prod_{j=1}^d a_j\right| .
$$
A sequence is *low-discrepancy* if $D_N^*=O\!\left((\log N)^d/N\right)$; i.i.d. uniform points have $D_N^*=O\!\left(\sqrt{\log\log N/N}\right)$ almost surely.

**Koksma–Hlawka inequality.** If $f$ has bounded variation $V_{HK}(f)$ in the sense of Hardy and Krause, then for any point set
$$
\left|\hat I_N - I(f)\right| \le V_{HK}(f)\, D_N^*(P_N).
$$
Consequences: (i) error $O((\log N)^d/N)$ for smooth enough $f$; (ii) the bound is useless for indicators of non-axis-aligned sets (digitals, barriers) where $V_{HK}=\infty$; (iii) neither factor is computable in practice, so error bars come from randomisation (below).

**Halton.** Radical inverse in base $b$: if $n=\sum_k a_k b^k$ then $\phi_b(n)=\sum_k a_k b^{-k-1}$. The Halton point is $x_n=(\phi_{p_1}(n),\dots,\phi_{p_d}(n))$ with the first $d$ primes. In high dimension consecutive large primes give strongly correlated pairwise projections (points on a few lines in the $(x_{j},x_{j+1})$ plane for small $N$); Jäckel's "pairwise projections" section shows them. Fixes: leaped/scrambled Halton, or use Sobol.

**Sobol (base-2 digital net).** For coordinate $j$ choose a primitive polynomial over $\mathbb F_2$ and initial values $m_{j,k}$ (odd, $m_{j,k}<2^k$); direction numbers $v_{j,k}=m_{j,k}/2^k$ follow from the polynomial's recurrence. The $n$-th point is the XOR of the direction numbers selected by the bits of $n$; with **Gray code** $g(n)=n\oplus(n\gg1)$ consecutive points differ in one bit, so
$$
x_{n+1,j}=x_{n,j}\oplus v_{j,c(n)},\qquad c(n)=\text{index of the lowest zero bit of } n .
$$
Use **Joe–Kuo** direction numbers (the ones `scipy.stats.qmc.Sobol` ships). Take $N=2^m$: the first $2^m$ points form a $(t,m,d)$-net and the balance properties hold only at powers of two.

**Lattice rules (GL 5.3).** Rank-1: $x_i=\{i z/N\}$ for a generating vector $z\in\mathbb Z^d$; very good for periodic integrands, apply a periodising transform otherwise.

**Randomised QMC (GL 5.4).** Make each point $U[0,1)^d$ marginally while keeping the low discrepancy:
- *Random shift (Cranley–Patterson):* $x_i\mapsto\{x_i+\Delta\}$, $\Delta\sim U[0,1)^d$.
- *Digital shift:* $x_i\mapsto x_i\oplus\Delta$ (bitwise XOR) — preserves the net structure.
- *Owen (nested uniform) scrambling:* random permutations of digits, nested on the leading digits; for smooth $f$ the RQMC variance is $O(N^{-3}(\log N)^{d-1})$, i.e. RMSE near $N^{-3/2}$ (asymptotic, dimension-dependent).

**RQMC error bars.** Draw $R$ independent randomisations, compute $\hat I^{(1)},\dots,\hat I^{(R)}$ each with $N$ points:
$$
\bar I=\frac1R\sum_r \hat I^{(r)},\qquad s^2=\frac1{R-1}\sum_r(\hat I^{(r)}-\bar I)^2,\qquad
\bar I\pm t_{R-1,0.975}\,\frac{s}{\sqrt R}.
$$
The replicates are i.i.d. and unbiased, so the CLT/t-interval is valid; the within-replicate points are not independent and must never be used for a variance.

**Path construction (GL 3.1; JÄ "Path construction").** With $Z\sim N(0,I_d)$ and covariance $C_{ij}=\min(t_i,t_j)$, any $A$ with $AA^\top=C$ gives $W=AZ$.
- *Incremental (Cholesky):* $W_{t_k}=W_{t_{k-1}}+\sqrt{\Delta t}\,Z_k$; variance spread evenly over coordinates.
- *Brownian bridge:* $W_T=\sqrt T Z_1$, then midpoints conditionally:
$$
W_s\mid W_{t_1},W_{t_2}\sim N\!\left(\frac{(t_2-s)W_{t_1}+(s-t_1)W_{t_2}}{t_2-t_1},\ \frac{(s-t_1)(t_2-s)}{t_2-t_1}\right).
$$
- *PCA:* $A=V\Lambda^{1/2}$ from the eigen-decomposition $C=V\Lambda V^\top$; maximises variance captured by the first $k$ coordinates. Cost $O(d^2)$ per path vs $O(d)$ for bridge.

All three give the same law of the path, so MC prices are identical in distribution; with QMC they differ because the low-dimensional coordinates are the well-distributed ones.

**Effective dimension (ANOVA).** Write $f=\sum_{u\subseteq\{1..d\}}f_u$ with orthogonal components and $\sigma^2=\sum_u\sigma_u^2$. The *truncation* dimension is the smallest $d_T$ with $\sum_{u\subseteq\{1..d_T\}}\sigma_u^2\ge p\,\sigma^2$ (e.g. $p=0.99$); the *superposition* dimension the smallest $d_S$ with $\sum_{|u|\le d_S}\sigma_u^2\ge p\,\sigma^2$. Bridge and PCA lower $d_T$, which is why they help QMC; they do nothing for plain MC variance.

## Common pitfalls
- Using a non-power-of-two $N$ with Sobol, or skipping the first point inconsistently between implementations.
- Treating the $N$ QMC points as i.i.d. to compute a standard error (meaningless). Use $R$ replicates.
- Plotting RMSE against $N$ for a *single* deterministic sequence: the error oscillates; fit slopes on RQMC RMSE.
- Feeding $u=0$ into $\Phi^{-1}$ (the unscrambled Sobol sequence starts at $0$): drop it, or scramble.
- Expecting QMC gains for discontinuous payoffs (digital, barrier) at the rates of smooth ones; smoothing or conditioning first.
- Bridge in $d$ not a power of two needs a careful ordering of the bisection; test the covariance.
- Comparing methods at equal $N$ but unequal cost (PCA is $O(d^2)$ per path): report work-normalised error.

## Code patterns
```python
import numpy as np
from scipy.stats import qmc, norm, t as student_t

def rqmc_estimate(f, d, m, R=32, seed=0):
    """R independent Owen-scrambled Sobol replicates of 2**m points; returns mean and 95% half-width."""
    ests = [f(norm.ppf(qmc.Sobol(d, scramble=True, seed=seed + r).random_base2(m))).mean()
            for r in range(R)]
    ests = np.asarray(ests)
    return ests.mean(), student_t.ppf(0.975, R - 1) * ests.std(ddof=1) / np.sqrt(R)

def bridge_matrix(t):
    """A with A @ A.T = min(t_i, t_j), built by PCA (columns sorted by eigenvalue)."""
    C = np.minimum.outer(t, t)
    lam, V = np.linalg.eigh(C)
    idx = lam.argsort()[::-1]
    return V[:, idx] * np.sqrt(lam[idx])
```
```cpp
// Labs/qlib/include/qlib/sobol.hpp (sketch): Gray-code Sobol, 32-bit integers.
#include <bit>
#include <cstdint>
#include <vector>
namespace qlib {
class Sobol {
public:
    explicit Sobol(std::vector<std::vector<std::uint32_t>> v) : v_(std::move(v)), x_(v_.size(), 0u) {}
    // Fills u with the next point; first call returns the point after 0 (as scipy with the 0 point skipped).
    void next(std::vector<double>& u) {
        const unsigned c = std::countr_one(n_++);        // lowest zero bit of n
        for (std::size_t j = 0; j < x_.size(); ++j) {
            x_[j] ^= v_[j][c];
            u[j] = x_[j] * 0x1p-32;
        }
    }
private:
    std::vector<std::vector<std::uint32_t>> v_;         // Joe-Kuo: v_[j][k] = m_{j,k+1} << (31 - k)
    std::vector<std::uint32_t> x_;
    std::uint32_t n_ = 0;
};
}  // namespace qlib
```

## Self-check questions
1. Why does Koksma–Hlawka give no practical error estimate, and what replaces it in RQMC?
2. Show that $\phi_2$ of $0,1,\dots,7$ is a permutation of $\{0,1/8,\dots,7/8\}$. What property of the net does this illustrate?
3. Why does Gray-code ordering not change the set of the first $2^m$ Sobol points?
4. Explain why a Brownian bridge does not reduce the plain-MC variance of an Asian option but can sharply reduce its RQMC variance.
5. With $R=32$ replicates of $N=2^{12}$ points, what is the total budget, and how would you split it differently if the RMSE slope were close to $-1$?
6. Define truncation and superposition dimension. Which one does PCA target?
7. Why do Halton points in dimensions 30 and 31 look bad for $N=1000$, and how does scrambling fix it?
8. A digital option under Sobol+bridge shows a fitted slope of $-0.6$. Is this consistent with theory? What would you try?
