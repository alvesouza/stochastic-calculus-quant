# Unit 15 - Local volatility, stochastic volatility and jumps

> **Class** - 15 (deck: Aula/class-15/class-15-local-stoch-vol-jumps.pdf; lab: Labs/lab-15-local-stoch-vol-jumps/)
> **Main book** - Gatheral, *The Volatility Surface*: Ch. 1–3, Ch. 5 (Adding Jumps), Ch. 11 (Volatility Derivatives); Bergomi, *Stochastic Volatility Modeling*: Ch. 2 (Local volatility), Ch. 4–8 (SV intro; variance swaps; Heston; forward variance models; smile of SV models), Ch. 12 (local-stochastic volatility)
> **Other refs** - Rebonato (RE) Ch. 10 (quadratic variation and smiles), Ch. 11–12 (local volatility), Ch. 13 (stochastic volatility), Ch. 14 (jump–diffusion), Ch. 15 (variance gamma), Ch. 16 (displaced diffusions); Derman–Miller–Park Ch. 14–17 (local volatility), Ch. 19–21 (stochastic volatility), Ch. 22–23 (jump-diffusion); Shreve II Ch. 11 (Jump Processes; 11.7 call in a jump model); Klebaner Ch. 9 (Pure Jump Processes); Arguin 10.9 (SV models); Hull 9th Global Ch. 20 (volatility smiles) and 27.1–27.3; Hilpisch "Fourier-Based Option Pricing", "Model Calibration", "General Model Framework"; Haugh E4707 note "Local/Stochastic Vol/Jumps": <https://martin-haugh.github.io/files/ContinuousFE/LocalStochasticJumps.pdf>. Papers not on disk: Andersen (2008) QE scheme for Heston; Albrecher et al. (2007) "The little Heston trap"; Fang & Oosterlee (2008) COS method; Carr & Madan (1999) FFT pricing.
> **Model course** - Haugh IEOR E4707 (Fall 2013) blocks T5 (local and stochastic vol, 2 lectures) and T6 (jump-diffusions, 1 lecture); NYU FRE-GY 6233 weeks 12–13 (jump-diffusion, Shreve II Ch. 11); Cornell ORIE 5610 topic list (local and stochastic vol, Heston, PDE methods)

---
## Learning goals
- Derive Dupire's local volatility from call prices and from total implied variance; extract a stable LV surface from a fitted smile.
- Write the Heston model, its characteristic function in a numerically stable form, and price vanillas by Fourier (Carr–Madan or COS).
- Simulate Heston correctly (full-truncation Euler; QE if Andersen 2008 is added) and validate against Fourier prices.
- Add Merton/Bates jumps and explain which part of the smile (short-dated skew) they fix.
- Price variance swaps model-free from a strip of options and under Heston; compare LV vs SV exotic prices with identical vanillas (model risk).

## Key concepts

**Dupire (Gatheral Ch. 1; Bergomi Ch. 2).** If $dS_t/S_t=(r-q)\,dt+\sigma(S_t,t)\,dW_t$ and call prices $C(K,T)$ are given for all $K,T$, then
$$
\sigma^2(K,T)=\frac{\partial_TC+(r-q)K\,\partial_KC+qC}{\tfrac12K^2\,\partial_{KK}C}.
$$
In total implied variance $w(y,T)=\sigma_{BS}^2(y,T)\,T$ with $y=\ln(K/F_T)$:
$$
\sigma^2_{\text{loc}}=\frac{\partial_Tw}{1-\frac yw\partial_yw+\frac14\left(-\frac14-\frac1w+\frac{y^2}{w^2}\right)(\partial_yw)^2+\frac12\partial_{yy}w}.
$$
Numerator ≥ 0 ⇔ no calendar arbitrage; denominator ≥ 0 ⇔ no butterfly arbitrage. Differentiate a smooth arbitrage-free parametrisation, never raw quotes. Bergomi Ch. 2: implied ATM skew ≈ half the local-vol skew at short maturity.

**Heston (Gatheral Ch. 2; Bergomi Ch. 6).**
$$
\frac{dS_t}{S_t}=(r-q)\,dt+\sqrt{v_t}\,dW^1_t,\qquad dv_t=\kappa(\theta-v_t)\,dt+\xi\sqrt{v_t}\,dW^2_t,\qquad d\langle W^1,W^2\rangle_t=\rho\,dt .
$$
Characteristic function of $x_T=\ln S_T$ in the "little trap" form (stable branch of the complex log):
$$
\varphi(u)=\exp\Big\{iu\big(\ln S_0+(r-q)T\big)+\frac{\kappa\theta}{\xi^2}\Big[(\kappa-\rho\xi iu-d)T-2\ln\frac{1-ge^{-dT}}{1-g}\Big]+\frac{v_0}{\xi^2}(\kappa-\rho\xi iu-d)\frac{1-e^{-dT}}{1-ge^{-dT}}\Big\},
$$
$$
d=\sqrt{(\rho\xi iu-\kappa)^2+\xi^2(iu+u^2)},\qquad g=\frac{\kappa-\rho\xi iu-d}{\kappa-\rho\xi iu+d}.
$$
Roles: $\rho$ → skew, $\xi$ → curvature (smile), $\kappa$ → term structure of skew, $v_0,\theta$ → short and long ATM level. Feller $2\kappa\theta\ge\xi^2$ is usually violated by calibrated parameters: simulation must handle $v$ at 0.

**Fourier pricing.** *Carr–Madan:* with damping $\alpha>0$ and $k=\ln K$,
$$
C(k)=\frac{e^{-\alpha k}}{\pi}\int_0^\infty\text{Re}\big[e^{-ivk}\psi(v)\big]\,dv,\qquad
\psi(v)=\frac{e^{-rT}\varphi\big(v-(\alpha+1)i\big)}{\alpha^2+\alpha-v^2+i(2\alpha+1)v}.
$$
*COS:* on a truncation range $[a,b]$ (from the cumulants), the density of $x$ is
$$
f(x)\approx\frac2{b-a}\sideset{}{'}\sum_{k=0}^{N-1}\text{Re}\Big[\varphi\Big(\frac{k\pi}{b-a}\Big)e^{-ik\pi\frac{a}{b-a}}\Big]\cos\Big(k\pi\frac{x-a}{b-a}\Big)
$$
($\sum'$ halves the first term); the payoff coefficients integrate in closed form for calls/puts. Exponential convergence in $N$ for smooth densities.

**Simulation (full-truncation Euler, Lord et al.).** With $v^+=\max(v,0)$:
$$
\hat v_{t+\Delta}=\hat v_t+\kappa(\theta-\hat v_t^+)\Delta+\xi\sqrt{\hat v_t^+}\,\Delta W^2,\qquad
\ln S_{t+\Delta}=\ln S_t+(r-q-\tfrac12\hat v_t^+)\Delta+\sqrt{\hat v_t^+}\,\Delta W^1,
$$
$\Delta W^1=\sqrt\Delta Z_1$, $\Delta W^2=\sqrt\Delta(\rho Z_1+\sqrt{1-\rho^2}Z_2)$. Weak bias decays with $\Delta$; Andersen's QE scheme (not on disk) has much smaller bias per step.

**Jumps (Gatheral Ch. 5; S-II Ch. 11).** Merton: $dS/S_-=(r-q-\lambda\bar k)\,dt+\sigma\,dW+(J-1)\,dN$, $\ln J\sim N(\mu_J,\delta^2)$, $\bar k=e^{\mu_J+\delta^2/2}-1$. Price as a Poisson mixture of BS prices:
$$
C=\sum_{n\ge0}\frac{e^{-\lambda'T}(\lambda'T)^n}{n!}\,C_{BS}\big(\sigma_n,r_n\big),\quad \lambda'=\lambda(1+\bar k),\ \sigma_n^2=\sigma^2+\frac{n\delta^2}T,\ r_n=r-\lambda\bar k+\frac{n\ln(1+\bar k)}T .
$$
Bates = Heston + Merton jumps: $\varphi_{\text{Bates}}=\varphi_{\text{Heston}}\cdot\exp\{\lambda T(e^{iu\mu_J-u^2\delta^2/2}-1)-iu\lambda\bar kT\}$. Jumps generate the steep short-dated skew that diffusive SV cannot.

**Variance swaps (Gatheral Ch. 11; Bergomi Ch. 5).** For a continuous diffusion, $\mathbb E\big[\int_0^Tv_t\,dt\big]=-2\,\mathbb E[\ln(S_T/F_T)]$, replicated by a $1/K^2$ strip of OTM options:
$$
K_{\text{var}}=\frac{2e^{rT}}T\Big[\int_0^{F}\frac{P(K)}{K^2}\,dK+\int_F^\infty\frac{C(K)}{K^2}\,dK\Big].
$$
Under Heston $K_{\text{var}}=\theta+(v_0-\theta)\frac{1-e^{-\kappa T}}{\kappa T}$. With jumps the log-contract replication picks up a jump correction.

**Smile dynamics.** Sticky strike: $\sigma(K)$ unchanged as $S$ moves, delta = BS delta. Sticky delta (moneyness): $\sigma=f(K/S)$, so $\Delta=\Delta_{BS}+\mathcal V\,\partial\sigma/\partial S$ with $\partial\sigma/\partial S=-\frac KS\partial_K\sigma$. LV predicts the smile shifts opposite to spot (the Hagan et al. critique); SV models produce more realistic forward smiles (Bergomi Ch. 8). **LSV** (Bergomi Ch. 12): $\sigma(S,t)=L(S,t)\sqrt{v_t}$ with leverage $L^2(K,T)=\sigma^2_{\text{loc}}(K,T)/\mathbb E[v_T\mid S_T=K]$, calibrated by particle methods or PDE.

## Common pitfalls
- Dupire on raw quotes: second strike derivative of noisy prices explodes. Fit (SVI or another arbitrage-free parametrisation) first.
- Heston CF with the original formulation: branch-cut discontinuities for long maturities (use the little-trap form).
- Calibrating in price space without vega weights: long-dated, ITM options dominate the objective.
- Reflecting or absorbing $v$ ad hoc in Euler: biased; use full truncation or QE.
- Comparing LV and SV barrier prices without checking that both reprice the same vanillas first.
- Forgetting the drift compensator $-\lambda\bar k$ in jump models (the discounted stock is no longer a martingale).

## Code patterns
```python
import numpy as np
from scipy.integrate import quad

def heston_cf(u, S0, r, q, T, v0, kappa, theta, xi, rho):
    iu = 1j * u
    d = np.sqrt((rho * xi * iu - kappa) ** 2 + xi**2 * (iu + u**2))
    b = kappa - rho * xi * iu
    g = (b - d) / (b + d)
    e = np.exp(-d * T)
    C = kappa * theta / xi**2 * ((b - d) * T - 2 * np.log((1 - g * e) / (1 - g)))
    D = (b - d) / xi**2 * (1 - e) / (1 - g * e)
    return np.exp(iu * (np.log(S0) + (r - q) * T) + C + D * v0)

def carr_madan_call(K, T, r, cf, alpha=1.5):
    k = np.log(K)
    psi = lambda v: np.exp(-r * T) * cf(v - (alpha + 1) * 1j) / (alpha**2 + alpha - v**2 + 1j * (2 * alpha + 1) * v)
    return np.exp(-alpha * k) / np.pi * quad(lambda v: (np.exp(-1j * v * k) * psi(v)).real, 0, 200)[0]
```
Check: Heston with $\xi\to0$ and $v_0=\theta$ must reproduce Black–Scholes with $\sigma^2=\theta$ (use `qlib.black_scholes` through `qlib_py`).
```cpp
// Labs/qlib/include/qlib/heston.hpp (sketch): one full-truncation Euler step.
#include <algorithm>
#include <cmath>
namespace qlib {
struct Heston { double r, q, v0, kappa, theta, xi, rho; };
inline void heston_step(const Heston& m, double dt, double z1, double z2, double& lnS, double& v) {
    const double vp = std::max(v, 0.0), sq = std::sqrt(vp * dt);
    const double w2 = m.rho * z1 + std::sqrt(1.0 - m.rho * m.rho) * z2;
    lnS += (m.r - m.q - 0.5 * vp) * dt + sq * z1;
    v += m.kappa * (m.theta - vp) * dt + m.xi * sq * w2;
}
}  // namespace qlib
```

## Self-check questions
1. Derive Dupire's formula from the forward Kolmogorov equation for the density of $S_T$ and Breeden–Litzenberger.
2. Which arbitrage conditions make the numerator and denominator of the total-variance Dupire formula non-negative?
3. Which Heston parameter controls the ATM skew and how does the skew decay with maturity? Why can't Heston alone fit a steep one-week skew?
4. Why does the original Heston CF misbehave at long maturities, and what does the little-trap rewriting change?
5. Show that the variance swap strike is model-free for a continuous diffusion. What breaks with jumps?
6. Under sticky delta, is the delta of an OTM put in a negatively skewed market larger or smaller in magnitude than its BS delta?
7. LV and Heston fitted to the same vanillas give different down-and-out call prices. Which features of the dynamics explain the sign of the difference?
