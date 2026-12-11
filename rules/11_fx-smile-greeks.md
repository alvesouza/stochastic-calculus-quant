# Unit 11 - The FX volatility smile and FX Greeks

> **Class** - 11 (deck: Aula/class-11/class-11-fx-smile-greeks.pdf; lab: Labs/lab-11-fx-smile-greeks/)
> **Main book** - Wystup, *FX Options and Structured Products*: 1.4.3 (Vanilla Greeks), 1.4.6 (Quotation Conventions), 1.4.7–1.4.10 (strike/volatility in terms of delta; Greeks in terms of deltas), 1.5.3–1.5.8 (volatility smile; ATM interpolation; smile conventions; ATM definition; pillar interpolation), 1.6.2 Risk Reversal, 1.6.5 Butterfly
> **Other refs** - Rebonato (RE) Ch. 6–9 (pricing with smiles, empirical smile facts, smile-modelling approaches, fitting a smile surface) and Ch. 17 (no-arbitrage smile dynamics); Castagna, *FX Options and Smile Risk*, Ch. 3 (Dynamic Hedging and Volatility Trading), Ch. 4 (The Volatility Surface), Ch. 8 (Risk Management Tools); Hull 9th Global 20.2 (smile for foreign currency options); Derman–Miller–Park Ch. 8–9 (smile facts; no-arbitrage bounds); Carreira–Brostowicz 2.5 ("The 3 Ts in FX option pricing"); Taleb Ch. 9 (Vega and the Volatility Surface; image-only scan); Haugh E4707 "Black-Scholes and the Volatility Surface": <https://martin-haugh.github.io/files/ContinuousFE/BlackScholesCtsTime.pdf>. **No free FX vol quote feed was found**: the lab uses the worked quote sets in Wystup Ch. 1 and Castagna Ch. 4.
> **Model course** - Haugh IEOR E4707 blocks T3–T4 (vol surface; FX options); NYU FRE-GY 7301 FX Market week 6 (FX options and risk reversals): <https://engineering.nyu.edu/sites/default/files/2024-11/Foreign_Exchange_Syllabus_Dec_2023_KD_KM_v1.docx.pdf>

---
## Learning goals
- Read an FX vol quote (ATM, 25Δ/10Δ RR and BF per tenor) and know which delta and ATM convention it uses.
- Convert between strike and delta for spot, forward and premium-adjusted deltas, robustly.
- Build a smile per tenor that reprices the **market strangle**, then interpolate it (Vanna–Volga, SABR, Malz-type quadratic in delta).
- Compute vega, vanna and volga and produce a bucketed risk report of an FX book against the quoted instruments (ATM, RR, BF per tenor).
- Check the smile for butterfly (density) arbitrage.

## Key concepts

Notation: $X_0$ spot (domestic per foreign), $F=X_0e^{(r_d-r_f)T}$, $\phi=+1$ call, $-1$ put, $d_{1,2}=\frac{\ln(F/K)\pm\frac12\sigma^2T}{\sigma\sqrt T}$.

**Delta conventions (Wystup 1.4.6–1.4.10).**
$$
\Delta_S=\phi e^{-r_fT}N(\phi d_1),\qquad \Delta_F=\phi N(\phi d_1),\qquad
\Delta_{S}^{pa}=\phi e^{-r_fT}\frac{K}{F}N(\phi d_2),\qquad \Delta_{F}^{pa}=\phi\frac{K}{F}N(\phi d_2).
$$
Premium-adjusted (pa) deltas are used when the premium is paid in the foreign currency (e.g. USD/JPY, USD/BRL quoted with USD premium): $\Delta^{pa}=\Delta-V/X_0$ in the right units. Market practice: spot delta up to one year, forward delta beyond, for most G10 pairs; Wystup 1.4.6 tabulates the rules.

**Strike from delta.** Unadjusted spot delta has a closed form:
$$
K=F\exp\!\Big(-\phi\,N^{-1}\!\big(\phi\,\Delta_S\,e^{r_fT}\big)\,\sigma\sqrt T+\tfrac12\sigma^2T\Big).
$$
Premium-adjusted call delta is **not monotone** in $K$: it has a maximum, so two strikes can give the same delta. Bracket the root on the right branch (strikes above the maximum-delta strike) and use Brent; when the vol itself depends on delta (smile), iterate $K\to\sigma(K)\to K$ to a fixed point.

**ATM conventions (Wystup 1.5.6).** ATM-forward $K=F$; ATM delta-neutral straddle (DNS), call delta $=-$ put delta:
$$
K_{\text{DNS}}=F e^{+\frac12\sigma^2T}\ \text{(unadjusted delta)},\qquad K_{\text{DNS}}=Fe^{-\frac12\sigma^2T}\ \text{(premium-adjusted)}.
$$

**Risk reversal and butterfly (Wystup 1.6.2, 1.6.5; Castagna Ch. 4).** With $\sigma_{25C},\sigma_{25P}$ the smile vols at the 25-delta call and put strikes:
$$
\text{RR}_{25}=\sigma_{25C}-\sigma_{25P},\qquad
\text{BF}^{\text{smile}}_{25}=\tfrac12(\sigma_{25C}+\sigma_{25P})-\sigma_{\text{ATM}} .
$$
The quoted (broker) butterfly $\text{BF}^{\text{mkt}}$ is **not** $\text{BF}^{\text{smile}}$: it defines the **market strangle**, a 25Δ strangle whose strikes $K^{ms}_{C},K^{ms}_{P}$ and price are computed with the *single* vol $\sigma_{\text{ATM}}+\text{BF}^{\text{mkt}}$. A smile is consistent with the quotes iff (i) it returns $\sigma_{\text{ATM}}$ at the ATM strike, (ii) $\sigma_{25C}-\sigma_{25P}=\text{RR}$ at the smile's own 25Δ strikes, and (iii) it reprices the market strangle at $K^{ms}_C,K^{ms}_P$. Solving (i)–(iii) is a small root-finding problem per tenor.

**Vanna–Volga (Castagna–Mercurio; Castagna Ch. 4).** Pivots $K_1=K_{25P}$, $K_2=K_{\text{ATM}}$, $K_3=K_{25C}$. Hedge the target's vega, vanna and volga (at the flat vol $\sigma_{\text{ATM}}$) with the three pivots and add the hedge's smile cost:
$$
C^{VV}(K)=C^{BS}(K;\sigma_{\text{ATM}})+\sum_{i=1}^3 x_i(K)\big[C^{\text{mkt}}(K_i)-C^{BS}(K_i;\sigma_{\text{ATM}})\big].
$$
A first-order implied-vol version interpolates in log-strike:
$$
\sigma(K)\approx\sum_{i=1}^3 y_i(K)\sigma_i,\quad
y_1=\frac{\ln\frac{K_2}{K}\ln\frac{K_3}{K}}{\ln\frac{K_2}{K_1}\ln\frac{K_3}{K_1}},\
y_2=\frac{\ln\frac{K}{K_1}\ln\frac{K_3}{K}}{\ln\frac{K_2}{K_1}\ln\frac{K_3}{K_2}},\
y_3=\frac{\ln\frac{K}{K_1}\ln\frac{K}{K_2}}{\ln\frac{K_3}{K_1}\ln\frac{K_3}{K_2}} .
$$

**SABR (Hagan et al. 2002).** $dF=\alpha F^\beta dW_1$, $d\alpha=\nu\alpha\,dW_2$, $d\langle W_1,W_2\rangle=\rho\,dt$. Black vol approximation:
$$
\sigma_B(K)\approx\frac{\alpha}{(FK)^{\frac{1-\beta}2}\Big[1+\frac{(1-\beta)^2}{24}\ell^2+\frac{(1-\beta)^4}{1920}\ell^4\Big]}\cdot\frac{z}{x(z)}\cdot
\Big[1+\Big(\tfrac{(1-\beta)^2\alpha^2}{24(FK)^{1-\beta}}+\tfrac{\rho\beta\nu\alpha}{4(FK)^{\frac{1-\beta}2}}+\tfrac{2-3\rho^2}{24}\nu^2\Big)T\Big],
$$
with $\ell=\ln(F/K)$, $z=\frac{\nu}{\alpha}(FK)^{\frac{1-\beta}2}\ell$, $x(z)=\ln\frac{\sqrt{1-2\rho z+z^2}+z-\rho}{1-\rho}$. In FX fix $\beta=1$; $\rho$ drives the RR (skew), $\nu$ the BF (curvature).

**Malz-type quadratic in delta.** $\sigma(\Delta)=\sigma_{\text{ATM}}-2\,\text{RR}\,(\Delta-0.5)+16\,\text{BF}\,(\Delta-0.5)^2$ with $\Delta$ the call forward delta: quick, but uses the smile BF and ignores the market strangle.

**FX Greeks (Wystup 1.4.3).** With $n(\cdot)$ the normal density:
$$
\mathcal V=X_0e^{-r_fT}\sqrt T\,n(d_1),\qquad
\text{vanna}=\frac{\partial^2V}{\partial X\,\partial\sigma}=-e^{-r_fT}n(d_1)\frac{d_2}{\sigma},\qquad
\text{volga}=\frac{\partial^2V}{\partial\sigma^2}=\mathcal V\frac{d_1d_2}{\sigma}.
$$
RR exposure ≈ vanna (skew), BF exposure ≈ volga (convexity). **Bucketed report:** for each tenor pillar $j$ and quote $q\in\{\text{ATM},\text{RR}_{25},\text{BF}_{25},\text{RR}_{10},\text{BF}_{10}\}$, report $\partial V/\partial q_j$ by re-building the smile with that quote bumped by 0.1 vol point; the sum over buckets should match a parallel smile bump (Castagna Ch. 8).

**No butterfly arbitrage (DE Ch. 9).** Breeden–Litzenberger: risk-neutral density $g(K)=e^{r_dT}\partial^2C/\partial K^2\ge0$, and calls decreasing in $K$. Check on a fine strike grid; extrapolated SABR/VV wings often fail at 5Δ and below.

## Common pitfalls
- Mixing spot and forward delta, or premium-adjusted and unadjusted, between quote and model: strikes off by more than the bid–ask.
- Using $\text{BF}^{\text{mkt}}$ as if it were the smile butterfly.
- Taking the wrong root of the premium-adjusted delta equation (left branch).
- Reporting vega per unit vol in one place and per vol point (1%) in another.
- Interpolating in strike across tenors instead of in delta (or in total variance) along fixed deltas.
- Assuming vanna/volga P&L is captured by BS vega alone: skew moves are first-order for RR books.

## Code patterns
```python
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq, minimize_scalar

def strike_from_spot_delta(delta, S, rd, rf, sigma, T, phi=1):
    """Unadjusted spot delta -> strike (closed form)."""
    F = S * np.exp((rd - rf) * T)
    return F * np.exp(-phi * norm.ppf(phi * delta * np.exp(rf * T)) * sigma * np.sqrt(T)
                      + 0.5 * sigma**2 * T)

def strike_from_pa_delta(delta, S, rd, rf, sigma, T, phi=1):
    """Premium-adjusted spot delta -> strike. Call: right branch, between the max-delta strike and
    the unadjusted strike (pa delta < unadjusted delta at every K). Put: pa delta is monotone."""
    F = S * np.exp((rd - rf) * T); sT = sigma * np.sqrt(T)
    pa = lambda K: phi * np.exp(-rf * T) * K / F * norm.cdf(phi * (np.log(F / K) / sT - 0.5 * sT))
    if phi < 0:
        return brentq(lambda K: pa(K) - delta, F * np.exp(-8 * sT), F * np.exp(8 * sT))
    hi = strike_from_spot_delta(delta, S, rd, rf, sigma, T, 1)
    k_max = minimize_scalar(lambda K: -pa(K), bounds=(F * np.exp(-8 * sT), hi), method="bounded").x
    return brentq(lambda K: pa(K) - delta, k_max, hi)
```
Round-trip test: `delta(strike_from_*(d)) - d` below $10^{-10}$ on a grid of $(\Delta,\sigma,T)$, both conventions, calls and puts.

## Self-check questions
1. Derive the DNS strike for unadjusted delta and for premium-adjusted delta.
2. Why does a premium-adjusted call delta have a maximum in $K$, and what does it mean for quoting a 25Δ call in USD/JPY?
3. Explain the difference between the market strangle and the smile strangle. Which one does the interbank quote define?
4. Given ATM 10.0%, RR25 −1.5%, BF25 0.3%, what are the Malz-type vols at 25Δ call and put? Why are they not the final answer?
5. Show that the VV weights reproduce the pivot vols exactly at $K_1,K_2,K_3$.
6. Which Greek dominates the P&L of a long 25Δ risk reversal when spot moves and the skew moves with it?
7. How would you detect butterfly arbitrage in a fitted SABR smile at the 5Δ wings?
