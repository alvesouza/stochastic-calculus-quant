---
quiz: "Class 13 — Term-structure estimation: derivations"
tags:
  ns: "Nelson–Siegel and Diebold–Li"
  kalman: "State space and the Kalman filter"
  shortrate: "Vasicek, CIR and Hull–White estimation"
---

## ns

Q: The Nelson–Siegel forward curve is $f(\tau)=\beta_0+\beta_1e^{-\lambda\tau}+\beta_2\lambda\tau e^{-\lambda\tau}$ and the zero yield is $y(\tau)=\frac1\tau\int_0^\tau f(s)\,ds$. Which loading multiplies $\beta_2$ in $y(\tau)$?
- $\frac{1-e^{-\lambda\tau}}{\lambda\tau}-\lambda\tau e^{-\lambda\tau}$
- $\frac{1-e^{-\lambda\tau}}{\lambda\tau}-e^{-\lambda\tau}$
- $\frac{1-e^{-\lambda\tau}}{\lambda}-\tau e^{-\lambda\tau}$
- $\frac{1-e^{-\lambda\tau}}{\lambda\tau}+e^{-\lambda\tau}$
<!-- YW5zOjE= -->
> By parts, $\int_0^\tau\lambda se^{-\lambda s}ds=\frac{1-e^{-\lambda\tau}}{\lambda}-\tau e^{-\lambda\tau}$; dividing by $\tau$ gives the curvature loading $\frac{1-e^{-\lambda\tau}}{\lambda\tau}-e^{-\lambda\tau}$, a hump that is zero at both ends. The third option is the integral before dividing by $\tau$, so it grows without bound instead of averaging. The first option subtracts the *forward* loading $\lambda\tau e^{-\lambda\tau}$ where the averaged term $e^{-\lambda\tau}$ belongs.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Nelson–Siegel and Svensson (NSB ch. 3)); deck class-13, "Nelson–Siegel: from forward to yield"; Nawalkha–Soto–Beliaeva ch. 3 (Estimation of the Term Structure)

Q: In the Nelson–Siegel yield curve $y(\tau)=\beta_0+\beta_1\frac{1-e^{-\lambda\tau}}{\lambda\tau}+\beta_2\Big(\frac{1-e^{-\lambda\tau}}{\lambda\tau}-e^{-\lambda\tau}\Big)$ with $\lambda>0$, what are the limits at the short and long ends?
- $y(0^+)=\beta_0$ and $y(\infty)=\beta_0+\beta_1$
- $y(0^+)=\beta_0+\beta_1+\beta_2$ and $y(\infty)=\beta_0$
- $y(0^+)=\beta_0+\beta_1$ and $y(\infty)=\beta_0$
- $y(0^+)=\beta_0+\beta_1$ and $y(\infty)=\beta_0+\beta_2$
<!-- YW5zOjI= -->
> As $\tau\to0$, $\frac{1-e^{-\lambda\tau}}{\lambda\tau}\to1$ and $e^{-\lambda\tau}\to1$, so the curvature loading tends to $1-1=0$ and $y\to\beta_0+\beta_1$ (the short rate). As $\tau\to\infty$ both loadings vanish and $y\to\beta_0$ (level). Adding $\beta_2$ at the short end forgets that the curvature loading starts at zero, which is what makes $\beta_2$ a pure hump.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Nelson–Siegel and Svensson (NSB ch. 3)); Nawalkha–Soto–Beliaeva ch. 3 (Estimation of the Term Structure)
> Similar: rules/13_term-structure-estimation.md, Self-check question 1

## kalman

Q: In the state space $\beta_t=c+T\beta_{t-1}+\eta_t$, $\eta_t\sim N(0,Q)$, $y_t=Z\beta_t+\varepsilon_t$, $\varepsilon_t\sim N(0,H)$, the filter has predicted covariance $P_{t|t-1}$. Which gain, updated covariance and innovation covariance are correct?
- $K_t=P_{t|t-1}Z^\top F_t^{-1}$, $P_{t|t}=(I-K_tZ)P_{t|t-1}$, $F_t=ZP_{t|t-1}Z^\top+H$
- $K_t=P_{t|t-1}Z^\top F_t^{-1}$, $P_{t|t}=(I-K_tZ)P_{t|t-1}$, $F_t=ZP_{t|t-1}Z^\top+Q$
- $K_t=ZP_{t|t-1}F_t^{-1}$, $P_{t|t}=(I+K_tZ)P_{t|t-1}$, $F_t=ZP_{t|t-1}Z^\top+H$
- $K_t=F_t^{-1}ZP_{t|t-1}$, $P_{t|t}=(I-K_tZ)P_{t|t-1}$, $F_t=Z^\top P_{t|t-1}Z+H$
<!-- YW5zOjA= -->
> The innovation $v_t=y_t-Za_{t|t-1}$ has covariance $ZP_{t|t-1}Z^\top+H$: state uncertainty mapped into observation space plus measurement noise. The gain is the regression coefficient of the state on the innovation, $P_{t|t-1}Z^\top F_t^{-1}$, and conditioning shrinks the covariance, $(I-K_tZ)P_{t|t-1}$. Putting $Q$ into $F_t$ confuses state noise (already inside $P_{t|t-1}$) with measurement noise.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Linear Gaussian state space and the Kalman filter); Jarrow ch. 17 (Parameter Estimation); Øksendal ch. 6 (The Filtering Problem: Kalman–Bucy)

Q: A Kalman filter for $k$-dimensional observations $y_t$ produces innovations $v_t$ with covariances $F_t$, measurement-noise covariance $H$ and predicted state covariances $P_{t|t-1}$. Which is the prediction-error decomposition of the Gaussian log-likelihood?
- $\ln L=-\tfrac12\sum_t\big[k\ln2\pi+\ln\det P_{t|t-1}+v_t^\top P_{t|t-1}^{-1}v_t\big]$
- $\ln L=-\tfrac12\sum_t\big[k\ln2\pi+\ln\det H+v_t^\top H^{-1}v_t\big]$
- $\ln L=-\tfrac12\sum_t\big[k\ln2\pi+\det F_t+v_t^\top F_t^{-1}v_t\big]$
- $\ln L=-\tfrac12\sum_t\big[k\ln2\pi+\ln\det F_t+v_t^\top F_t^{-1}v_t\big]$
<!-- YW5zOjM= -->
> Factor $p(y_{1:n})=\prod_tp(y_t\mid y_{1:t-1})$; each conditional is $N(Za_{t|t-1},F_t)$, so its log-density is $-\frac12[k\ln2\pi+\ln\det F_t+v_t^\top F_t^{-1}v_t]$. Using $H$ ignores state uncertainty; using $P_{t|t-1}$ mixes state and observation spaces (wrong dimension). The third option drops the log on the determinant. The filter computes this in $O(n)$.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Linear Gaussian state space and the Kalman filter); Jarrow ch. 17 (Parameter Estimation)
> Similar: rules/13_term-structure-estimation.md, Self-check question 4

Q: The state follows a stationary VAR(1), $\beta_t=c+T\beta_{t-1}+\eta_t$, $\eta_t\sim N(0,Q)$, with $\otimes$ the Kronecker product and $\operatorname{vec}$ the column stack. Which initial covariance $P_0$ is the stationary one?
- $\operatorname{vec}P_0=(I+T\otimes T)^{-1}\operatorname{vec}Q$
- $\operatorname{vec}P_0=(I-T\otimes T)\operatorname{vec}Q$
- $\operatorname{vec}P_0=(I-T\otimes T)^{-1}\operatorname{vec}Q$
- $\operatorname{vec}P_0=(I-T^\top T)^{-1}\operatorname{vec}Q$
<!-- YW5zOjI= -->
> Stationarity means $P_0=TP_0T^\top+Q$; applying $\operatorname{vec}(TPT^\top)=(T\otimes T)\operatorname{vec}P$ gives $(I-T\otimes T)\operatorname{vec}P_0=\operatorname{vec}Q$. The non-inverted option multiplies instead of solving; $T^\top T$ is not the vec form of $TPT^\top$.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Linear Gaussian state space and the Kalman filter); Greenberg ch. 10 (Time Series)

## shortrate

Q: Vasicek $dr=\kappa(\theta-r)\,dt+\sigma\,dW$ is sampled every $\Delta$. Which is the exact transition $r_{t+\Delta}\mid r_t\sim N(m,s^2)$?
- $m=\theta+(r_t-\theta)e^{-\kappa\Delta}$ and $s^2=\frac{\sigma^2}{2\kappa}\big(1-e^{-2\kappa\Delta}\big)$
- $m=\theta+(r_t-\theta)e^{-\kappa\Delta}$ and $s^2=\sigma^2\Delta\,e^{-2\kappa\Delta}$
- $m=r_t+\kappa(\theta-r_t)\Delta$ and $s^2=\frac{\sigma^2}{2\kappa}\big(1-e^{-2\kappa\Delta}\big)$
- $m=\theta+(r_t-\theta)e^{-\kappa\Delta}$ and $s^2=\frac{\sigma^2}{\kappa}\big(1-e^{-\kappa\Delta}\big)$
<!-- YW5zOjA= -->
> Solving the OU SDE, $r_{t+\Delta}=\theta+(r_t-\theta)e^{-\kappa\Delta}+\sigma\int_t^{t+\Delta}e^{-\kappa(t+\Delta-u)}dW_u$; by Itô isometry the variance is $\sigma^2\int_0^\Delta e^{-2\kappa v}dv=\frac{\sigma^2}{2\kappa}(1-e^{-2\kappa\Delta})$. $r_t+\kappa(\theta-r_t)\Delta$ is the Euler mean, biased at coarse sampling; $\sigma^2\Delta e^{-2\kappa\Delta}$ discounts only the endpoint instead of integrating $e^{-2\kappa v}$; the last option forgets the factor 2 in the exponent of the isometry integral.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Vasicek); Jarrow ch. 17 (Parameter Estimation); Shreve II 6.5 (Interest Rate Models)

Q: Exact Vasicek MLE at sampling step $\Delta$ is the AR(1) regression $r_{t+\Delta}=a+br_t+e_t$, $e_t\sim N(0,s^2)$. Which map recovers $(\kappa,\theta,\sigma^2)$ from $(a,b,s^2)$?
- $\kappa=(1-b)/\Delta$, $\theta=a/(1-b)$, $\sigma^2=s^2/\Delta$
- $\kappa=-\ln b/\Delta$, $\theta=a/(1-b)$, $\sigma^2=2\kappa s^2/(1-b^2)$
- $\kappa=-\ln b/\Delta$, $\theta=a/b$, $\sigma^2=2\kappa s^2/(1-b^2)$
- $\kappa=-\ln b/\Delta$, $\theta=a/(1-b)$, $\sigma^2=2\kappa s^2/(1-b)$
<!-- YW5zOjE= -->
> Match coefficients with the exact transition: $b=e^{-\kappa\Delta}$, $a=\theta(1-b)$, $s^2=\frac{\sigma^2}{2\kappa}(1-b^2)$. Inverting gives the second option. $(1-b)/\Delta$ and $s^2/\Delta$ are the Euler mapping, which agrees only as $\Delta\to0$; $a/b$ misreads the intercept, and $1-b$ in place of $1-b^2$ forgets that $e^{-2\kappa\Delta}=b^2$.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Vasicek); Jarrow ch. 17 (Parameter Estimation); Pelsser ch. 3 (Vasicek methodology)
> Similar: rules/13_term-structure-estimation.md, Self-check question 2

Q: CIR $dr=\kappa(\theta-r)\,dt+\sigma\sqrt r\,dW$ is sampled every $\Delta$, and $c=\frac{2\kappa}{\sigma^2(1-e^{-\kappa\Delta})}$. Then $2c\,r_{t+\Delta}\mid r_t$ is non-central $\chi^2$ with $\nu$ degrees of freedom and non-centrality $\lambda_{nc}$. Which pair is correct?
- $\nu=2\kappa\theta/\sigma^2$ and $\lambda_{nc}=2c\,r_te^{-\kappa\Delta}$
- $\nu=4\kappa\theta/\sigma^2$ and $\lambda_{nc}=2c\,(r_t-\theta)e^{-\kappa\Delta}$
- $\nu=4\kappa\theta/\sigma^2$ and $\lambda_{nc}=c\,r_te^{-\kappa\Delta}$
- $\nu=4\kappa\theta/\sigma^2$ and $\lambda_{nc}=2c\,r_te^{-\kappa\Delta}$
<!-- YW5zOjM= -->
> The rule gives $\nu=4\kappa\theta/\sigma^2$ and $\lambda_{nc}=2c\,r_te^{-\kappa\Delta}$; the $e^{-\kappa\Delta}$ carries mean reversion of the current rate, and the non-centrality uses $r_t$ itself, not its deviation from $\theta$ (the mean level enters through $\nu$). $2\kappa\theta/\sigma^2$ is the Feller ratio: Feller $2\kappa\theta\ge\sigma^2$ is the same as $\nu\ge2$, which is a different quantity from $\nu$ itself.
> Ref: rules/13_term-structure-estimation.md, Key concepts (CIR); Jarrow ch. 17 (Parameter Estimation)
> Similar: rules/13_term-structure-estimation.md, Self-check question 3

Q: Hull–White $dr=(\theta(t)-ar)\,dt+\sigma\,dW$ must reproduce today's instantaneous forward curve $f(0,t)$. Which $\theta(t)$ does that?
- $\theta(t)=\partial_tf(0,t)+af(0,t)+\frac{\sigma^2}{2a}\big(1-e^{-2at}\big)$
- $\theta(t)=\partial_tf(0,t)+af(0,t)-\frac{\sigma^2}{2a}\big(1-e^{-2at}\big)$
- $\theta(t)=\partial_tf(0,t)+af(0,t)+\frac{\sigma^2}{2a^2}\big(1-e^{-at}\big)^2$
- $\theta(t)=\partial_tf(0,t)+af(0,t)+\frac{\sigma^2}{a}\big(1-e^{-at}\big)$
<!-- YW5zOjA= -->
> The fit gives $\theta(t)=\partial_tf(0,t)+af(0,t)+\frac{\sigma^2}{2a}(1-e^{-2at})$: the slope of the forward curve, mean reversion around it, and a convexity term with the sign that keeps bond prices consistent. The $\frac{\sigma^2}{2a^2}(1-e^{-at})^2$ term is the convexity gap between $\mathbb E[r_t]$ and $f(0,t)$, not the term in $\theta$; the minus sign flips the correction. Because $\theta$ needs $\partial_tf$, a saw-tooth forward curve makes it jagged.
> Ref: rules/13_term-structure-estimation.md, Key concepts (Hull–White); Jarrow ch. 5 (Evolution of the Term Structure)
> Similar: rules/13_term-structure-estimation.md, Self-check question 7

Q: Under $\mathbb P$ the Vasicek short rate is $dr=\kappa(\theta^{\mathbb P}-r)\,dt+\sigma\,dW^{\mathbb P}$, and the constant market price of risk $\lambda$ defines $dW^{\mathbb Q}=dW^{\mathbb P}+\lambda\,dt$. Which risk-neutral parameters result?
- $\theta^{\mathbb Q}=\theta^{\mathbb P}+\lambda\sigma/\kappa$, with $\kappa$ and $\sigma$ unchanged
- $\theta^{\mathbb Q}=\theta^{\mathbb P}-\lambda\sigma$, with $\kappa$ and $\sigma$ unchanged
- $\theta^{\mathbb Q}=\theta^{\mathbb P}-\lambda\sigma/\kappa$, with $\kappa$ and $\sigma$ unchanged
- $\theta^{\mathbb Q}=\theta^{\mathbb P}-\lambda\sigma/\kappa$, with $\kappa$ unchanged and $\sigma^{\mathbb Q}=\sigma-\lambda$
<!-- YW5zOjI= -->
> Substitute $dW^{\mathbb P}=dW^{\mathbb Q}-\lambda\,dt$: $dr=[\kappa(\theta^{\mathbb P}-r)-\lambda\sigma]dt+\sigma dW^{\mathbb Q}=\kappa(\theta^{\mathbb P}-\lambda\sigma/\kappa-r)dt+\sigma dW^{\mathbb Q}$. Forgetting to divide by $\kappa$ gives $-\lambda\sigma$. A change of measure never changes the diffusion coefficient, so $\sigma$ is common to both: the time series identifies $\mathbb P$, the cross-section of yields identifies $\mathbb Q$.
> Ref: rules/13_term-structure-estimation.md, Key concepts ($\mathbb P$ vs $\mathbb Q$); Jarrow ch. 17 (Parameter Estimation)
> Similar: rules/13_term-structure-estimation.md, Self-check question 5
