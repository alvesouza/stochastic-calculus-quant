# Unit 13 - Term-structure estimation: Nelson–Siegel/Svensson, Diebold–Li, and Vasicek/CIR/Hull–White by MLE and Kalman filter

> **Class** - 13 (deck: Aula/class-13/class-13-term-structure-estimation.pdf; lab: Labs/lab-13-term-structure-estimation/)
> **Main book** - Nawalkha–Soto–Beliaeva, *Interest Rate Risk Modeling*, Ch. 3 (Estimation of the Term Structure) and Ch. 10 (PCA); Jarrow, *Modeling Fixed Income Securities and Interest Rate Options*, Ch. 17 (Parameter Estimation) and Ch. 5 (Evolution of the Term Structure)
> **Other refs** - Rebonato (RE) Ch. 18 (mean reversion in interest-rate models); Shreve II 6.5 (Interest Rate Models) and 10.2 (Affine-Yield Models); Klebaner Ch. 12 (Bonds, Rates, and Options); Pelsser Ch. 3 (Vasicek methodology); Øksendal Ch. 6 (The Filtering Problem: Kalman–Bucy); Greenberg Ch. 7–8 (MCMC, for the Bayesian NS) and Ch. 10 (Time Series); Koop–Poirier–Tobias Ch. 17–18 (stationary and nonstationary time series). Not on disk: Diebold & Li (2006), "Forecasting the term structure of government bond yields", *Journal of Econometrics*; Diebold & Rudebusch, *Yield Curve Modeling and Forecasting*. Data: Fed Board GSW nominal curve <https://www.federalreserve.gov/data/nominal-yield-curve.htm> (check the data's last date: the page has shown "Last Update: November 05, 2019"); US Treasury par yields <https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_par_yield_curve>; ANBIMA ETTJ methodology <https://www.anbima.com.br/data/files/9A/F4/E3/1F/4805B710B0F024B7882BA2A8/est-termo_metodologia_v2021.pdf> (direct download of daily parameters **unverified**); FRED <https://fred.stlouisfed.org> (SOFR); ECB €STR <https://data.ecb.europa.eu/data/data-categories/financial-markets-and-interest-rates/euro-money-market/euro-short-term-rate-data>; BCB SGS <https://www3.bcb.gov.br/sgspub/> (CDI).
> **Model course** - Capriotti, Columbia IEOR E4724 (short-rate models, practical calibration); Haugh E4703 Kalman/particle filtering in block (8); Columbia MATH GR5260 theory-plus-lab format

---
## Learning goals
- Fit Nelson–Siegel and Svensson curves to a daily cross-section and compare them with published Svensson curves (Fed GSW, ANBIMA).
- Estimate the Diebold–Li dynamic NS model in two steps and in one step (state space + Kalman filter) and test its forecasts against a random walk.
- Write the exact transition densities of Vasicek and CIR and estimate them by maximum likelihood with standard errors.
- Separate physical ($\mathbb P$) and risk-neutral ($\mathbb Q$) parameters and say which data identify which.
- Fit Hull–White $\theta(t)$ to an observed curve.

## Key concepts

**Nelson–Siegel and Svensson (NSB Ch. 3).** Zero yield at maturity $\tau$:
$$
y(\tau)=\beta_0+\beta_1\frac{1-e^{-\lambda\tau}}{\lambda\tau}+\beta_2\Big(\frac{1-e^{-\lambda\tau}}{\lambda\tau}-e^{-\lambda\tau}\Big)
\ \Big[+\ \beta_3\Big(\frac{1-e^{-\lambda_2\tau}}{\lambda_2\tau}-e^{-\lambda_2\tau}\Big)\Big]_{\text{Svensson}} .
$$
Loadings: level (1), slope (decays from 1 to 0), curvature (hump, peak at $\tau$ fixed by $\lambda$). $\lim_{\tau\to0}y=\beta_0+\beta_1$ (short rate), $\lim_{\tau\to\infty}y=\beta_0$. For fixed $\lambda$'s the fit is linear least squares in $\beta$; profile over $\lambda$. Fitting to par yields requires pricing the par bonds, not regressing par yields on zero loadings. GSW publishes its parameters as $\tau_1=1/\lambda_1,\tau_2=1/\lambda_2$.

**Diebold–Li (2006).** $y_t(\tau)=\Lambda(\tau;\lambda)\beta_t+\varepsilon_t(\tau)$ with $\lambda=0.0609$ and $\tau$ in months, as in Diebold–Li (2006) (curvature loading maximised near 30 months). Two-step: cross-sectional OLS for $\beta_t$ each date, then AR(1) (or VAR(1)) for each factor, forecast $\hat y_{t+h}=\Lambda\hat\beta_{t+h|t}$. One-step: the state-space form below, estimated jointly.

**Linear Gaussian state space and the Kalman filter.**
$$
\beta_t=c+T\beta_{t-1}+\eta_t,\ \eta_t\sim N(0,Q);\qquad y_t=Z\beta_t+\varepsilon_t,\ \varepsilon_t\sim N(0,H).
$$
Prediction $a_{t|t-1}=c+Ta_{t-1|t-1}$, $P_{t|t-1}=TP_{t-1|t-1}T^\top+Q$; innovation $v_t=y_t-Za_{t|t-1}$, $F_t=ZP_{t|t-1}Z^\top+H$; gain $K_t=P_{t|t-1}Z^\top F_t^{-1}$; update $a_{t|t}=a_{t|t-1}+K_tv_t$, $P_{t|t}=(I-K_tZ)P_{t|t-1}$. Prediction-error decomposition:
$$
\ln L=-\tfrac12\sum_{t=1}^n\Big[k\ln2\pi+\ln\det F_t+v_t^\top F_t^{-1}v_t\Big].
$$
Initialise at the stationary law ($\text{vec}P_0=(I-T\otimes T)^{-1}\text{vec}Q$). Check: on a small sample the filter's $\ln L$ equals the brute-force multivariate normal log-density of the stacked $y_{1:n}$. Continuous-time analogue: Kalman–Bucy (Øksendal Ch. 6).

**Vasicek** $dr=\kappa(\theta-r)\,dt+\sigma\,dW$. Exact transition (sampling step $\Delta$):
$$
r_{t+\Delta}\mid r_t\sim N\!\Big(\theta+(r_t-\theta)e^{-\kappa\Delta},\ \frac{\sigma^2}{2\kappa}\big(1-e^{-2\kappa\Delta}\big)\Big),
$$
so exact MLE is an AR(1) regression $r_{t+\Delta}=a+br_t+e_t$ with $\kappa=-\ln b/\Delta$, $\theta=a/(1-b)$; SEs by the delta method or the inverse Hessian. $\kappa$ is badly identified in short samples (upward bias).
Affine bond price (S-II 10.2), with $\mathbb Q$-parameters and $B(\tau)=(1-e^{-\kappa\tau})/\kappa$:
$$
P(t,t+\tau)=\exp\Big\{\Big(\theta-\frac{\sigma^2}{2\kappa^2}\Big)\big(B(\tau)-\tau\big)-\frac{\sigma^2B(\tau)^2}{4\kappa}-B(\tau)\,r_t\Big\}.
$$

**CIR** $dr=\kappa(\theta-r)\,dt+\sigma\sqrt r\,dW$, Feller condition $2\kappa\theta\ge\sigma^2$ keeps $r>0$. Exact transition: with $c=\frac{2\kappa}{\sigma^2(1-e^{-\kappa\Delta})}$,
$$
2c\,r_{t+\Delta}\mid r_t\ \sim\ \chi'^2\Big(\nu=\frac{4\kappa\theta}{\sigma^2},\ \lambda_{nc}=2c\,r_te^{-\kappa\Delta}\Big)\quad(\text{non-central }\chi^2),
$$
density of $r_{t+\Delta}$ $=2c\,f_{\chi'^2}(2cr_{t+\Delta})$. Support $r\ge0$: €STR was negative for part of its history, so CIR cannot fit it without a shift.

**Hull–White** $dr=(\theta(t)-ar)\,dt+\sigma\,dW$ fits today's curve exactly:
$$
\theta(t)=\frac{\partial f(0,t)}{\partial t}+af(0,t)+\frac{\sigma^2}{2a}\big(1-e^{-2at}\big).
$$
Needs a smooth instantaneous forward curve: use the Unit 12 curve with a smooth interpolator, or NS/Svensson.

**$\mathbb P$ vs $\mathbb Q$.** With market price of risk $\lambda$ (constant, Vasicek): $dW^{\mathbb Q}=dW^{\mathbb P}+\lambda\,dt$ gives $\theta^{\mathbb Q}=\theta^{\mathbb P}-\lambda\sigma/\kappa$. Time series of the short rate identifies $\mathbb P$; the cross-section of yields identifies $\mathbb Q$; $\sigma$ is common. A joint state-space model with yields as observations (Kalman) estimates both.

**Diebold–Mariano test.** Loss differential $d_t=L(e^{(1)}_{t})-L(e^{(2)}_{t})$ for $h$-step errors; $DM=\bar d/\sqrt{\widehat{\text{LRV}}(d)/n}\to N(0,1)$ under equal accuracy, with a HAC long-run variance (Newey–West, $h-1$ lags).

**Bayesian NS.** Given $\lambda$, the factors $\beta_t$ follow a VAR; a Gibbs sampler alternates $\beta_{1:n}\mid\cdot$ (regression per date, or forward-filtering backward-sampling), VAR coefficients $\mid\cdot$ (normal), $Q,H\mid\cdot$ (inverse-Wishart/gamma); Greenberg Ch. 7–8. Report posterior bands for the factors.

## Common pitfalls
- Fitting NS in yield space to par yields (mixes coupon effects with the curve).
- Free $\lambda$ with multiple local minima: profile it on a grid, then refine.
- Euler discretisation used as "MLE" at daily frequency is fine; at monthly frequency it is biased — use the exact densities.
- Annualising $\Delta$ wrongly (business days vs 365) changes $\kappa$ and $\sigma$.
- Comparing in-sample RMSE across models with different parameter counts and calling it forecasting.
- Using GSW data beyond its last published date (check before relying on it).
- Kalman with a non-positive-definite $F_t$ (numerical): use the Joseph form or a square-root filter.

## Code patterns
```python
import numpy as np
from scipy.stats import ncx2, norm

def ns_loadings(tau, lam):
    x = lam * tau
    s = (1 - np.exp(-x)) / x
    return np.column_stack([np.ones_like(tau), s, s - np.exp(-x)])

def vasicek_loglik(p, r, dt):
    k, th, s = p
    m = th + (r[:-1] - th) * np.exp(-k * dt)
    v = s**2 / (2 * k) * (1 - np.exp(-2 * k * dt))
    return norm.logpdf(r[1:], m, np.sqrt(v)).sum()

def cir_loglik(p, r, dt):
    k, th, s = p
    c = 2 * k / (s**2 * (1 - np.exp(-k * dt)))
    return (np.log(2 * c) + ncx2.logpdf(2 * c * r[1:], 4 * k * th / s**2,
                                        2 * c * r[:-1] * np.exp(-k * dt))).sum()

def kalman_loglik(y, Z, H, c, T, Q, a0, P0):
    a, P, ll = a0, P0, 0.0
    for yt in y:
        a, P = c + T @ a, T @ P @ T.T + Q
        v = yt - Z @ a; F = Z @ P @ Z.T + H
        Fi = np.linalg.inv(F); K = P @ Z.T @ Fi
        ll += -0.5 * (len(yt) * np.log(2 * np.pi) + np.linalg.slogdet(F)[1] + v @ Fi @ v)
        a, P = a + K @ v, P - K @ Z @ P
    return ll
```

## Self-check questions
1. What happens to the NS curvature loading as $\lambda\to0$ and $\lambda\to\infty$? Why fix $\lambda$ in Diebold–Li?
2. Show that exact Vasicek MLE reduces to an AR(1) regression and derive $\hat\kappa,\hat\theta$ from its coefficients.
3. Why is the CIR transition a scaled non-central $\chi^2$? What role does the Feller condition play in estimation?
4. Derive the prediction-error decomposition of the Gaussian likelihood and explain why the Kalman filter computes it in $O(n)$.
5. Which parameters of Vasicek are identified by a time series of overnight rates alone, and which need bond yields?
6. A Diebold–Li 12-month forecast beats the random walk in RMSE by a small margin. What does the DM test add, and why HAC?
7. Why does Hull–White need $\partial f/\partial t$, and what does a saw-tooth forward curve do to $\theta(t)$?
