# Unit 04 - The Itô integral and the Itô–Doeblin formula (one and several dimensions)

> **Class** - 04 (deck: Aula/class-04/class-04-ito-calculus.pdf; lab: Labs/lab-04-ito-calculus/)
> **Main book** - Shreve II (S-II) Ch. 4, sections 4.1–4.4 and 4.6, with the S-II Solution Manual Ch. 4
> **Other refs** - Arguin (AR) Ch. 5 "Itô Calculus" and Ch. 6 "Multivariate Itô Calculus"; Øksendal (ØK) Ch. 3 "Itô Integrals" and Ch. 4 "The Itô Formula and the Martingale Representation Theorem"; Steele (ST) Ch. 6–8; Klebaner (KL) Ch. 4; Karatzas–Shreve (KS) Ch. 3 (advanced); Hull 9th Global (HU) Ch. 14 "Wiener processes and Itô's lemma". RNG layer: Jäckel (JÄ) "Pseudo-random numbers" and "Non-uniform variates"; Duffy (DU) Ch. 26. Haugh notes: <https://martin-haugh.github.io/files/ContinuousFE/stochastic_calculus.pdf>
> **Model course** - Columbia IEOR E4707 (Haugh) T2 "stochastic calculus" (2.5 lectures); NYU FRE-GY 6233 week 3 (Itô, S-II Ch. 4); MIT 18.S096 (Fall 2013) S18 "Itō Calculus"

---
## Learning goals
- Construct $\int_0^T\Delta_t\,dW_t$ for simple integrands and extend it by the Itô isometry.
- State and use the Itô–Doeblin formula for Itô processes, in one and several dimensions, and the product rule.
- Compute quadratic and cross variations; apply Lévy's characterisation.
- State the martingale representation theorem and explain why it gives completeness.
- See numerically that left-point (Itô) and midpoint (Stratonovich) sums converge to different limits.

## Key concepts

**Simple integrands.** If $\Delta_t=\Delta_{t_j}$ on $[t_j,t_{j+1})$ with $\Delta_{t_j}$ $\mathcal F_{t_j}$-measurable,
$$
I_t=\int_0^t\Delta_u\,dW_u=\sum_{j<k}\Delta_{t_j}(W_{t_{j+1}}-W_{t_j})+\Delta_{t_k}(W_t-W_{t_k}),\quad t\in[t_k,t_{k+1}] .
$$
**Properties (S-II 4.2–4.3).** For adapted $\Delta$ with $\mathbb E\int_0^T\Delta_u^2du<\infty$: $I_t$ is a continuous martingale; **Itô isometry** $\mathbb E[I_t^2]=\mathbb E\int_0^t\Delta_u^2\,du$; quadratic variation $[I,I]_t=\int_0^t\Delta_u^2\,du$. The general integral is the $L^2$ limit of simple approximations. The evaluation point must be the **left** endpoint (non-anticipating); that is why $I$ is a martingale.

**Canonical example.** $\displaystyle\int_0^TW_t\,dW_t=\tfrac12W_T^2-\tfrac12T$. The midpoint (Stratonovich) sum converges instead to $\tfrac12W_T^2$: the gap is $\tfrac12[W,W]_T=\tfrac12T$.

**Itô process.** $X_t=X_0+\int_0^t\Delta_u\,dW_u+\int_0^t\Theta_u\,du$, with $[X,X]_t=\int_0^t\Delta_u^2du$, written $dX=\Delta\,dW+\Theta\,dt$, $dX\,dX=\Delta^2dt$.

**Itô–Doeblin formula (S-II 4.4).** For $f\in C^{1,2}$,
$$
df(t,X_t)=f_t\,dt+f_x\,dX_t+\tfrac12 f_{xx}\,dX_t\,dX_t
=\Bigl(f_t+\Theta f_x+\tfrac12\Delta^2f_{xx}\Bigr)dt+\Delta f_x\,dW_t .
$$
Example: $S_t=S_0\exp\bigl(\sigma W_t+(\alpha-\tfrac12\sigma^2)t\bigr)$ solves $dS=\alpha S\,dt+\sigma S\,dW$.

**Multidimensional (S-II 4.6).** For $W=(W^1,\dots,W^d)$ independent, $dW^i dW^j=\delta_{ij}dt$; for correlated BMs $dW^i dW^j=\rho_{ij}dt$. For $f(t,x_1,\dots,x_m)$,
$$
df=f_t\,dt+\sum_i f_{x_i}dX^i+\tfrac12\sum_{i,j}f_{x_ix_j}\,dX^i\,dX^j .
$$
**Product rule:** $d(XY)=X\,dY+Y\,dX+dX\,dY$.

**Lévy's characterisation.** A continuous martingale $M$ with $M_0=0$ and $[M,M]_t=t$ is a Brownian motion. Used to show that $\int\mathrm{sgn}(W)\,dW$ or a correlated combination $\rho W^1+\sqrt{1-\rho^2}W^2$ is a BM.

**Martingale representation (statement; ØK Ch. 4, S-II 5.3).** If $W$ is a BM and $\{\mathcal F_t\}$ is its natural filtration, every square-integrable $\mathcal F_T$-measurable $F$ satisfies $F=\mathbb EF+\int_0^T\Gamma_u\,dW_u$ for a unique adapted $\Gamma$. With the measure change of Unit 6 this delivers completeness: $\Gamma$ is the hedge.

**Reproducible randomness (quant-dev).** Use a counter- or seed-addressed generator (`std::mt19937_64` with a fixed seed per stream), map uniforms to normals by an **inverse CDF** (Acklam/Wichura-type rational approximation refined by one Newton or Halley step) so that the $k$-th normal is a function of the $k$-th uniform: this is required later for QMC and for common random numbers.

## Common pitfalls
- Evaluating the integrand at the right endpoint or midpoint and still calling it Itô.
- Dropping the $\tfrac12f_{xx}\,dX\,dX$ term, or keeping $dt\,dW$ and $dt^2$ terms.
- Confusing the isometry (second moment of the integral) with the quadratic variation (a pathwise random variable).
- Treating a local martingale as a martingale without checking integrability ($\mathbb E\int\Delta^2<\infty$ is sufficient).
- Seeding each thread with `seed + thread_id` from `std::random_device` output: streams are not reproducible and may overlap; use fixed seeds or skip-ahead.
- Box–Muller with an MT stream breaks the one-uniform-one-normal mapping QMC needs.

## Code patterns

Python: Itô vs Stratonovich sums and the isometry.
```python
import numpy as np
rng = np.random.default_rng(42)
P, n, T = 100_000, 1_000, 1.0
dW = rng.standard_normal((P, n)) * np.sqrt(T/n)
W = np.hstack([np.zeros((P, 1)), np.cumsum(dW, axis=1)])
ito   = np.sum(W[:, :-1] * dW, axis=1)
strat = np.sum(0.5*(W[:, :-1] + W[:, 1:]) * dW, axis=1)
print(np.mean(strat - ito), T/2)                      # gap -> T/2
print(np.mean(ito**2), np.mean(np.sum(W[:, :-1]**2 * (T/n), axis=1)))  # isometry
```

C++20 (`Labs/qlib/include/qlib/rng.hpp`): seeded stream, inverse-normal mapping.
```cpp
namespace qlib {
double inv_norm(double u);                 // rational approximation + one Halley step
class NormalStream {
    std::mt19937_64 eng_;
public:
    explicit NormalStream(std::uint64_t seed) : eng_(seed) {}
    double next() {                          // (0,1): never 0, never 1
        const double u = (static_cast<double>(eng_() >> 11) + 0.5) * 0x1.0p-53;
        return inv_norm(u);
    }
};
}  // namespace qlib
```

## Self-check questions
1. Prove the Itô isometry for simple integrands. Where is adaptedness used?
2. Compute $\int_0^TW_t^2\,dW_t$ with Itô's formula applied to $W^3$.
3. Use Itô on $\ln S_t$ to solve the GBM SDE; why is the drift of $\ln S$ equal to $\alpha-\tfrac12\sigma^2$?
4. For correlated $W^1,W^2$ with correlation $\rho$, compute $d(W^1W^2)$ and $\mathbb E[W^1_tW^2_t]$.
5. Use Lévy's theorem to show $B_t=\int_0^t\mathrm{sgn}(W_s)\,dW_s$ is a BM.
6. Why does the Stratonovich sum fail to be a martingale?
7. Why must the inverse-CDF method (not Box–Muller) be used when uniforms come from a low-discrepancy sequence?
