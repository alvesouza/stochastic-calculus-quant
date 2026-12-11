# Unit 12 - Yield-curve construction and the risk-free rate: bootstrapping, multi-curve, OIS/SOFR/€STR/CDI, DV01 and key-rate deltas

> **Class** - 12 (deck: Aula/class-12/class-12-yield-curve-risk-free.pdf; lab: Labs/lab-12-yield-curve-risk-free/)
> **Main book** - Henrard, *Interest Rate Modelling in the Multi-Curve Framework* (epub): Ch. 2 (The Multi-curve Framework Foundations), Ch. 4 (Interpolation), Ch. 5 (Curve Calibration; 5.6 Root-finding and Jacobian; 5.13 Examples of standard curves), Ch. 6 (More Instruments: OIS, compounded coupons, 6.7 Portfolio hedging), Appendix B (Conventions), Appendix C.3 (Algorithmic differentiation)
> **Other refs** - Hull 9th Global Ch. 4 (Interest rates: 4.5 Treasury zero rates, 4.6 forward rates, 4.8–4.9 duration/convexity), Ch. 6 (Interest rate futures), Ch. 7 (Swaps), **Ch. 9 (OIS discounting, credit issues, and funding costs: 9.1 the risk-free rate, 9.2 the OIS rate, 9.3 OIS discounting)**, Ch. 33 (Swaps revisited); Nawalkha–Soto–Beliaeva Ch. 2 and **Ch. 9 (Key Rate Durations)**; Jarrow Ch. 4 (Term Structure); **Carreira–Brostowicz Ch. 3 (BRL rates; DI1; "my first numéraire") and Ch. 4 (zero curve, smoothing, sensitivities, P&L attribution)**; B3 Curves Manual: <https://www.b3.com.br/data/files/DF/86/34/95/4F58A8103234E0A8AC094EA8/Curves%20Manual.pdf>; data pages: US Treasury par yields <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve>, NY Fed SOFR <https://www.newyorkfed.org/markets/reference-rates/sofr> (API <https://markets.newyorkfed.org/static/docs/markets-api.html>), ECB €STR <https://www.ecb.europa.eu/stats/financial_markets_and_interest_rates/euro_short-term_rate/html/index.en.html>, BCB SGS <https://www3.bcb.gov.br/sgspub/>. Not on disk: Andersen–Piterbarg Vol. I, Tuckman–Serrat 4th ed. (see `rules/99_course_program.md`).
> **Model course** - Capriotti, Columbia IEOR E4724 (term structures; AAD for IR risk); Columbia MATH GR5260 (yield-curve construction lab); NYU FRE-GY 7851 Interest Rate Derivatives: <https://engineering.nyu.edu/sites/default/files/2024-01/FRE-GY7851-Shang.pdf>; Haugh E4706 block (3) term-structure lattice models as background

---
## Learning goals
- Convert between compounding conventions and day counts (ACT/360, ACT/365F, 30/360, business/252).
- Explain what "the risk-free rate" means after the move from LIBOR to overnight rates (SOFR, €STR, CDI) and why OIS is the discounting proxy.
- Bootstrap a curve from deposits, futures, OIS/swaps and par bonds, with a chosen interpolation, and reprice every input exactly.
- Build discount and projection curves separately (multi-curve) and the BRL Pré curve from DI1 settlements.
- Compute DV01, bucketed key-rate deltas and transform zero-rate sensitivities into par-quote (hedge) sensitivities with the Jacobian; get them by bump and by AAD.

## Key concepts

**Discount factors and rates.** With $P(0,T)$ the price of 1 unit paid at $T$:
$$
P=e^{-z_cT}\ \text{(continuous)},\quad P=(1+z_a)^{-T}\ \text{(annual)},\quad P=\frac{1}{1+L\tau}\ \text{(simple)},\quad
P_{\text{BRL}}=(1+r)^{-du/252}\ \text{(business days)} .
$$
Simple forward over $[t_1,t_2]$ with accrual $\tau$: $F(t_1,t_2)=\frac1\tau\big(\frac{P(t_1)}{P(t_2)}-1\big)$; instantaneous forward $f(t)=-\partial_t\ln P(0,t)$.

**Risk-free rate (Hull 9.1–9.3).** Treasury yields sit below a funding rate (tax, regulatory and liquidity demand); unsecured term rates (LIBOR) carry bank credit. Overnight rates — SOFR (secured, NY Fed), €STR (unsecured, ECB), CDI (Brazilian interbank) — are the closest observable risk-free proxies, and OIS swaps on them give the discount curve for collateralised derivatives.

**Compounded overnight rate.** Over an accrual period with daily fixings $r_i$ and day fractions $\delta_i$:
$$
R=\frac1\tau\Big[\prod_i(1+r_i\delta_i)-1\Big]\ (\text{SOFR, €STR: ACT/360}),\qquad
\text{CDI factor}=\prod_i(1+\text{CDI}_i)^{1/252}.
$$
Single-curve OIS par rate (fixed leg accruals $\tau_i$): $S_{\text{OIS}}(T_n)=\dfrac{1-P_D(T_n)}{\sum_i\tau_iP_D(T_i)}$.

**Multi-curve (Henrard Ch. 2–3).** Discount with the OIS curve $P_D$; project each index (term SOFR, EURIBOR 3M/6M, …) from its own forward curve, e.g. via pseudo-discount factors $P_X$:
$$
F^X_j=\frac1{\tau_j}\Big(\frac{P_X(t_{j-1})}{P_X(t_j)}-1\Big),\qquad
S=\frac{\sum_j\tau_jP_D(t_j)F^X_j}{\sum_i\tau_iP_D(t_i)} .
$$
Calibrate $P_D$ first (OIS), then $P_X$ given $P_D$ (or both jointly when instruments entangle, Henrard 5.7).

**Bootstrapping (Henrard Ch. 5).** Unknowns: curve values $z\in\mathbb R^n$ at pillars (one per instrument). Residuals $R_i(z)=$ model PV (or model par rate − quote) of instrument $i$. Solve $R(z)=0$ by Newton:
$$
z\leftarrow z-J^{-1}R(z),\qquad J_{ik}=\frac{\partial R_i}{\partial z_k}\ \text{(Henrard 5.6)} .
$$
With local interpolation and sorted maturities $J$ is (near) lower-triangular, which is why sequential bootstrapping works.

**Interpolation (Henrard Ch. 4).** Linear on $\ln P$ ⇔ piecewise-flat instantaneous forwards (local, robust, saw-tooth forwards). Linear on zero rates: smoother but non-flat forwards with kinks. Natural cubic spline on zeros: smooth but **non-local** (one quote moves forwards far away; hedges leak). Monotone convex (Hagan–West): positive, continuous forwards, local. **BRL flat-forward 252** (B3 Curves Manual): between DI1 vertices $du_1<du<du_2$,
$$
P(du)=P(du_1)\left(\frac{P(du_2)}{P(du_1)}\right)^{\frac{du-du_1}{du_2-du_1}},
$$
i.e. log-linear in business days. A DI1 contract's settlement price is $\text{PU}=100{,}000/(1+r)^{du/252}$.

**Treasury par curve.** For a par bond with coupon $c$ paid $m$ times a year, $1=\frac cm\sum_{i=1}^{n}P(t_i)+P(t_n)$; solve for $P(t_n)$ maturity by maturity, interpolating the par yields at missing coupon dates (check the Treasury methodology for the compounding basis of the published par yields).

**Risk.** DV01 $=-\frac{\partial V}{\partial y}\times10^{-4}$ for a parallel 1 bp shift (state the sign convention). **Key-rate deltas** (NSB Ch. 9; Henrard 6.7): $\partial V/\partial q_k$ for each input quote $q_k$ bumped 1 bp and the curve re-bootstrapped. Because the bootstrap is a smooth map $q\mapsto z(q)$,
$$
\sum_k\frac{\partial V}{\partial q_k}=\frac{dV}{d\epsilon}\Big|_{q+\epsilon\mathbf 1}\quad\text{(to first order: key rates sum to the parallel par DV01).}
$$
**Par-to-zero transform** (implicit function theorem). With residuals of the form $R_i=\text{model}_i(z)-q_i$, $\partial z/\partial q=J^{-1}$, so
$$
\nabla_qV^\top=\nabla_zV^\top J^{-1}\quad\Longleftrightarrow\quad\nabla_qV=J^{-\top}\nabla_zV .
$$
**AAD for curve risk** (Henrard C.3; Unit 8): one adjoint sweep gives $\nabla_zV$ for any number of pillars; one linear solve with $J^\top$ gives all par sensitivities. Hedge notionals: $h=-(\partial\text{PV}_{\text{hedges}}/\partial q)^{-1}\nabla_qV$ with the curve instruments themselves as hedges (each hedges exactly one bucket).

## Common pitfalls
- Business days vs calendar days: DI1 uses the B3 holiday calendar; off-by-one holiday errors move vertices by more than 0.1 bp.
- Mixing ACT/360 money-market rates with ACT/365 zero rates without conversion.
- Bootstrapping a swap whose final pillar is not the last unknown (non-square or singular $J$).
- Treating key-rate deltas from zero-rate bumps as hedge ratios: hedges are against *quotes*.
- Cubic splines producing negative or oscillating forwards near the short end.
- Forgetting that FD key-rate bumps need a re-bootstrap for each bump (cost $n$ calibrations; AAD + IFT avoids it).
- Using the Fed GSW curve or Treasury yields as "the" risk-free curve for collateralised swaps.

## Code patterns
```python
import numpy as np

def bootstrap_par(c, m=2):
    """Par yields c[k] for maturities (k+1)/m, already interpolated onto the coupon grid -> DFs."""
    P = np.empty(len(c))
    for n, cn in enumerate(c):
        P[n] = (1 - cn / m * P[:n].sum()) / (1 + cn / m)   # 1 = c/m * sum P + P_n
    return P

def flat_forward_252(du, du_v, P_v):
    """B3 DI x Pre interpolation between vertices (business days)."""
    return np.exp(np.interp(du, du_v, np.log(P_v)))
```
```cpp
// Labs/qlib/include/qlib/curve.hpp (sketch): Newton bootstrap, pluggable interpolation.
#include <functional>
#include <vector>
namespace qlib {
enum class Interp { LogLinear, FlatForward252, MonotoneConvex };
struct Curve {
    std::vector<double> t, z;                     // pillars and unknowns (e.g. log DFs)
    Interp interp = Interp::LogLinear;
    double df(double s) const;                    // interpolation per `interp`
};
using Residual = std::function<double(const Curve&)>;   // model par rate - quote
// Newton with a finite-difference Jacobian; returns J for the par-to-zero risk transform.
std::vector<std::vector<double>> bootstrap(Curve& c, const std::vector<Residual>& inst,
                                           double tol = 1e-14, int max_iter = 50);
}  // namespace qlib
```

## Self-check questions
1. Why is linear interpolation on $\ln P$ equivalent to piecewise-constant forwards?
2. Derive the OIS par rate formula from the telescoping of compounded overnight rates.
3. Show that the flat-forward-252 rule is log-linear interpolation in business days, and compute $P$ halfway between two DI1 vertices.
4. Why do key-rate deltas from par bumps sum to the parallel DV01, while zero-rate bucket deltas need not equal par hedge amounts?
5. Derive $\nabla_qV=J^{-\top}\nabla_zV$ from the implicit function theorem. What does AAD add?
6. In a multi-curve setup, which curve does a 3M-index swap's PV depend on through the fixed leg, and which through the floating leg?
7. What does Hull 9.1 give as reasons the Treasury rate is not used as the risk-free rate for derivatives?
