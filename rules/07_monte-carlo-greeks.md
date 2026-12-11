# Unit 07 - Monte Carlo pricing, variance reduction and simulation Greeks (FD, pathwise, likelihood ratio); Longstaff–Schwartz

> **Class** - 07 (deck: Aula/class-07/class-07-monte-carlo-greeks.pdf; lab: Labs/lab-07-monte-carlo-greeks/)
> **Main book** - Glasserman (GL) Ch. 1–2, Ch. 4 "Variance Reduction Techniques", Ch. 7 "Estimating Sensitivities" (7.1 finite-difference approximations, 7.2 pathwise derivative estimates, 7.3 the likelihood ratio method) and Ch. 8 "Pricing American Options" (8.6 regression-based methods)
> **Other refs** - Jäckel (JÄ) "Variance reduction techniques" and "Greeks" (FD with path recycling, pathwise, likelihood ratio); Hilpisch (HI) "Monte Carlo Simulation" and "Valuation of American Options by Simulation"; Hull 9th Global (HU) 21.6–21.7, 27.8; C++: Armstrong (AM) Ch. 9 (MC pricing) and Ch. 20 (threads), Duffy (DU) Ch. 28–29, 31–32. Haugh E4703 notes: variance reduction <https://martin-haugh.github.io/files/MonteCarlo/MCS_Var_Red_Basic.pdf>, <https://martin-haugh.github.io/files/MonteCarlo/MCS_Var_Red_Advanced.pdf>; **Estimating the Greeks** <https://martin-haugh.github.io/files/MonteCarlo/MCS_Greeks.pdf>; output analysis <https://martin-haugh.github.io/files/MonteCarlo/MCS_Output_Analysis.pdf>
> **Model course** - Columbia IEOR E4703 (Haugh, Spring 2017) blocks (2) output analysis, (3) basic variance reduction, (4) importance and stratified sampling, (6) **Greeks via MC**; NYU FRE 6931 (Capriotti, 2022) "risk in MC (FD, likelihood ratio, pathwise)"

---
## Learning goals
- Report every MC price with a CLT confidence interval and compare estimators by **work-normalised** error.
- Apply antithetics, control variates, stratification and importance sampling and quantify the variance-reduction factor.
- Compute delta, gamma and vega three ways: **bump-and-revalue (with and without common random numbers)**, **pathwise**, **likelihood ratio**; know when each fails.
- Price an American put by **Longstaff–Schwartz** regression and state its bias.

## Key concepts

**Estimator and error.** $\hat V_n=\frac1n\sum_iY_i$, $\sqrt n(\hat V_n-V)\Rightarrow N(0,\sigma_Y^2)$; 95% CI $\hat V_n\pm1.96\,s_Y/\sqrt n$. Efficiency of an estimator with variance per path $\sigma^2$ and cost per path $c$: $1/(\sigma^2c)$; compare RMSE at equal CPU time.

**Variance reduction (GL Ch. 4).**
- *Antithetic:* $\tfrac12[f(Z)+f(-Z)]$; helps when $f$ is monotone in $Z$.
- *Control variate:* $Y-\beta(X-\mathbb EX)$ with $\beta^*=\mathrm{Cov}(Y,X)/\mathrm{Var}X$; variance falls by the factor $1-\rho_{XY}^2$. Natural controls: $S_T$, the geometric Asian for the arithmetic Asian, the BS price of a vanilla.
- *Stratified sampling:* stratify $Z_1$ (or the terminal value via the Brownian bridge of Unit 3) into equiprobable strata with proportional allocation; never increases variance.
- *Importance sampling:* sample $Z\sim N(\mu,I)$, weight by $\exp(-\mu^\top Z+\tfrac12\|\mu\|^2)$; choose $\mu$ to push paths into the payoff region (deep OTM, barriers).

**Finite differences (GL 7.1).** Central difference $\hat\Delta=\frac{\hat V(S_0+h)-\hat V(S_0-h)}{2h}$: bias $O(h^2)$. Variance:
- independent draws at the two bumps: $\mathrm{Var}=O(h^{-2}n^{-1})$, blows up as $h\to0$;
- **common random numbers** (same $Z$ for both bumps) and Lipschitz payoff: $\mathrm{Var}=O(n^{-1})$, $h$ can be small;
- CRN with a discontinuous payoff (digital, barrier): $\mathrm{Var}=O(h^{-1}n^{-1})$.
Gamma by second difference has variance $O(h^{-4})$ without CRN and $O(h^{-1})$ with CRN for a call.

**Pathwise (GL 7.2).** If $Y(\theta)$ is a.s. differentiable and Lipschitz in $\theta$ (with integrable constant), $\partial_\theta\mathbb E Y=\mathbb E\,\partial_\theta Y$. Under GBM, $S_T=S_0e^{(r-q-\sigma^2/2)T+\sigma\sqrt TZ}$, so $\partial S_T/\partial S_0=S_T/S_0$ and $\partial S_T/\partial\sigma=S_T(\sqrt TZ-\sigma T)$:
$$
\Delta^{pw}_{\text{call}}=e^{-rT}\mathbb 1_{\{S_T>K\}}\frac{S_T}{S_0},\qquad
\mathcal V^{pw}_{\text{call}}=e^{-rT}\mathbb 1_{\{S_T>K\}}\,S_T\bigl(\sqrt TZ-\sigma T\bigr).
$$
It **fails** when the payoff is discontinuous (digital: $\partial_\theta\mathbb 1=0$ a.e., estimator is identically 0) and for second derivatives of kinked payoffs (call gamma). It is what AAD differentiates (Unit 8).

**Likelihood ratio (GL 7.3).** Differentiate the density, not the payoff: $\partial_\theta\mathbb E[f(S_T)]=\mathbb E[f(S_T)\,\partial_\theta\ln g_\theta(S_T)]$. With $Z$ recovered from $S_T$:
$$
\Delta^{LR}=e^{-rT}f(S_T)\frac{Z}{S_0\sigma\sqrt T},\qquad
\mathcal V^{LR}=e^{-rT}f(S_T)\Bigl(\frac{Z^2-1}{\sigma}-Z\sqrt T\Bigr),\qquad
\Gamma^{LR}=e^{-rT}f(S_T)\frac{Z^2-1-Z\sigma\sqrt T}{S_0^2\sigma^2T}.
$$
Works for any integrable payoff (digitals, barriers), but the score weights make its variance the largest, and it grows as the time step shrinks for path-dependent payoffs. Mixed estimators (LR near the discontinuity, pathwise elsewhere) or payoff smoothing combine the strengths.

**Longstaff–Schwartz (GL 8.6).** Simulate paths; at each exercise date $t_k$ (backwards) regress the realised discounted cash flow of in-the-money paths on basis functions $\psi_j(S_{t_k})$ (e.g. $1,S,S^2$ or Laguerre); exercise where intrinsic $>$ fitted continuation. Pricing with the fitted rule on an **independent** set of paths gives a low-biased estimate (a sub-optimal stopping rule); in-sample pricing mixes a high bias from foresight.

**Parallel MC.** Split paths into fixed-size chunks, each with its own seeded stream; the result must be bitwise independent of the thread count.

## Common pitfalls
- Bumping without CRN and then shrinking $h$ "for accuracy".
- Pathwise delta for a digital or barrier option: returns 0 or a biased number with tiny variance (looks precise, is wrong).
- LR with Euler paths: the score must use the transition density of the scheme actually simulated.
- Control variate with $\beta$ estimated on the same paths and then reporting the naive CI (small bias, usually acceptable; say so).
- LSM regressing on all paths (including OTM) or reusing the regression paths for pricing without stating the bias direction.
- Comparing estimators by variance per path only, ignoring that pathwise/LR come almost free on the pricing paths while FD needs extra revaluations.

## Code patterns

Python: one set of normals, three delta estimators for a call and a digital.
```python
import numpy as np
def deltas(S0=100., K=100., r=.03, s=.2, T=1., n=10**6, h=0.5, seed=7):
    Z = np.random.default_rng(seed).standard_normal(n); D = np.exp(-r*T)
    ST = lambda S: S*np.exp((r - s*s/2)*T + s*np.sqrt(T)*Z)
    call = lambda x: np.maximum(x - K, 0); dig = lambda x: (x > K).astype(float)
    out = {}
    for name, f in [("call", call), ("digital", dig)]:
        fd = D*(f(ST(S0+h)) - f(ST(S0-h)))/(2*h)                  # CRN: same Z
        pw = D*(ST(S0) > K)*ST(S0)/S0 if name == "call" else np.zeros(n)
        lr = D*f(ST(S0))*Z/(S0*s*np.sqrt(T))
        out[name] = {k: (v.mean(), v.std()/np.sqrt(n)) for k, v in
                     [("fd_crn", fd), ("pathwise", pw), ("lr", lr)]}
    return out
```

C++20 (`Labs/qlib/include/qlib/mc.hpp`): policy-based engine; payoff, model, path generator and estimator are template parameters.
```cpp
namespace qlib {
template <class Model, class Payoff, class Paths, class Stat>
Stat run_mc(const Model& m, const Payoff& f, const Paths& g, std::size_t n, std::uint64_t seed) {
    Stat stat; NormalStream z(seed);
    std::vector<double> normals(g.dim()), path(g.dim());
    for (std::size_t i = 0; i < n; ++i) {
        for (auto& x : normals) x = z.next();
        g.build(normals, path);
        stat.add(f(m.evolve(path)));
    }
    return stat;
}
// Threads: chunk c uses seed base + c; merge Stat objects in chunk order (thread-count independent).
}  // namespace qlib
```

## Self-check questions
1. Derive the bias and variance of the central FD delta with and without CRN; what is the MSE-optimal $h$ in each case?
2. Why is the pathwise estimator unbiased for the call delta but not usable for the call gamma?
3. Derive the LR score for $\sigma$ under GBM.
4. For a digital call, rank FD+CRN, pathwise and LR by bias and by variance.
5. Show that the optimal control-variate coefficient reduces variance by $1-\rho^2$.
6. Why is LSM priced on independent paths a lower bound? What gives an upper bound?
7. How do you make a multithreaded MC result independent of the number of threads?
