# Unit 05 - SDEs, discretisation, Markov property, Feynman–Kac, PDEs and the American free boundary

> **Class** - 05 (deck: Aula/class-05/class-05-sdes-pdes-feynman-kac.pdf; lab: Labs/lab-05-sdes-pdes-feynman-kac/)
> **Main book** - Shreve II (S-II) Ch. 6 "Connections with Partial Differential Equations" (6.2 SDEs, 6.3 Markov property, 6.4 PDEs, 6.6 multidimensional Feynman–Kac) and Ch. 8 "American Derivative Securities" (8.4 finite-expiration American put, 8.5 American call)
> **Other refs** - Rebonato (RE) Ch. 4 (variance and mean reversion in the real and risk-adjusted worlds); Arguin (AR) Ch. 7 "Itô Processes and SDEs" (7.4 numerical simulation) and Ch. 8 "The Markov Property" (Kolmogorov, Feynman–Kac); Øksendal (ØK) Ch. 5, 7, 8 and Ch. 10 (optimal stopping); Steele (ST) Ch. 9, 11 and 15 "The Feynman–Kac Connection"; Karatzas–Shreve (KS) Ch. 4–5 (advanced); Glasserman (GL) Ch. 6 "Discretization Methods"; Jäckel (JÄ) "Process driven sampling" (strong vs weak convergence, Euler/Milstein); Hull 9th Global (HU) 21.8 (finite differences). C++: Duffy (DU) Ch. 20–21, Schlögl (SC) Ch. 5. Haugh MC notes on SDEs: <https://martin-haugh.github.io/files/MonteCarlo/MCS_SDEs.pdf>
> **Model course** - NYU FRE-GY 6233 (Spring 2026) week 6 "PDE approach" (S-II Ch. 6) and week 9 "American option by finite differences"; Columbia IEOR E4703 (Haugh) block (5) "SDE simulation and multilevel"; NYU Courant (Goodman) "diffusions" module

---
## Learning goals
- State existence/uniqueness for SDEs and solve GBM, OU/Vasicek and know the CIR transition law.
- Derive the generator, the Kolmogorov backward equation and the Feynman–Kac representation.
- Discretise SDEs with Euler and Milstein; measure **strong** and **weak** orders.
- Solve the Black–Scholes PDE by Crank–Nicolson; solve the American put as a **linear complementarity problem** (PSOR or Brennan–Schwartz).

## Key concepts

**Existence and uniqueness (ØK Ch. 5).** $dX_t=\beta(t,X_t)\,dt+\gamma(t,X_t)\,dW_t$, $X_0=x$, has a unique strong solution on $[0,T]$ if $\beta,\gamma$ are globally Lipschitz in $x$ and satisfy linear growth $|\beta|+|\gamma|\le C(1+|x|)$. CIR's $\sqrt{x}$ is not Lipschitz at 0; existence/uniqueness there uses Yamada–Watanabe.

**Closed forms.**
$$
\text{GBM: } S_t=S_0e^{(\mu-\sigma^2/2)t+\sigma W_t};\qquad
\text{OU: } dX=\kappa(\theta-X)dt+\sigma dW\Rightarrow X_t\mid X_0\sim N\!\Bigl(\theta+(X_0-\theta)e^{-\kappa t},\ \tfrac{\sigma^2}{2\kappa}(1-e^{-2\kappa t})\Bigr).
$$
CIR $dr=\kappa(\theta-r)dt+\sigma\sqrt r\,dW$: $r_t$ given $r_0$ is a scaled non-central $\chi^2$ with $4\kappa\theta/\sigma^2$ degrees of freedom; $r$ stays positive iff $2\kappa\theta\ge\sigma^2$ (Feller).

**Markov property and generator (S-II 6.3).** Solutions of SDEs are Markov: $\mathbb E[h(X_T)\mid\mathcal F_t]=g(t,X_t)$. Generator $\mathcal A f=\beta f_x+\tfrac12\gamma^2f_{xx}$.

**Feynman–Kac (S-II 6.4).** Let $X$ solve the SDE, $h$ a payoff, $r(t,x)$ a discount rate. If $f(t,x)=\mathbb E^{t,x}\bigl[e^{-\int_t^Tr(u,X_u)du}h(X_T)\bigr]$ is $C^{1,2}$ (with growth conditions), it solves
$$
f_t+\beta f_x+\tfrac12\gamma^2f_{xx}-rf=0,\qquad f(T,x)=h(x).
$$
Proof idea: $e^{-\int_0^tr}f(t,X_t)$ is a martingale; set its $dt$ term to zero. Black–Scholes is the case $\beta=rx$, $\gamma=\sigma x$:
$$
V_t+rSV_S+\tfrac12\sigma^2S^2V_{SS}-rV=0 .
$$
**Euler and Milstein (GL Ch. 6).** On a grid of step $h$:
$$
\text{Euler: } \hat X_{k+1}=\hat X_k+\beta h+\gamma\sqrt h\,Z_{k+1};\qquad
\text{Milstein: } +\tfrac12\gamma\gamma_x\,h\,(Z_{k+1}^2-1).
$$
Strong error $\mathbb E|X_T-\hat X_T|=O(h^{p_s})$, weak error $|\mathbb E f(X_T)-\mathbb Ef(\hat X_T)|=O(h^{p_w})$. Under smoothness: Euler $p_s=\tfrac12$, $p_w=1$; Milstein $p_s=1$, $p_w=1$. Measure strong error with the **same Brownian path** at coarse and fine levels (sum fine increments). **CIR full truncation:** use $r^+=\max(r,0)$ in drift and diffusion, keep the unclipped state.

**Crank–Nicolson.** In $\tau=T-t$ and $x=\ln S$ (constant coefficients), $\theta$-scheme with $\theta=\tfrac12$:
$$
(I-\tfrac{\Delta\tau}{2}L)\,u^{n+1}=(I+\tfrac{\Delta\tau}{2}L)\,u^n,
$$
$L$ the tridiagonal discretisation of $\tfrac12\sigma^2\partial_{xx}+(r-q-\tfrac12\sigma^2)\partial_x-r$; solve with the Thomas algorithm in $O(M)$. Error $O(\Delta\tau^2+\Delta x^2)$ for smooth data; the kink of the payoff can cause oscillations — use a few implicit (Rannacher) steps first and put the strike on a node or cell midpoint.

**American put as an LCP (S-II Ch. 8).** With $g=(K-S)^+$:
$$
V_t+\mathcal L_{BS}V\le0,\quad V\ge g,\quad (V_t+\mathcal L_{BS}V)(V-g)=0 .
$$
Continuation region $S>S^*(t)$, exercise region $S\le S^*(t)$; smooth fit $V_S(t,S^*)=-1$. Discretely: at each step solve $A u\ge b$, $u\ge g$, $(Au-b)^\top(u-g)=0$ by **PSOR** (projected SOR, $u_i\leftarrow\max(g_i,\,u_i+\omega(\text{GS update}-u_i))$) or **Brennan–Schwartz** (one projected tridiagonal sweep, valid for a put because the exercise region is a single interval at low $S$).

## Common pitfalls
- Measuring "strong error" against a different Brownian path (gives the wrong slope).
- Fitting a convergence slope where statistical error dominates: increase paths until MC error is far below the bias at the finest step.
- Euler for CIR with reflection or absorption at zero instead of full truncation; taking $\sqrt{\cdot}$ of a negative number.
- Explicit FD with $\Delta\tau>\Delta x^2/\sigma^2$: unstable. CN is unconditionally stable but not oscillation-free.
- Boundary conditions: far-field $S_{\max}$ too close to the strike, or a Dirichlet value that ignores discounting.
- Brennan–Schwartz applied to a payoff whose exercise region is not one interval.

## Code patterns

Python: strong/weak error slopes for Euler vs Milstein on GBM.
```python
import numpy as np
def gbm_errors(mu=0.05, s=0.3, T=1.0, P=200_000, levels=range(2, 9), seed=1):
    rng = np.random.default_rng(seed); nf = 2**max(levels)
    dW = rng.standard_normal((P, nf)) * np.sqrt(T/nf); X_T = np.exp((mu-s*s/2)*T + s*dW.sum(1))
    out = []
    for l in levels:
        n = 2**l; h = T/n; dWc = dW.reshape(P, n, -1).sum(2)
        e = m = np.ones(P)
        for k in range(n):
            e = e + mu*e*h + s*e*dWc[:, k]
            m = m + mu*m*h + s*m*dWc[:, k] + 0.5*s*s*m*(dWc[:, k]**2 - h)
        out.append((h, np.mean(abs(e-X_T)), np.mean(abs(m-X_T)), abs(e.mean()-X_T.mean())))
    return np.array(out)   # fit log(err) on log(h): slopes ~0.5, ~1.0, ~1.0
```

C++20 (`Labs/qlib/include/qlib/fd_pde.hpp`): Thomas solve, the kernel of CN and Brennan–Schwartz.
```cpp
namespace qlib {
// Solves a_i x_{i-1} + b_i x_i + c_i x_{i+1} = d_i in place (d becomes x). O(n), no pivoting:
// requires diagonal dominance, which CN on the BS operator gives.
inline void thomas(std::span<const double> a, std::span<double> b,
                   std::span<const double> c, std::span<double> d) {
    const size_t n = d.size();
    for (size_t i = 1; i < n; ++i) { const double w = a[i] / b[i-1]; b[i] -= w * c[i-1]; d[i] -= w * d[i-1]; }
    d[n-1] /= b[n-1];
    for (size_t i = n - 1; i-- > 0;) d[i] = (d[i] - c[i] * d[i+1]) / b[i];
}
}  // namespace qlib
```

## Self-check questions
1. Verify by Itô that the OU closed form solves the SDE and compute its stationary law.
2. Derive the Kolmogorov backward equation from the martingale property of $\mathbb E[h(X_T)\mid\mathcal F_t]$.
3. State Feynman–Kac with a state-dependent discount rate and apply it to a zero-coupon bond under Vasicek.
4. Derive the Milstein correction term from Itô's formula applied to $\gamma(X)$.
5. Why is Euler's weak order 1 but strong order 1/2?
6. Write the LCP for the American put and explain smooth fit.
7. Why does Crank–Nicolson oscillate near the strike, and what do Rannacher steps fix?
