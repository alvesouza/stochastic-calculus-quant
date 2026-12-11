# Unit 14 - Short-rate, HJM and LMM models; caps, floors, swaptions; rates vega buckets

> **Class** - 14 (deck: Aula/class-14/class-14-short-rate-hjm-lmm.pdf; lab: Labs/lab-14-short-rate-hjm-lmm/)
> **Main book** - Pelsser, *Efficient Methods for Valuing Interest Rate Derivatives*: Ch. 4 (Forward-risk-adjusted measure), Ch. 5 (Hull–White model; 5.3 trinomial tree), Ch. 8 (LIBOR and Swap Market Models), Ch. 9 (Markov-Functional), Ch. 11 (Convexity Correction); Hull 9th Global Ch. 29 (Standard market models), Ch. 31 (Models of the short rate), Ch. 32 (HJM, LMM, and multiple zero curves)
> **Other refs** - Rebonato (RE) Ch. 19–22 (LMM volatility and correlation, calibration, instantaneous volatility and correlation of forward rates) and Ch. 26 (swaption-matrix dynamics); Shreve II Ch. 10 (Term-Structure Models: 10.3 HJM, 10.4 Forward LIBOR Model); Baxter–Rennie Ch. 5 (Interest rates); Jarrow Ch. 14 (Swaps, Caps, Floors, and Swaptions) and Ch. 15 (Exotics); Glasserman 3.3 (Gaussian short rate), 3.4 (square-root diffusions), 3.6–3.7 (forward rate models); Jäckel "Monte Carlo in the BGM/J framework" (factorisation, Bermudan swaptions, calibration to European swaptions, predictor–corrector); Schlögl Ch. 8 (HJM in C++); Henrard Ch. 7 (Options and Spread Modelling; 7.9 Libor market model on multiple curves) and Appendix A (Gaussian HJM); Nawalkha–Soto–Beliaeva Ch. 8 (hedging with swaps and IR options using the LMM); Carreira–Brostowicz Ch. 7 (IDI options, DI future options). **No free cap/swaption vol source was found**: use textbook grids (Pelsser Ch. 10; Jäckel "Calibration to European swaptions"). Not on disk: Andersen–Piterbarg, Brigo–Mercurio (see `rules/99_course_program.md`).
> **Model course** - Capriotti, Columbia IEOR E4724 (HJM, short-rate models with practical calibration, AAD for IR risk): <http://doc.sis.columbia.edu/subj/IEOR/E4724-20253-001/>; NYU FRE-GY 7851 Interest Rate Derivatives: <https://engineering.nyu.edu/sites/default/files/2024-01/FRE-GY7851-Shang.pdf>; Haugh E4706 block (3) (Ho–Lee, BDT lattices) as background; MIT 18.S096 S24 (HJM)

---
## Learning goals
- Price caplets, floorlets and European swaptions with Black (lognormal) and Bachelier (normal) formulas, under the right forward/annuity measure.
- Build a Hull–White trinomial tree that fits today's curve and calibrate $(a,\sigma)$ to a co-terminal swaption strip.
- State the HJM no-arbitrage drift condition and derive Hull–White as a Gaussian HJM special case.
- Simulate the LMM under the terminal or spot measure with predictor–corrector drifts; price caps and a Bermudan swaption (LSM lower bound).
- Produce vega buckets (expiry × tenor) and read the correlation risk of a Bermudan.

## Key concepts

**Market models (Hull Ch. 29).** Caplet on the forward $F_j$ for $[T_{j-1},T_j]$, accrual $\tau_j$, fixing $T_{j-1}$, paid $T_j$; under $\mathbb Q^{T_j}$, $F_j$ is a martingale:
$$
\text{Cpl}^{\text{Black}}=\tau_jP(0,T_j)\big[F_jN(d_1)-KN(d_2)\big],\quad d_{1,2}=\frac{\ln(F_j/K)\pm\frac12\sigma^2T_{j-1}}{\sigma\sqrt{T_{j-1}}};
$$
$$
\text{Cpl}^{\text{Bachelier}}=\tau_jP(0,T_j)\big[(F_j-K)N(d)+\sigma_N\sqrt{T_{j-1}}\,n(d)\big],\quad d=\frac{F_j-K}{\sigma_N\sqrt{T_{j-1}}}.
$$
Payer swaption on swap rate $S$ with annuity $A(t)=\sum_i\tau_iP(t,T_i)$ (numeraire of the swap measure): $\text{PS}=A(0)\,[SN(d_1)-KN(d_2)]$ (Black) or the Bachelier analogue. With negative or near-zero rates, normal vols are the quoting standard.

**Hull–White (Pelsser Ch. 5; Hull Ch. 31).** $dr=(\theta(t)-ar)\,dt+\sigma\,dW$ under $\mathbb Q$. With $B(t,T)=\frac{1-e^{-a(T-t)}}{a}$, $P(t,T)=A(t,T)e^{-B(t,T)r_t}$. European call on a ZCB maturing at $S$, expiry $T$, strike $K$:
$$
\text{ZBC}=P(0,S)N(h)-KP(0,T)N(h-\sigma_p),\quad
\sigma_p=\frac{\sigma}{a}\big(1-e^{-a(S-T)}\big)\sqrt{\frac{1-e^{-2aT}}{2a}},\quad
h=\frac1{\sigma_p}\ln\frac{P(0,S)}{KP(0,T)}+\frac{\sigma_p}2 .
$$
Caplets are ZB puts; European swaptions are portfolios of ZB options by Jamshidian's decomposition.

**Trinomial tree (Pelsser 5.3; Hull Ch. 31).** Build the tree for $x$ with $dx=-ax\,dt+\sigma\,dW$: $\Delta x=\sigma\sqrt{3\Delta t}$, node $j$, $M=-a\Delta t$, normal branching
$$
p_u=\tfrac16+\tfrac12(j^2M^2+jM),\quad p_m=\tfrac23-j^2M^2,\quad p_d=\tfrac16+\tfrac12(j^2M^2-jM),
$$
switching to up/down branching beyond $j_{\max}=\lceil0.184/(a\Delta t)\rceil$ to keep probabilities positive. Then shift each time slice by $\alpha_i$ (forward induction of Arrow–Debreu prices $Q_{i,j}$) so that the tree reprices $P(0,t_{i+1})$ exactly:
$$
\alpha_i=\frac1{\Delta t}\ln\frac{\sum_jQ_{i,j}e^{-j\Delta x\Delta t}}{P(0,t_{i+1})}.
$$
Test: tree ZCB prices vs $P(0,T)$ to $10^{-8}$; tree ZB option vs the closed form.

**HJM (S-II 10.3; Hull Ch. 32).** For instantaneous forwards $df(t,T)=\alpha(t,T)\,dt+\sigma(t,T)\cdot dW_t$ under $\mathbb Q$, no arbitrage requires
$$
\alpha(t,T)=\sigma(t,T)\cdot\int_t^T\sigma(t,u)\,du .
$$
$\sigma(t,T)=\sigma e^{-a(T-t)}$ gives Hull–White (Henrard App. A, Gaussian HJM). In general HJM is non-Markov in $r$; separable volatilities restore a finite state.

**LMM (Pelsser Ch. 8; Glasserman 3.7; Jäckel "BGM/J").** Forwards $L_j$ on $[T_j,T_{j+1}]$, $dL_j/L_j=\mu_j\,dt+\sigma_j(t)\,dW_j$, $d\langle W_j,W_k\rangle=\rho_{jk}dt$. Under $\mathbb Q^{T_{j+1}}$, $\mu_j=0$. Under the terminal measure $\mathbb Q^{T_N}$ and the spot (rolling) measure:
$$
\mu_j^{\text{term}}=-\sigma_j\sum_{k=j+1}^{N-1}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k},\qquad
\mu_j^{\text{spot}}=\sigma_j\sum_{k=\eta(t)}^{j}\frac{\tau_k\rho_{jk}\sigma_kL_k}{1+\tau_kL_k},
$$
$\eta(t)$ = index of the next reset. **Predictor–corrector:** step $\ln L$ with the drift at $L(t)$, recompute the drift at the predicted $\tilde L(t+\Delta)$, step again with the average drift and the *same* Gaussian increments. Factor reduction: PCA of $\rho$ to $m$ factors (Jäckel "factorisation"). Caplets reprice Black (up to MC error) only if the discretisation is consistent. Post-LIBOR, the same machinery applies to backward-looking compounded RFR forwards (forward market model of Lyashenko–Mercurio; not on disk).

**Bermudan swaptions by LSM.** At each exercise date regress discounted continuation values on basis functions of the state (swap rate, annuity, their squares); exercise when intrinsic > fitted continuation. Pricing on an independent set of paths with the frozen rule gives a **lower bound**; the gap to a dual upper bound measures the rule's quality.

**Vega buckets.** For a vol grid $\sigma_{e,t}$ (expiry $e$ × tenor $t$): recalibrate the model after a 1 bp (normal) bump of each node and reprice; the matrix $\partial V/\partial\sigma_{e,t}$ is the heat map. With AAD (Unit 8) plus the implicit function theorem through the calibration, one adjoint sweep gives all buckets. Correlation risk: $\partial V/\partial\rho$ under a parametric $\rho_{jk}=e^{-\beta|T_j-T_k|}$ ($\partial V/\partial\beta$).

## Common pitfalls
- Using the swaption expiry for $T$ in Black but the payment date for discounting inconsistently; caplet vol uses the *fixing* time.
- Calibrating Hull–White to caplets and then pricing a Bermudan whose risk sits in co-terminal swaptions.
- Tree probabilities going negative because $j_{\max}$ switching was skipped.
- LMM Euler steps in $L$ instead of $\ln L$ (negative forwards) or drift frozen at $t$ only (bias for long steps).
- Reporting an LSM in-sample price (regression and valuation on the same paths, biased high) as a lower bound.
- Mixing lognormal and normal vol bumps across buckets.

## Code patterns
```python
import numpy as np
from scipy.stats import norm

def black_caplet(F, K, sigma, T_fix, tau, P_pay):
    sT = sigma * np.sqrt(T_fix); d1 = np.log(F / K) / sT + 0.5 * sT
    return tau * P_pay * (F * norm.cdf(d1) - K * norm.cdf(d1 - sT))

def bachelier_caplet(F, K, sigma_n, T_fix, tau, P_pay):
    s = sigma_n * np.sqrt(T_fix); d = (F - K) / s
    return tau * P_pay * ((F - K) * norm.cdf(d) + s * norm.pdf(d))

def lmm_step_pc(L, sig, rho, tau, dt, dW, j0):
    """One spot-measure predictor-corrector step in log space for forwards j >= j0."""
    def drift(L):
        x = tau * sig * L / (1 + tau * L)
        mu = np.zeros_like(L)
        for j in range(j0, len(L)):
            mu[j] = sig[j] * (rho[j, j0:j + 1] @ x[j0:j + 1])
        return mu
    mu0 = drift(L)
    Lp = L * np.exp((mu0 - 0.5 * sig**2) * dt + sig * dW)
    mu = 0.5 * (mu0 + drift(Lp))
    return L * np.exp((mu - 0.5 * sig**2) * dt + sig * dW)
```
```cpp
// Labs/qlib/include/qlib/hull_white.hpp (sketch)
#include <functional>
#include <vector>
namespace qlib {
struct HullWhiteTree {
    double a, sigma, dt; int jmax;
    std::vector<double> alpha;                        // fitted shifts, one per slice
    // Builds the x-tree and fits alpha_i by forward induction to the curve's discount factors.
    HullWhiteTree(double a, double sigma, double dt, int steps, const std::function<double(double)>& P0);
    double zcb(double T) const;                       // must match P0(T) to 1e-8
};
}  // namespace qlib
```

## Self-check questions
1. Why is the forward rate $F_j$ a martingale under $\mathbb Q^{T_j}$ and the swap rate under the annuity measure? Derive Black's caplet formula from that.
2. Derive the HJM drift condition from requiring $P(t,T)/B_t$ to be a $\mathbb Q$-martingale.
3. Show that $\sigma(t,T)=\sigma e^{-a(T-t)}$ in HJM gives the Hull–White short-rate dynamics.
4. Why does the Hull–White tree switch branching at $j_{\max}$, and why $0.184$?
5. Write the LMM drift under the terminal measure for $N=3$ forwards. Which forward is driftless?
6. Why is LSM a lower bound only with out-of-sample paths?
7. A Bermudan's vega heat map is concentrated on the co-terminal diagonal. Why, and what calibration does that suggest?
8. When would you quote and bump normal rather than lognormal vols?
