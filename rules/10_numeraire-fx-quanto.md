# Unit 10 - Change of numeraire, FX and quantos (covered interest parity and the cupom cambial)

> **Class** - 10 (deck: Aula/class-10/class-10-numeraire-fx-quanto.pdf; lab: Labs/lab-10-numeraire-fx-quanto/)
> **Main book** - Shreve II Ch. 9 (Change of Numéraire: 9.2 numéraire, 9.3 foreign and domestic risk-neutral measures, 9.4 forward measures)
> **Other refs** - Rebonato (RE) Ch. 5 (instantaneous vs terminal correlation); Baxter–Rennie Ch. 4 (Pricing market securities) and Ch. 6 (Bigger models); Klebaner Ch. 11 (Stock and FX Options); Hull 9th Global 5.10 (currency forwards/futures), 17.2 and 17.5 (currency options), Ch. 28 (Martingales and measures), Ch. 30 (Convexity, timing and quanto adjustments); Wystup 1.3–1.4 (1.4.2 A Note on the Forward) and 1.7.10 Quanto Options; Castagna Ch. 1 (FX market) and Ch. 2 (pricing models); Lipton Part I Ch. 1 and Part IV (chapter numbers after 7 unverified; image-only scan); Pelsser 2.1.3 (change of numeraire) and 2.1.6 (FX options); **Carreira–Brostowicz Ch. 5 (FX in Brazil; DOL) and Ch. 6 (USD onshore rates: DDI, FRC, cupom curve calibration)**; Haugh E4707 note "FX, ADRs and Quanto Securities": <https://martin-haugh.github.io/files/ContinuousFE/FX_Quanto.pdf>; B3 Curves Manual: <https://www.b3.com.br/data/files/DF/86/34/95/4F58A8103234E0A8AC094EA8/Curves%20Manual.pdf>
> **Model course** - Haugh IEOR E4707 (Fall 2013) block T4 "FX options, ADRs and quantos" (2 lectures); NYU FRE-GY 7301 FX Market week 3 (IRP, cross-currency swaps): <https://engineering.nyu.edu/sites/default/files/2024-11/Foreign_Exchange_Syllabus_Dec_2023_KD_KM_v1.docx.pdf>

---
## Learning goals
- Change numeraire with the Radon–Nikodým density and price under whichever measure makes the payoff simplest.
- Derive forwards and options on FX from domestic and foreign risk-neutral measures; explain the Siegel "paradox".
- State covered interest parity (CIP), compute the implied foreign rate from spot and forward, and measure the cross-currency basis.
- Price Garman–Kohlhagen options with both rhos, and quanto forwards/calls with the correlation drift adjustment.
- Extract the onshore USD rate in Brazil (cupom cambial) from DOL futures, the DI1 curve and PTAX.

## Key concepts

**Numeraire change (Shreve II 9.2).** Let $N$ and $M$ be strictly positive traded numeraires with martingale measures $\mathbb Q^N,\mathbb Q^M$ (prices divided by the numeraire are martingales). Then
$$
\left.\frac{d\mathbb Q^N}{d\mathbb Q^M}\right|_{\mathcal F_T}=\frac{N_T/N_0}{M_T/M_0},\qquad
V_0=N_0\,\mathbb E^{N}\!\left[\frac{V_T}{N_T}\right]=M_0\,\mathbb E^{M}\!\left[\frac{V_T}{M_T}\right].
$$
If $dN/N$ and $dM/M$ have volatility vectors $\sigma^N,\sigma^M$, Girsanov gives $dW^N=dW^M-(\sigma^N-\sigma^M)\,dt$.

**$T$-forward measure (9.4).** Numeraire $P(t,T)$; for any traded $V$, $F_V(t)=V_t/P(t,T)$ is a $\mathbb Q^T$-martingale, so
$$
V_0=P(0,T)\,\mathbb E^T[V_T],\qquad \mathbb E^T[S_T]=F_S(0,T)=\frac{S_0}{P(0,T)}\ \text{(no dividends)}.
$$
With stochastic rates the forward differs from the futures price ($\mathbb E^{\mathbb Q}[S_T]$); the gap is a convexity adjustment (Hull Ch. 30).

**Domestic and foreign measures (9.3).** Let $X_t$ = units of domestic currency per unit of foreign currency, $r_d,r_f$ the two short rates (constant here). Under the domestic risk-neutral $\mathbb Q^d$ (numeraire $B^d_t=e^{r_dt}$) the traded asset is the foreign bank account in domestic units, $X_tB^f_t$, so
$$
\frac{dX_t}{X_t}=(r_d-r_f)\,dt+\sigma_X\,dW^d_t,\qquad
\left.\frac{d\mathbb Q^f}{d\mathbb Q^d}\right|_{\mathcal F_T}=\frac{X_TB^f_T}{X_0B^d_T}.
$$
Under $\mathbb Q^f$, $dW^f=dW^d-\sigma_X\,dt$ and $Y=1/X$ satisfies $dY/Y=(r_f-r_d)\,dt-\sigma_X\,dW^f$.
**Siegel:** $\mathbb E^d[X_T]=F$ but $\mathbb E^d[1/X_T]=e^{\sigma_X^2T}/F\neq 1/F$; each currency's forward is unbiased only under its own measure (Jensen).

**Covered interest parity.** Replication (borrow domestic, convert, invest foreign, sell forward):
$$
F(0,T)=X_0\,e^{(r_d-r_f)T}=X_0\,\frac{P_f(0,T)}{P_d(0,T)}\quad\Big(\text{money-market: } F=X_0\tfrac{1+r_d\tau_d}{1+r_f\tau_f}\Big).
$$
Implied foreign rate $r_f^{\text{impl}}=r_d-\frac1T\ln(F/X_0)$. **Cross-currency basis:** $b=r_f^{\text{impl}}-r_f^{\text{OIS}}$ (state your sign convention); non-zero since 2008 because of balance-sheet and funding constraints (Henrard 2.8 treats forex and cross-currency swaps inside the multi-curve framework).

**Garman–Kohlhagen.** Black–Scholes with dividend yield $q=r_f$:
$$
C=X_0e^{-r_fT}N(d_1)-Ke^{-r_dT}N(d_2),\qquad d_{1,2}=\frac{\ln(X_0/K)+(r_d-r_f\pm\tfrac12\sigma^2)T}{\sigma\sqrt T}.
$$
Greeks beyond BS: domestic rho $\rho_d=KTe^{-r_dT}N(d_2)$ (call), $-KTe^{-r_dT}N(-d_2)$ (put); foreign rho $\rho_f=-X_0Te^{-r_fT}N(d_1)$ (call), $X_0Te^{-r_fT}N(-d_1)$ (put). Put–call symmetry: a domestic call on foreign currency is a foreign put on domestic currency, $C_d(X,K)=X\,K\,P_f(1/X,1/K)$ in consistent units.

**Quanto (Hull Ch. 30; Wystup 1.7.10).** Foreign asset $S$ (in foreign currency) with $dS/S=(r_f-q)\,dt+\sigma_SdW^{S,f}$ under $\mathbb Q^f$, $d\langle W^S,W^X\rangle=\rho\,dt$. Under $\mathbb Q^d$, $dW^{S,f}=dW^{S,d}-\rho\sigma_X\,dt$, so
$$
\frac{dS_t}{S_t}=(r_f-q-\rho\sigma_S\sigma_X)\,dt+\sigma_S\,dW^{S,d}_t .
$$
A payoff $S_T$ paid in domestic currency at a fixed conversion rate has quanto forward and call price
$$
F^{Q}=S_0e^{(r_f-q)T}\,e^{-\rho\sigma_S\sigma_XT}=F_S\,e^{-\rho\sigma_S\sigma_XT},\qquad
C^Q=e^{-r_dT}\big[F^QN(d_1)-KN(d_2)\big],\ d_{1,2}=\frac{\ln(F^Q/K)\pm\frac12\sigma_S^2T}{\sigma_S\sqrt T}.
$$
**Sign check:** with $X$ = domestic per foreign and $\rho>0$, the asset tends to rise when the foreign currency appreciates, so a domestic investor who receives $S_T$ at a fixed rate loses that favourable co-movement: $F^Q<F_S$.

**Brazil: the cupom cambial (CB Ch. 5–6; B3 Curves Manual).** Onshore BRL rates come from DI1 futures (Pré curve, business days, 252 basis); the onshore USD rate (cupom) is linear ACT/360 by market convention. CIP onshore, with $du$ business days and $dc$ calendar days to expiry and $S$ the reference spot (PTAX):
$$
F_{\text{DOL}}=S\,\frac{(1+r_{\text{pre}})^{du/252}}{1+c\,\frac{dc}{360}}
\quad\Longrightarrow\quad
c=\left(\frac{S\,(1+r_{\text{pre}})^{du/252}}{F_{\text{DOL}}}-1\right)\frac{360}{dc}.
$$
CB Ch. 6 distinguishes the "clean" and "dirty" cupom (which spot/PTAX date is used) and builds the curve from DDI and FRC; follow its definitions. $c-r_{\text{SOFR}}$ measures convertibility and country risk on top of the US rate.

## Common pitfalls
- Quoting conventions: EUR/USD is USD per EUR, USD/BRL is BRL per USD. Decide which is "domestic" before writing $r_d,r_f$.
- Using one rate convention for both legs of CIP: USD money market is ACT/360, BRL Pré is business/252 compounded, cupom is linear 360.
- Sign of the quanto adjustment flips when $X$ is quoted the other way ($\rho$ changes sign).
- Confusing forward and futures prices when rates are stochastic.
- Treating CIP deviations as arbitrage: the basis is a funding/credit price, not free money.
- PTAX is a fixing (BCB average of dealer quotes), not a tradable spot at an exact instant.

## Code patterns
```cpp
// Labs/qlib/include/qlib/fx.hpp (sketch): reuse black_scholes with q = r_f.
#include <qlib/black_scholes.hpp>
namespace qlib {
struct GKResult { BSResult bs; double rho_d, rho_f; };
inline GKResult garman_kohlhagen(OptionType t, double X, double K, double rd, double rf,
                                 double sigma, double T) {
    const auto bs = black_scholes(t, {X, K, rd, rf, sigma, T});
    // Foreign rho = -T * X * (spot delta), for calls and puts alike.
    return {bs, bs.rho, -T * X * bs.delta};
}
inline double quanto_forward(double S0, double rf, double q, double sS, double sX, double rho,
                             double T) {
    return S0 * std::exp((rf - q - rho * sS * sX) * T);
}
}  // namespace qlib
```
```python
import numpy as np
def cupom_from_dol(ptax, F_dol, r_pre, du, dc):
    """Onshore USD linear-360 rate implied by DOL futures, the DI1 Pré rate and PTAX."""
    return (ptax * (1 + r_pre) ** (du / 252) / F_dol - 1) * 360 / dc

def quanto_mc(S0, rf, q, rd, sS, sX, rho, K, T, n=10**6, seed=1):
    """Quanto call under the domestic measure; returns price and standard error."""
    z = np.random.default_rng(seed).standard_normal(n)
    ST = S0 * np.exp((rf - q - rho * sS * sX - 0.5 * sS**2) * T + sS * np.sqrt(T) * z)
    pay = np.exp(-rd * T) * np.maximum(ST - K, 0)
    return pay.mean(), pay.std(ddof=1) / np.sqrt(n)
```

## Self-check questions
1. Derive $d\mathbb Q^f/d\mathbb Q^d$ from the numeraire-change formula and show that the drift of $X$ under $\mathbb Q^f$ is $r_d-r_f+\sigma_X^2$.
2. Why is $\mathbb E^d[1/X_T]\ne 1/\mathbb E^d[X_T]$, and why is that not an arbitrage?
3. Prove $\rho_f=-TX_0\Delta$ for Garman–Kohlhagen (spot delta, both call and put).
4. A Nikkei quanto paying in USD: if $\rho(\text{Nikkei},\text{USD per JPY})<0$, is the quanto forward above or below the JPY forward?
5. Given PTAX, a DI1 rate and a DOL futures price, compute the cupom and explain why it can differ from SOFR by tens of basis points.
6. What breaks in CIP when one leg is collateralised in a different currency (Henrard Ch. 8, Collateral and Funding)?
7. Under which numeraire is a caplet's forward Libor/term rate a martingale, and what is the FX analogue?
