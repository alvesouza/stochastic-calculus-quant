---
quiz: "Class 13 — Term-structure estimation: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: A latent state $\beta_t\in\mathbb R^k$ follows $\beta_t=c+T\beta_{t-1}+\eta_t$, $\eta_t\sim N(0,Q)$, and yields $y_t\in\mathbb R^N$ satisfy $y_t=d+Z\beta_t+\varepsilon_t$, $\varepsilon_t\sim N(0,H)$, with $\beta_0,\{\eta_t\},\{\varepsilon_t\}$ mutually independent; $a_{t|t-1}$ and $P_{t|t-1}$ are the mean and variance of $\beta_t$ given $y_{1:t-1}$, $v_t=y_t-d-Za_{t|t-1}$ and $F_t=ZP_{t|t-1}Z^\top+H$. Which statement of the exact log-likelihood, with what makes it exact, is correct?
- $\ln L=-\frac12\sum_t(N\ln2\pi+\ln\det F_t+v_t^\top F_t^{-1}v_t)$, exact because linearity and Gaussian shocks give $y_t\mid y_{1:t-1}\sim N(d+Za_{t|t-1},F_t)$
- $\ln L=-\frac12\sum_t(N\ln2\pi+\ln\det H+v_t^\top H^{-1}v_t)$, exact because given the state the yields are independent $N(d+Z\beta_t,H)$ draws
- $\ln L=-\frac12\sum_t(N\ln2\pi+\ln\det F_t+v_t^\top F_t^{-1}v_t)$, exact for any shock law with these two moments, as the filter uses only means and variances
- $\ln L=-\frac12\sum_t(N\ln2\pi+\ln\det F_t+v_t^\top F_t^{-1}v_t)$ with $v_t$ built from $a_{t|t}$, since the filtered state uses all the data up to date $t$
<!-- YW5zOjA= -->
> Prediction-error decomposition: the chain rule gives $p(y_{1:n})=\prod_tp(y_t\mid y_{1:t-1})$ for any model, and the induction behind the Kalman theorem shows that, under linearity, Gaussian mutually independent shocks and invertible $F_t$, $y_t\mid y_{1:t-1}$ is $N(d+Za_{t|t-1},F_t)$. Using $H$ ignores the uncertainty about the latent state, which must be integrated out; without Gaussianity the conditional law of $y_t$ is not normal and the formula is no longer the exact likelihood; a residual built from $a_{t|t}$ already uses $y_t$, so it is not an innovation.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Linear Gaussian state space and the Kalman filter); deck class-13, "Theorem: the Kalman filter", "Theorem: prediction-error decomposition"; Jarrow ch. 17 (Parameter Estimation); Øksendal ch. 6 (Kalman–Bucy)

Q: The short rate follows Vasicek, $dr_t=\kappa(\theta-r_t)\,dt+\sigma\,dW_t$ with $\kappa,\sigma>0$, and is observed every $\Delta$ years; the regression $r_i=a+br_{i-1}+e_i$ is fitted by OLS, giving $\hat a,\hat b$ and $\hat s^2=\mathrm{RSS}/n$. Which statement links the likelihood, the condition for an interior maximum and the estimates correctly?
- The Euler density makes OLS the exact MLE at any $\Delta$; then $\hat\kappa=(1-\hat b)/\Delta$ and $\hat\theta=\hat a/(1-\hat b)$, valid whenever $\hat b<1$
- The exact transition makes OLS the exact MLE; then $\hat\kappa=-\ln\hat b/\Delta$ and $\hat\theta=\hat a/\hat b$, valid whenever $0<\hat b<1$ holds
- The exact transition makes OLS the exact MLE; then $\hat\kappa=-\ln\hat b/\Delta$ and $\hat\theta=\hat a/(1-\hat b)$, valid only when $0<\hat b<1$
- The exact transition makes OLS the exact MLE; then $\hat\kappa=-\ln\hat b/\Delta$ and $\hat\theta=\hat a/(1-\hat b)$, valid for any $\hat b>0$ by invariance
<!-- YW5zOjI= -->
> The exact transition gives $r_i\mid r_{i-1}\sim N(a+br_{i-1},s^2)$ with $b=e^{-\kappa\Delta}$, $a=\theta(1-b)$, $s^2=\frac{\sigma^2}{2\kappa}(1-b^2)$; by the Markov property the conditional log-likelihood is a sum of normal log-densities, maximised by OLS. The map $(\kappa,\theta,\sigma)\mapsto(a,b,s^2)$ is one-to-one onto $\{0<b<1\}$, so invariance transfers the maximiser only when $0<\hat b<1$; if $\hat b\ge1$ there is no interior maximum in $\kappa>0$. The Euler form $(1-\hat b)/\Delta$ is a different model at monthly frequency, and $\theta=a/b$ inverts the wrong relation.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Vasicek); deck class-13, "Proposition 5: exact Vasicek MLE is OLS", "Proof of Proposition 5"; Jarrow ch. 17 (Parameter Estimation)

## formal-setup

Q: On $(\Omega,\mathcal F,(\mathcal F_t),\mathbb P)$ with a $\mathbb P$-Brownian motion $W$, the short rate $r_t$ follows a one-factor affine SDE; $\lambda_t$ is the market price of risk and $P(t,T)$ the price of a default-free zero-coupon bond paying 1 at $T$. Which formulation of the pricing and forecasting problem is correct?
- $\mathbb Q$ is defined by $dW^{\mathbb Q}_t=dW_t+\lambda_t\,dt$; $P(t,T)=\mathbb E^{\mathbb P}_t[e^{-\int_t^Tr_s\,ds}]$ prices bonds, and forecasts use the $\mathbb Q$-drift
- $\mathbb Q$ is defined by $dW^{\mathbb Q}_t=dW_t+\lambda_t\,dt$; $P(t,T)=\mathbb E^{\mathbb Q}_t[e^{-\int_t^Tr_s\,ds}]$ prices bonds, and forecasts use the $\mathbb P$-drift
- $\mathbb Q$ is defined by $dW^{\mathbb Q}_t=dW_t+\lambda_t\,dt$; $P(t,T)=e^{-\mathbb E^{\mathbb Q}_t[\int_t^Tr_s\,ds]}$ prices bonds, and forecasts use the $\mathbb P$-drift
- $\mathbb Q$ is defined by $dW^{\mathbb Q}_t=\lambda_t\,dW_t$; $P(t,T)=\mathbb E^{\mathbb Q}_t[e^{-\int_t^Tr_s\,ds}]$ prices bonds, and forecasts use the $\mathbb P$-drift
<!-- YW5zOjE= -->
> The two measures have two jobs: Girsanov shifts the drift through $dW^{\mathbb Q}=dW+\lambda\,dt$, bonds are $\mathbb Q$-expectations of the discount factor, and forecasts and risk use $\mathbb P$. A $\mathbb P$-expectation prices with a risk premium inside the drift; exponentiating the expected integral drops the convexity term ($e^{-\mathbb E+\frac12\operatorname{Var}}$ in the Gaussian case); $\lambda_t\,dW_t$ rescales the noise, which a change of measure never does.
> Ref: rules/13_term-structure-estimation.md, Key concepts ($\mathbb P$ vs $\mathbb Q$); deck class-13, "Definition: short-rate models under two measures"; Shreve II 6.5 (Interest Rate Models)

Q: A linear Gaussian state-space model has transition $\beta_t=c+T\beta_{t-1}+\eta_t$ and measurement $y_t=d+Z\beta_t+\varepsilon_t$, where row $j$ of $y_t$ is the zero yield $y_t(\tau_j)$. With $L_1(x)=(1-e^{-x})/x$, $L_2(x)=L_1(x)-e^{-x}$, NS decay $\lambda$, and an affine short-rate model with $P(t,t+\tau)=e^{-a(\tau)-b(\tau)r_t}$, which mapping into $(d_j,Z_j,\beta_t)$ is correct?
- Diebold–Li: $Z_j=(1,L_1(\lambda\tau_j),L_2(\lambda\tau_j))$, latent $\beta_t$; affine: $Z_j=b(\tau_j)$, $d_j=a(\tau_j)$, latent state $\beta_t=r_t$
- Diebold–Li: $Z_j=(1,e^{-\lambda\tau_j},\lambda\tau_je^{-\lambda\tau_j})$, latent $\beta_t$; affine: $Z_j=b(\tau_j)/\tau_j$, $d_j=a(\tau_j)/\tau_j$, latent $\beta_t=r_t$
- Diebold–Li: $Z_j=(1,L_1(\lambda\tau_j),L_2(\lambda\tau_j))$, latent $\beta_t$; affine: $Z_j=-b(\tau_j)/\tau_j$, $d_j=-a(\tau_j)/\tau_j$, latent $\beta_t=r_t$
- Diebold–Li: $Z_j=(1,L_1(\lambda\tau_j),L_2(\lambda\tau_j))$, latent $\beta_t$; affine: $Z_j=b(\tau_j)/\tau_j$, $d_j=a(\tau_j)/\tau_j$, latent $\beta_t=r_t$
<!-- YW5zOjM= -->
> The measurement equation is written for yields. NS yields are the maturity-averages of the NS forward curve, so the loadings are $(1,L_1,L_2)$, not the forward-curve terms $(1,e^{-\lambda\tau},\lambda\tau e^{-\lambda\tau})$. In an affine model $y(\tau)=-\ln P/\tau=(a(\tau)+b(\tau)r_t)/\tau$, so the loadings carry $1/\tau$ and a positive sign; without $1/\tau$ the observation is $-\ln P$, not a yield. In both cases the state is latent and filtered.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Nelson–Siegel and Svensson; Diebold–Li (2006); Linear Gaussian state space); deck class-13, "Definition: linear Gaussian state-space model", "State-space form: the picture"; Nawalkha–Soto–Beliaeva ch. 3; Shreve II 10.2 (Affine-Yield Models)

## conditions

Q: Under $\mathbb Q$, $dr_t=(\theta(t)-ar_t)\,dt+\sigma\,dW^{\mathbb Q}_t$ with constants $a,\sigma>0$, and $f^M(0,t)$ is today's market instantaneous forward curve. Which condition on $\theta(t)$ makes model zero-coupon prices match $P^M(0,T)$ for every $T$, and what does it require of $f^M$?
- $\theta(t)=\partial_tf^M(0,t)+af^M(0,t)+\frac{\sigma^2}{2a}(1-e^{-2at})$; $f^M$ must be $C^1$, so a smooth interpolator or an NS curve is used
- $\theta(t)=af^M(0,t)+\frac{\sigma^2}{2a}(1-e^{-2at})$; $f^M$ need not be differentiable, so a piecewise-flat bootstrapped curve is adequate
- $\theta(t)=\partial_tf^M(0,t)+af^M(0,t)-\frac{\sigma^2}{2a}(1-e^{-2at})$; $f^M$ must be $C^1$, so a smooth interpolator or an NS curve is used
- $\theta(t)=\partial_tf^M(0,t)+af^M(0,t)+\frac{\sigma^2}{2a^2}(1-e^{-at})^2$; $f^M$ must be $C^1$, so a smooth interpolator or an NS curve is used
<!-- YW5zOjA= -->
> The model forward is $f(0,T)=\alpha(T)-g(T)$ with $\alpha=\mathbb E^{\mathbb Q}r_T$ solving $\alpha'=\theta-a\alpha$ and $g=\frac{\sigma^2}{2a^2}(1-e^{-aT})^2$. Setting $f=f^M$ gives $\theta=\partial_Tf^M+af^M+g'+ag$, and $g'+ag=\frac{\sigma^2}{2a}(1-e^{-2aT})$, a positive convexity term. Writing $g$ instead of $g'+ag$, flipping its sign, or dropping $\partial_tf^M$ misprices the curve; a piecewise-flat forward makes $\partial_tf^M$ a sum of Dirac masses and $\theta$ unusable.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Hull–White); deck class-13, "Theorem: fitting Hull--White to today's curve", "Proof (continued): solving for $\theta$"; Shreve II 6.5 (Interest Rate Models)

Q: Under CIR, $dr_t=\kappa(\theta-r_t)\,dt+\sigma\sqrt{r_t}\,dW_t$ with $\kappa,\theta,\sigma>0$ and $r_0>0$, and the exact transition makes $2c\,r_{t+\Delta}$ non-central $\chi^2$ with $\nu=4\kappa\theta/\sigma^2$ degrees of freedom. Which condition keeps $r$ away from zero, and what does the exact likelihood require of the data?
- $\kappa\theta\ge\sigma^2$, i.e. $\nu\ge4$; the likelihood is defined for any observed rates, since reversion to $\theta$ absorbs the negative ones
- $2\kappa\theta\ge\sigma^2$, i.e. $\nu\ge2$; the likelihood is defined for any observed rates, since the $\chi'^2$ density extends below zero
- $2\kappa\theta\ge\sigma^2$, i.e. $\nu\ge2$; observed rates must be positive, so a series with negative fixings needs a shifted model
- $2\kappa\theta\le\sigma^2$, i.e. $\nu\le2$; observed rates must be positive, so a series with negative fixings needs a shifted model
<!-- YW5zOjI= -->
> The Feller condition $2\kappa\theta\ge\sigma^2$, equivalently $\nu\ge2$, keeps $r$ from reaching zero; the reversed inequality is the case where the zero bound is reachable. The non-central $\chi^2$ has support $[0,\infty)$, so the exact likelihood is undefined at zero or negative rates: €STR, negative for years, needs a shift $r+\delta$ or Vasicek. Mean reversion does not change the support of the law.
> Ref: rules/13_term-structure-estimation.md, Key concepts (CIR); deck class-13, "CIR: moments, Feller condition, likelihood"; Shreve II 6.5 (Interest Rate Models)

## assumptions

Q: Diebold–Li model yields as $y_t(\tau)=\beta_{0t}+\beta_{1t}L_1(\lambda\tau)+\beta_{2t}L_2(\lambda\tau)+\varepsilon_t(\tau)$, with $L_1(x)=(1-e^{-x})/x$, $L_2(x)=L_1(x)-e^{-x}$, factors $\beta_t$ and NS decay $\lambda$. What does holding $\lambda$ fixed across dates buy, and what breaks if it is re-estimated freely at every date?
- It makes the loadings arbitrage-free, so the factors price bonds; re-estimated freely, the curve no longer reprices the zero yields
- It makes the factors stationary AR(1) processes by construction; re-estimated freely, the forecasts become those of a random walk
- It makes the fit exact at every maturity, so residuals vanish; re-estimated freely, the cross-section becomes nonlinear to optimise
- It makes each cross-section an OLS fit with stable loadings; re-estimated freely, the factors lose their meaning and turn noisy
<!-- YW5zOjM= -->
> With $\lambda$ fixed the model is linear in $\beta$, so each date is an OLS regression and level, slope and curvature keep the same loadings over time; that is what makes their time series comparable and forecastable. Freeing $\lambda$ every date makes the factors lose their interpretation and their series noisy. The NS family is not arbitrage-free in general, residuals are kept on purpose (parsimony), and the AR(1) dynamics of the factors are an assumption in their own right.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Nelson–Siegel and Svensson; Diebold–Li (2006)); deck class-13, "Nelson--Siegel factor loadings", "Pitfalls (1/3): curve fitting"; Nawalkha–Soto–Beliaeva ch. 3

Q: The state $\beta_t=c+T\beta_{t-1}+\eta_t$, $\eta_t\sim N(0,Q)$, drives a Kalman filter started from $\beta_0\sim N(a_0,P_0)$. What does assuming every eigenvalue of $T$ lies inside the unit circle buy, and what replaces it when the level factor has a unit root?
- A unique stationary law with $\Sigma=T\Sigma T^\top+Q$, hence $P_0=Q$ itself; with a unit root, set $P_0=0$ and start the filter at the first yield $y_1$
- A stationary law, $P_0$ solving $\operatorname{vec}P_0=(I-T\otimes T)^{-1}\operatorname{vec}Q$; with a unit root, a diffuse $P_0$ and the first $\ln L$ terms dropped
- A stationary law, $P_0$ solving $\operatorname{vec}P_0=(I-T\otimes T)^{-1}\operatorname{vec}Q$; with a unit root, the Kalman recursions themselves no longer hold
- Invertibility of $F_t$ at every date, so that the gain $K_t$ exists; with a unit root, $F_t$ turns singular and the likelihood is then undefined
<!-- YW5zOjE= -->
> Stability of $T$ makes $I-T\otimes T$ invertible (its eigenvalues are products of those of $T$), so the Lyapunov equation $\Sigma=T\Sigma T^\top+Q$ has a unique solution and the filter can start at the stationary law $N((I-T)^{-1}c,\Sigma)$. With a unit root there is no stationary law: use a diffuse prior ($P_0$ large) and drop the first likelihood terms. The recursions themselves need only linearity, Gaussian shocks and invertible $F_t$, which $H$ positive definite secures; $P_0=Q$ or $P_0=0$ misstates the initial uncertainty.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Linear Gaussian state space and the Kalman filter, initialisation); deck class-13, "Initialisation at the stationary law"; Greenberg ch. 10 (Time Series)

## formal-results

Q: Let $dr_t=\kappa(\theta-r_t)\,dt+\sigma\,dW_t$ with constants $\kappa>0$, $\sigma>0$, and a sampling step $\Delta>0$. Which statement of the conditional law of $r_{t+\Delta}$ given $\mathcal F_t$, with the reason it holds, is correct?
- $N\bigl(r_t+\kappa(\theta-r_t)\Delta,\ \sigma^2\Delta\bigr)$, exact because the drift and diffusion are frozen over each step of length $\Delta$
- $N\bigl(\theta+(r_t-\theta)e^{-\kappa\Delta},\ \frac{\sigma^2}{2\kappa}(1-e^{-\kappa\Delta})\bigr)$, exact because the Itô integral has a deterministic integrand
- $N\bigl(\theta+(r_t-\theta)e^{-\kappa\Delta},\ \frac{\sigma^2}{2\kappa}(1-e^{-2\kappa\Delta})\bigr)$, exact because the Itô integral has a deterministic integrand
- $N\bigl(\theta+(r_t-\theta)e^{-\kappa\Delta},\ \frac{\sigma^2}{2\kappa}(1-e^{-2\kappa\Delta})\bigr)$, exact only in the limit, as Gaussianity needs $\Delta\to0$
<!-- YW5zOjI= -->
> The integrating factor gives $r_{t+\Delta}=\theta+(r_t-\theta)e^{-\kappa\Delta}+\sigma\int_t^{t+\Delta}e^{-\kappa(t+\Delta-s)}dW_s$. The integrand is deterministic, so the integral is Gaussian, independent of $\mathcal F_t$, with Itô-isometry variance $\sigma^2\int_0^\Delta e^{-2\kappa u}du=\frac{\sigma^2}{2\kappa}(1-e^{-2\kappa\Delta})$ (the exponent carries $2\kappa$). The law is exact for every $\Delta>0$, which is why exact MLE exists; the Euler law is only its first-order approximation and is biased at monthly frequency.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Vasicek); deck class-13, "Theorem: the Vasicek transition law"; Shreve II 6.5 (Interest Rate Models)

Q: Under $\mathbb P$, $dr_t=\kappa(\theta^{\mathbb P}-r_t)\,dt+\sigma\,dW_t$, and $\mathbb Q$ is defined by $dW^{\mathbb Q}_t=dW_t+\lambda\,dt$ with a market price of risk $\lambda$. Which statement of the $\mathbb Q$-dynamics, with its hypotheses, is correct?
- With constant $\lambda$ (Novikov holds), $\kappa$ and $\sigma$ are unchanged and $\theta^{\mathbb Q}=\theta^{\mathbb P}-\lambda\sigma/\kappa$
- With constant $\lambda$ (Novikov holds), $\kappa$ and $\sigma$ are unchanged and $\theta^{\mathbb Q}=\theta^{\mathbb P}+\lambda\sigma/\kappa$
- With constant $\lambda$ (Novikov holds), $\theta$ and $\sigma$ are unchanged and $\kappa^{\mathbb Q}=\kappa-\lambda\sigma/\theta^{\mathbb P}$
- With any adapted $\lambda_t$ (no condition), $\kappa$ and $\sigma$ are unchanged and $\theta^{\mathbb Q}=\theta^{\mathbb P}-\lambda_t\sigma/\kappa$
<!-- YW5zOjA= -->
> Substituting $dW=dW^{\mathbb Q}-\lambda\,dt$ gives drift $\kappa\theta^{\mathbb P}-\kappa r-\lambda\sigma=\kappa(\theta^{\mathbb P}-\lambda\sigma/\kappa-r)$: the speed and the volatility stay, only the long-run mean moves. Girsanov needs $W^{\mathbb Q}$ to be a $\mathbb Q$-Brownian motion, which Novikov guarantees for constant $\lambda$; with a general adapted $\lambda_t$ the $\mathbb Q$-process need not be Vasicek with a constant mean, and the change of measure needs its own condition. The plus sign reverses the convention $dW^{\mathbb Q}=dW+\lambda\,dt$.
> Ref: rules/13_term-structure-estimation.md, Key concepts ($\mathbb P$ vs $\mathbb Q$); deck class-13, "Proposition 6: $\mathbb P$ versus $\mathbb Q$ in Vasicek"; Shreve II 6.5 (Interest Rate Models)

## empirics

Q: Two methods give $h$-step forecast errors $e^{(1)}_t,e^{(2)}_t$ for a yield, $d_t=L(e^{(1)}_t)-L(e^{(2)}_t)$ is the loss differential over $n$ out-of-sample dates, and $\bar d$ is its mean. Which Diebold–Mariano setup is correct?
- $DM=\bar d/\sqrt{\hat\gamma_d(0)/n}\Rightarrow N(0,1)$ under equal accuracy, since forecast errors at different dates are independent for every $h$
- $DM=\bar d/\sqrt{\widehat{\mathrm{LRV}}/n}\Rightarrow N(0,1)$ under equal accuracy, with parameters fitted once on the full sample, test dates included
- $DM=\bar d/\sqrt{\widehat{\mathrm{LRV}}/n}\Rightarrow t_{h-1}$ under equal accuracy, with Newey–West using $n-1$ lags since all the errors overlap
- $DM=\bar d/\sqrt{\widehat{\mathrm{LRV}}/n}\Rightarrow N(0,1)$ under equal accuracy, with Newey–West using $h-1$ lags since $h$-step errors are MA($h-1$)
<!-- YW5zOjM= -->
> Under $H_0:\mathbb Ed_t=0$, with $d_t$ covariance-stationary and a CLT, $\sqrt n\,\bar d$ has variance equal to the long-run variance, so $DM\Rightarrow N(0,1)$ with a consistent HAC estimator. Optimal $h$-step errors overlap and are MA($h-1$), so $\gamma_d(j)\neq0$ for $|j|\le h-1$: Newey–West with $h-1$ lags, not the plain variance. Parameters must be re-estimated with data up to $t$ only; fitting on the full sample is look-ahead.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Diebold–Mariano test); deck class-13, "Theorem: the Diebold--Mariano test", "Empirical side: estimators and what they test"; Diebold & Li (2006), J. Econometrics (paper, not on disk)

Q: A Vasicek model $dr_t=\kappa(\theta-r_t)\,dt+\sigma\,dW_t$ is estimated by exact MLE from an overnight-rate series sampled every $\Delta$ years over a span $\mathcal T=n\Delta$. Which statement about identification and bias matches the course?
- Raising the frequency at fixed $\mathcal T$ drives the variance of $\hat\kappa$ to zero; $\hat\kappa$ is unbiased; $\sigma$ needs a long span to pin down
- $\hat\kappa$ is pinned down by the span $\mathcal T$, not the frequency, and is biased up; $\sigma$ is estimated precisely from quadratic variation
- $\hat\kappa$ is pinned down by the span $\mathcal T$, not the frequency, and is biased down; $\sigma$ needs bond prices as it is a $\mathbb Q$-parameter
- $\hat\kappa$ and $\sigma$ are both pinned down by the frequency, so daily data over a few years identify them; only $\theta$ needs a long span
<!-- YW5zOjE= -->
> With $\mathcal T$ fixed and $\Delta\to0$, $\operatorname{Var}(\hat\kappa)$ tends to a positive limit of order $2\kappa/\mathcal T$: more ticks do not help, more years do. The AR(1) slope $\hat b$ is biased down in finite samples (Kendall bias), so $\hat\kappa=-\ln\hat b/\Delta$ is biased up, and near a unit root the normal approximation fails. $\sigma$ is common to $\mathbb P$ and $\mathbb Q$ and is identified by the quadratic variation, so it is sharp even on a short span.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Vasicek); Common pitfalls; deck class-13, "Standard errors and the bias of $\hat\kappa$", "Empirical side: threats"; Jarrow ch. 17 (Parameter Estimation)
