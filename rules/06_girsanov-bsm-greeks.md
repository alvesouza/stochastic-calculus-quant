# Unit 06 - Risk-neutral pricing, Girsanov, Black–Scholes–Merton and analytic, higher-order Greeks

> **Class** - 06 (deck: Aula/class-06/class-06-girsanov-bsm-greeks.pdf; lab: Labs/lab-06-girsanov-bsm-greeks/)
> **Main book** - Shreve II (S-II) Ch. 5 "Risk-Neutral Pricing" (5.2 risk-neutral measure, 5.3 martingale representation, 5.4 fundamental theorems, 5.5 dividend-paying stocks, 5.6 forwards and futures) and Ch. 7 "Exotic Options"; Hull 9th Global (HU) Ch. 15 (BSM) and Ch. 19 "The Greek letters", with the Student Solutions Manual
> **Other refs** - Arguin (AR) Ch. 9 "Change of Probability" and Ch. 10 (10.4 BS; 10.5 Greeks; 10.6 risk-neutral pricing); Baxter–Rennie (BR) Ch. 3–4; Steele (ST) Ch. 10, 12–14; Klebaner (KL) Ch. 10–11; Taleb, *Dynamic Hedging* (TA) Ch. 7 "Adapting Black-Scholes-Merton: The Delta", Ch. 8 "Gamma and Shadow Gamma", Ch. 9 "Vega and the Volatility Surface", Ch. 10 "Theta and Minor Greeks", Ch. 11 "The Greeks and Their Behavior" (chapter numbers from the Wiley listing; the PDF is an image-only scan); Natenberg (NA) Ch. 7 and 9 "Risk Measurement I/II", Ch. 8 "Dynamic Hedging"; Passarelli (PA) Ch. 2 "Greek Philosophy", Ch. 7 "Rho", Ch. 13 (gamma scalping); Derman–Miller–Park (DE) Ch. 5–7 (P&L of hedged options; discrete hedging; transaction costs); Duffy (DU) Appendix 2 (implied-vol solver). Haugh, "Black-Scholes and the Volatility Surface": <https://martin-haugh.github.io/files/ContinuousFE/BlackScholesCtsTime.pdf>
> **Model course** - Columbia IEOR E4707 (Haugh) T3 "Black–Scholes, Greeks, vol surface" (3 lectures); E4706 block (6); NYU FRE-GY 6233 weeks 4–5 (BS, martingale approach; S-II Ch. 4–5)

---
## Learning goals
- State Girsanov's theorem and use it to build the risk-neutral measure; state both fundamental theorems.
- Derive the BSM price by risk-neutral expectation and by the PDE; handle dividends, forwards and futures.
- Derive and implement **every** closed-form Greek: delta, gamma, vega, theta, rho, and the higher-order **vanna, volga, charm, speed**.
- Explain the hedged-option P&L (gamma–theta trade-off) and the $N^{-1/2}$ scaling of discrete-hedging error.
- Build a robust implied-volatility solver.

## Key concepts

**Girsanov (S-II 5.2).** Let $\Theta$ be adapted, $Z_t=\exp\bigl(-\int_0^t\Theta_u\,dW_u-\tfrac12\int_0^t\Theta_u^2du\bigr)$ and assume $\mathbb EZ_T=1$ (Novikov, $\mathbb E e^{\frac12\int_0^T\Theta^2}<\infty$, suffices). Under $d\tilde{\mathbb P}=Z_T\,d\mathbb P$, $\tilde W_t=W_t+\int_0^t\Theta_u\,du$ is a Brownian motion.

**Risk-neutral measure.** With $dS=\alpha S\,dt+\sigma S\,dW$ and bank account $dB=rB\,dt$, take $\Theta=(\alpha-r)/\sigma$ (market price of risk). Then $dS=rS\,dt+\sigma S\,d\tilde W$, discounted prices are $\tilde{\mathbb P}$-martingales and
$$
V_t=\tilde{\mathbb E}\bigl[e^{-r(T-t)}V_T\mid\mathcal F_t\bigr].
$$
**FTAPs (S-II 5.4).** (1) If a risk-neutral measure exists, there is no arbitrage. (2) If one exists, it is unique iff the market is complete (every claim is hedgeable, by martingale representation). **Dividends (5.5):** continuous yield $q$ gives $dS=(r-q)S\,dt+\sigma S\,d\tilde W$. **Forwards vs futures (5.6):** forward $F=S_t/P(t,T)$; futures $=\tilde{\mathbb E}_t[S_T]$; equal when rates are deterministic.

**BSM formula.** $d_{1,2}=\dfrac{\ln(S/K)+(r-q\pm\frac12\sigma^2)T}{\sigma\sqrt T}$, $\varphi=$ standard normal pdf.
$$
C=Se^{-qT}N(d_1)-Ke^{-rT}N(d_2),\qquad P=Ke^{-rT}N(-d_2)-Se^{-qT}N(-d_1).
$$
**First-order Greeks** ($T$ = time to expiry; theta per year of calendar time):
$$
\Delta_C=e^{-qT}N(d_1),\quad \Delta_P=-e^{-qT}N(-d_1),\quad
\Gamma=\frac{e^{-qT}\varphi(d_1)}{S\sigma\sqrt T},\quad \mathcal V=Se^{-qT}\varphi(d_1)\sqrt T,
$$
$$
\Theta_C=-\frac{Se^{-qT}\varphi(d_1)\sigma}{2\sqrt T}-rKe^{-rT}N(d_2)+qSe^{-qT}N(d_1),\qquad
\rho_C=KTe^{-rT}N(d_2),\quad \rho_P=-KTe^{-rT}N(-d_2).
$$
($\Theta_P$: replace $-rKe^{-rT}N(d_2)$ by $+rKe^{-rT}N(-d_2)$ and $+qSe^{-qT}N(d_1)$ by $-qSe^{-qT}N(-d_1)$.)

**Higher-order Greeks** (same for calls and puts unless noted):
$$
\text{vanna}=\frac{\partial^2V}{\partial S\,\partial\sigma}=-e^{-qT}\varphi(d_1)\frac{d_2}{\sigma},\qquad
\text{volga}=\frac{\partial^2V}{\partial\sigma^2}=\mathcal V\,\frac{d_1d_2}{\sigma},\qquad
\text{speed}=\frac{\partial\Gamma}{\partial S}=-\frac{\Gamma}{S}\Bigl(\frac{d_1}{\sigma\sqrt T}+1\Bigr),
$$
$$
\text{charm}=-\frac{\partial\Delta}{\partial T}=\pm qe^{-qT}N(\pm d_1)-e^{-qT}\varphi(d_1)\,\frac{2(r-q)T-d_2\sigma\sqrt T}{2T\sigma\sqrt T}\quad(+\text{ call},\ -\text{ put}).
$$
These formulas were checked against central finite differences when this file was written; the lab re-checks them in C++ to $10^{-6}$.

**BS PDE in Greeks.** $\Theta+\tfrac12\sigma^2S^2\Gamma+(r-q)S\Delta-rV=0$. For a delta-hedged, self-financed position over $dt$ with realised volatility $\sigma_R$ and pricing volatility $\sigma_I$:
$$
d\Pi\approx\tfrac12\Gamma S^2\bigl(\sigma_R^2-\sigma_I^2\bigr)dt
\quad\Rightarrow\quad \text{P\&L}=\tfrac12\int_0^T e^{-rt}\Gamma_tS_t^2(\sigma_R^2-\sigma_I^2)\,dt .
$$
Long gamma pays theta and earns when realised exceeds implied (DE Ch. 5; PA Ch. 13 "gamma scalping").

**Discrete hedging (DE Ch. 6).** Rebalancing $N$ times leaves per-step errors $\tfrac12\Gamma S^2\sigma^2\Delta t\,(Z^2-1)$, mean zero and variance $O(\Delta t^2)$; summing $N=T/\Delta t$ of them gives a hedging-error variance $O(1/N)$, so $\mathrm{sd}(\text{P\&L})\propto N^{-1/2}$. DE Ch. 6 gives the Derman–Kamal constant (check it there before quoting it).

**Implied volatility.** $\sigma\mapsto C(\sigma)$ is increasing ($\mathcal V>0$); bounds $\max(Se^{-qT}-Ke^{-rT},0)<C<Se^{-qT}$. Newton $\sigma_{k+1}=\sigma_k-(C(\sigma_k)-C^{\text{mkt}})/\mathcal V(\sigma_k)$ from a good start; fall back to Brent on a bracket when $\mathcal V$ is tiny (deep ITM/OTM, short $T$).

## Common pitfalls
- Quoting vega per 1 vol point in one place and per unit in another (factor 100); theta per year vs per day (factor 365 or 252).
- "Theta" as $\partial V/\partial T$ (positive) vs $\partial V/\partial t$ (usually negative): state the sign convention.
- Forgetting $e^{-qT}$ in delta for index or FX options (Unit 10 uses $q=r_f$).
- Checking Greeks by FD with a bump that is too small (round-off) or too large (truncation); scale the spot bump to $S\sigma\sqrt T$.
- Newton for implied vol without a bracket: diverges for deep OTM options.
- Fitting the hedging-error slope from a single simulation seed per $N$: use many paths per $N$.

## Code patterns

Python (via the pybind11 module built in the lab, or plain NumPy):
```python
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
def higher_greeks(S, K, r, q, s, T):
    sq = s*np.sqrt(T); d1 = (np.log(S/K) + (r-q+s*s/2)*T)/sq; d2 = d1 - sq
    ph, eq = norm.pdf(d1), np.exp(-q*T); vega = S*eq*ph*np.sqrt(T); gamma = eq*ph/(S*sq)
    return dict(vanna=-eq*ph*d2/s, volga=vega*d1*d2/s, speed=-gamma/S*(d1/sq + 1))
def implied_vol(price, S, K, r, q, T, call=True):
    f = lambda s: bs_price(S, K, r, q, s, T, call) - price
    return brentq(f, 1e-6, 5.0, xtol=1e-14)
```

C++20 (extend `Labs/qlib/include/qlib/black_scholes.hpp`; bind in `Labs/qlib/python/bindings.cpp`):
```cpp
namespace qlib {
struct BSHigher { double vanna, volga, charm, speed; };
BSHigher black_scholes_higher(OptionType t, const BSInputs& in);
double implied_vol(OptionType t, double price, BSInputs in, double tol = 1e-12);  // Newton, Brent fallback
}  // namespace qlib
// bindings.cpp
PYBIND11_MODULE(qlib_py, m) {
    m.def("bs_price", [](bool call, double S, double K, double r, double q, double s, double T) {
        return qlib::black_scholes(call ? qlib::OptionType::Call : qlib::OptionType::Put,
                                   {S, K, r, q, s, T}).price; });
}
```

## Self-check questions
1. State Girsanov's theorem and show that $\tilde W$ has the right quadratic variation.
2. Derive $\Delta_C$ by differentiating the BSM formula; why do the $\varphi$ terms cancel?
3. Show that vega is the same for a call and a put with the same strike, and why.
4. Interpret vanna and volga in terms of smile risk (bridge to Unit 11).
5. Derive the gamma–theta P&L of a delta-hedged option when $\sigma_R\ne\sigma_I$.
6. Why does discrete-hedging error scale as $N^{-1/2}$ rather than $N^{-1}$?
7. When are forward and futures prices different, and in which direction for a positively rate-correlated asset?
8. Give a case where Newton's method for implied vol fails and the fallback you would use.
