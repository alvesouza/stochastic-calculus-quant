# Unit 02 - Probability on coin-toss and general spaces; conditional expectation, martingales, state prices; the implied risk-free rate

> **Class** - 02 (deck: Aula/class-02/class-02-probability-martingales-implied-rate.pdf; lab: Labs/lab-02-probability-martingales-implied-rate/)
> **Main book** - Shreve I (S-I) Ch. 2 "Probability Theory on Coin Toss Space", Ch. 3 "State Prices", Ch. 5 "Random Walk"; Shreve II (S-II) Ch. 1 "General Probability Theory" (incl. 1.6 Change of Measure) and Ch. 2 "Information and Conditioning"
> **Other refs** - Arguin (AR) Ch. 1 and Ch. 4 "Martingales" (4.2 conditional expectation as projection); Klebaner (KL) Ch. 2; Steele (ST) Ch. 2; Karatzas–Shreve (KS) Ch. 1 (advanced). Parity and boxes: Hull 9th Global (HU) Ch. 11 "Properties of stock options"; Natenberg (NA) Ch. 14 "Synthetics" and Ch. 15 "Option Arbitrage"; Passarelli (PA) Ch. 6 "Put-Call Parity and Synthetics" and Ch. 9 ("Building a Box"). Data: US Treasury par yields <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve>; NY Fed SOFR <https://www.newyorkfed.org/markets/reference-rates/sofr> and API <https://markets.newyorkfed.org/static/docs/markets-api.html>
> **Model course** - Columbia IEOR E4706 (Haugh) block (2) "martingale pricing in discrete time (numeraires, EMMs, FTAPs)"; E4707 T1 "discrete-time martingale pricing" (notes: <https://martin-haugh.github.io/files/ContinuousFE/MartingalePricingDiscreteModels.pdf>); NYU FRE-GY 6233 weeks 1–2 (information, S-II Ch. 2)

---
## Learning goals
- Treat a $\sigma$-algebra as an information set and a filtration as information revealed over time.
- Define conditional expectation by its partial-averaging property and use it as an $L^2$ projection.
- Recognise martingales, sub/supermartingales and state the Radon–Nikodým derivative process $Z_n=\mathbb E_n[Z]$.
- Connect state prices, the stochastic discount factor and the risk-neutral measure.
- Use **put–call parity and box spreads** as model-free no-arbitrage relations, and estimate the **risk-free rate implied by option prices**.

## Key concepts

**Probability space and information.** $(\Omega,\mathcal F,\mathbb P)$; a filtration $\{\mathcal F_t\}$ is an increasing family of sub-$\sigma$-algebras. $X$ is $\mathcal G$-measurable if $\sigma(X)\subseteq\mathcal G$ ("$X$ is known given $\mathcal G$").

**Conditional expectation (S-II Ch. 2).** For $X\in L^1$ and $\mathcal G\subseteq\mathcal F$, $\mathbb E[X\mid\mathcal G]$ is the a.s.-unique $\mathcal G$-measurable r.v. with
$$
\int_A \mathbb E[X\mid\mathcal G]\,d\mathbb P=\int_A X\,d\mathbb P\qquad\forall A\in\mathcal G .
$$
Properties: linearity; taking out what is known, $\mathbb E[YX\mid\mathcal G]=Y\,\mathbb E[X\mid\mathcal G]$ for $\mathcal G$-measurable $Y$; tower, $\mathbb E[\mathbb E[X\mid\mathcal G]\mid\mathcal H]=\mathbb E[X\mid\mathcal H]$ for $\mathcal H\subseteq\mathcal G$; independence, $\mathbb E[X\mid\mathcal G]=\mathbb E X$ if $X\perp\mathcal G$; conditional Jensen. For $X\in L^2$ it is the orthogonal projection onto $L^2(\mathcal G)$: it minimises $\mathbb E[(X-Y)^2]$ over $\mathcal G$-measurable $Y$ (AR 4.2).

**Martingales.** An adapted, integrable $M$ with $\mathbb E[M_t\mid\mathcal F_s]=M_s$ for $s\le t$. Supermartingale: $\le$; submartingale: $\ge$. Random walk $M_n=\sum_{k\le n}X_k$ with i.i.d. $\pm1$ steps is a martingale; first-passage times and the reflection principle are first met here (S-I Ch. 5).

**Change of measure (S-II 1.6).** If $Z\ge0$, $\mathbb E Z=1$, define $\tilde{\mathbb P}(A)=\mathbb E[Z\mathbb 1_A]$. Then $\tilde{\mathbb E}X=\mathbb E[ZX]$ and, with $Z_t=\mathbb E[Z\mid\mathcal F_t]$,
$$
\tilde{\mathbb E}[Y\mid\mathcal F_s]=\frac{1}{Z_s}\,\mathbb E[YZ_t\mid\mathcal F_s]\quad\text{for }\mathcal F_t\text{-measurable }Y,\ s\le t .
$$
**State prices (S-I Ch. 3).** In the $N$-period binomial model the state-price density is $\zeta(\omega)=Z(\omega)/(1+r)^N$ with $Z=\tilde{\mathbb P}(\omega)/\mathbb P(\omega)$, and $V_0=\mathbb E[\zeta V_N]$. Discounted prices are $\tilde{\mathbb P}$-martingales; equivalently $\zeta_nV_n$ is a $\mathbb P$-martingale.

**First fundamental theorem (discrete, finite $\Omega$).** No arbitrage $\iff$ an equivalent martingale measure exists for the chosen numeraire. Second: the market is complete $\iff$ that measure is unique.

**Put–call parity (European, same $K,T$).** With discount factor $D(T)=e^{-r_TT}$ and forward $F$:
$$
C(K)-P(K)=D(T)\,(F-K).
$$
This is model-free: it needs only static replication and no-arbitrage. Across strikes it is a **linear regression** $y_i=C_i-P_i=\alpha-\beta K_i+\varepsilon_i$ with $\beta=D(T)$, $\alpha=D(T)F$, so
$$
\hat D(T)=\hat\beta,\qquad \hat F=\hat\alpha/\hat\beta,\qquad \hat r_T=-\frac{\ln\hat D(T)}{T}\ \ (\text{continuously compounded}).
$$
Use mid quotes, weight by inverse squared bid/ask width, and drop strikes with stale or one-sided quotes. The standard error of $\hat\beta$ propagates to $\mathrm{se}(\hat r_T)\approx \mathrm{se}(\hat\beta)/(\hat\beta T)$ (delta method).

**Box spread.** Long call spread plus long put spread on $K_1<K_2$ pays $K_2-K_1$ at $T$ in every state:
$$
B=[C(K_1)-C(K_2)]-[P(K_1)-P(K_2)]=D(T)(K_2-K_1)\ \Rightarrow\ r^{\text{box}}_T=-\frac1T\ln\frac{B}{K_2-K_1}.
$$
Box rates are borrowing/lending rates of the options market; compare them with T-bills (same maturity, converted from the bond-equivalent quote) and compounded SOFR in bp. **Convert all rates to the same basis** (e.g. continuously compounded ACT/365) before taking spreads.

## Common pitfalls
- Treating $\mathbb E[X\mid\mathcal G]$ as a number rather than a random variable.
- Using American options (SPY) in the parity regression: early exercise breaks the equality. Use European index options (SPX); SPX settlement conventions (AM vs PM) shift the effective $T$.
- Mixing last-trade prices across strikes (non-synchronous); use simultaneous bid/ask mids.
- Ignoring dividends: $F\ne S e^{rT}$ for an index. The regression estimates $F$ directly, so do not impose $F$.
- Comparing a continuously compounded implied rate with a money-market-yield T-bill quote or with SOFR's ACT/360 simple rate without conversion.
- Reading a box rate as "the" risk-free rate: it embeds the funding/margin cost of the options market.

## Code patterns

Python: weighted parity regression per expiry, then box rates.
```python
import numpy as np, statsmodels.api as sm
def parity_fit(K, C_mid, P_mid, w, T):
    X = sm.add_constant(-K)                      # y = a - b K
    res = sm.WLS(C_mid - P_mid, X, weights=w).fit()
    a, b = res.params; se_b = res.bse[1]
    D, F = b, a / b
    r = -np.log(D) / T
    return dict(D=D, F=F, r=r, se_r=se_b / (b * T))
def box_rate(C1, C2, P1, P2, K1, K2, T):
    B = (C1 - C2) - (P1 - P2)
    return -np.log(B / (K2 - K1)) / T
def sofr_compounded(rates_pct, days):           # ACT/360 daily compounding over the window
    growth = np.prod(1 + rates_pct/100 * days/360)
    return (growth - 1) * 360 / days.sum()
```

C++20: conditional expectation on a binomial tree is one line per node, the same as pricing.
```cpp
// E_n[X] from the two children under (p, 1-p): the projection onto F_n.
inline double cond_exp(double x_up, double x_down, double p) { return p * x_up + (1.0 - p) * x_down; }
```

## Self-check questions
1. Prove the tower property from the partial-averaging definition.
2. Why is $\mathbb E[X\mid\mathcal G]$ the best $L^2$ predictor of $X$ given $\mathcal G$?
3. In the two-period binomial model compute $Z_1$ and check $\tilde{\mathbb E}[Y]=\mathbb E[Z_2Y]$ for a given $Y$.
4. Derive put–call parity by static replication. Which assumption fails for American options?
5. Show that the box-spread payoff is constant. What would a box price above $D(T)(K_2-K_1)$ imply?
6. In the parity regression, why does the slope estimate $D(T)$ and not $F$? How do you get $\mathrm{se}(\hat r_T)$?
7. List the conversions needed to compare an SPX-implied rate with a 3-month T-bill and with 3-month compounded SOFR.
