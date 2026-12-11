---
quiz: "Class 14 — Short-rate, HJM and LMM models: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: Under a pricing measure $\mathbb Q$ with Brownian motion $\tilde W$, instantaneous forwards follow $df(t,T)=\alpha(t,T)\,dt+\sigma(t,T)\cdot d\tilde W_t$, bond prices are $P(t,T)=e^{-\int_t^Tf(t,u)\,du}$ and $R(t)=f(t,t)$ is the short rate. Which no-arbitrage condition, and which restriction on $\alpha$ it implies, are correct?
- Each $P(t,T)$ must itself be a $\mathbb Q$-martingale, which forces $\alpha(t,T)=0$, so that forwards are driftless under $\mathbb Q$ for every $T$
- Each $P(t,T)$ discounted by the bank account must be a $\mathbb Q$-martingale, which forces $\alpha(t,T)=\sigma(t,T)\cdot\int_t^T\sigma(t,u)\,du$
- Each $P(t,T)$ discounted by the bank account must be a $\mathbb Q$-martingale, which forces $\alpha(t,T)=\frac12\bigl|\int_t^T\sigma(t,u)\,du\bigr|^2$
- Each $P(t,T)$ discounted by the bank account must be a $\mathbb Q$-martingale, which forces $\alpha(t,T)=-\sigma(t,T)\cdot\int_t^T\sigma(t,u)\,du$
<!-- YW5zOjE= -->
> With $X=-\int_t^Tf(t,u)\,du$, Itô gives $dP=P[(R-\alpha^\ast+\frac12|\sigma^\ast|^2)\,dt-\sigma^\ast\cdot d\tilde W]$, where $\alpha^\ast,\sigma^\ast$ are the integrals of $\alpha,\sigma$ over $[t,T]$. Discounted bonds are $\mathbb Q$-martingales only if the drift of $P$ is $R$, so $\alpha^\ast=\frac12|\sigma^\ast|^2$ for all $T$; differentiating in $T$ gives the HJM condition, and under $\mathbb Q$ only volatilities are free. $\frac12|\sigma^\ast|^2$ is the integrated condition, not $\alpha$ itself; the sign flip breaks the martingale property; an undiscounted bond drifts at $R$, so it is not a martingale.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (HJM (S-II 10.3; Hull Ch. 32)); deck class-14, "HJM: the drift condition"; Shreve II 10.3; Hull 9th Global ch. 32

Q: A caplet pays $\tau(L(T_{i-1})-K)^+$ at $T_i$ on the forward $L(t)=\frac1\tau\bigl(P(t,T_{i-1})/P(t,T_i)-1\bigr)$, where $P(t,T)$ are zero-coupon prices and $\mathbb Q^{T}$ is the measure with numeraire $P(t,T)$. If $dL=\sigma L\,dW$ under the measure where $L$ is a martingale, which price is correct?
- $\tau P(0,T_{i-1})[L_0N(d_1)-KN(d_2)]$ under $\mathbb Q^{T_{i-1}}$, with $d_{1,2}=\frac{\ln(L_0/K)\pm\frac12\sigma^2T_{i-1}}{\sigma\sqrt{T_{i-1}}}$
- $\tau P(0,T_i)[L_0N(d_1)-KN(d_2)]$ under $\mathbb Q^{T_i}$, with $d_{1,2}=\frac{\ln(L_0/K)\pm\frac12\sigma^2T_i}{\sigma\sqrt{T_i}}$, the payment date
- $\tau P(0,T_i)[L_0N(d_1)-KN(d_2)]$ under $\mathbb Q^{T_{i-1}}$, with $d_{1,2}=\frac{\ln(L_0/K)\pm\frac12\sigma^2T_{i-1}}{\sigma\sqrt{T_{i-1}}}$
- $\tau P(0,T_i)[L_0N(d_1)-KN(d_2)]$ under $\mathbb Q^{T_i}$, $d_{1,2}=\frac{\ln(L_0/K)\pm\frac12\sigma^2T_{i-1}}{\sigma\sqrt{T_{i-1}}}$
<!-- YW5zOjM= -->
> $\tau L=P(t,T_{i-1})/P(t,T_i)-1$ is a traded-asset ratio with numeraire $P(t,T_i)$, so $L$ is a $\mathbb Q^{T_i}$-martingale (not a $\mathbb Q^{T_{i-1}}$ one) and $V_0=P(0,T_i)\,\mathbb E^{T_i}[\tau(L(T_{i-1})-K)^+]$. With lognormal $L$ this is a zero-rate Black–Scholes call; the variance accumulates only until the fixing $T_{i-1}$, and discounting is to the payment date $T_i$. Discounting at $T_{i-1}$ and using the payment date in $d_{1,2}$ are the two pitfalls the course names.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Market models (Hull Ch. 29)); Common pitfalls; deck class-14, "Black's caplet formula via the forward measure"; Hull 9th Global ch. 29

## formal-setup

Q: A payer swaption expiring at $T_0$ gives the right to enter a swap paying fixed rate $K$ on dates $T_1<\dots<T_n$ with accruals $\tau_i$; $P(t,T)$ are single-curve discount factors. Which annuity, forward swap rate, payoff and numeraire are correct?
- $A(t)=\sum_i\tau_iP(t,T_i)$, $S(t)=\frac{P(t,T_0)-P(t,T_n)}{A(t)}$, payoff $A(T_0)(S(T_0)-K)^+$ at $T_0$, numeraire $A(t)$
- $A(t)=\sum_i\tau_iP(t,T_i)$, $S(t)=\frac{P(t,T_0)-P(t,T_n)}{A(t)}$, payoff $(S(T_0)-K)^+$ paid at $T_n$, numeraire the bond $P(t,T_n)$
- $A(t)=\sum_iP(t,T_i)$, $S(t)=\frac{P(t,T_0)-P(t,T_n)}{A(t)}$, payoff $A(T_0)(S(T_0)-K)^+$ at $T_0$, numeraire the annuity $A(t)$
- $A(t)=\sum_i\tau_iP(t,T_i)$, $S(t)=\frac{1-P(t,T_n)}{A(t)}$, payoff $A(T_0)(S(T_0)-K)^+$ at $T_0$, numeraire the bank account
<!-- YW5zOjA= -->
> The swap is worth $A(T_0)(S(T_0)-K)$ at expiry, so the claim is $A(T_0)(S(T_0)-K)^+$. $S$ is a traded portfolio $P(t,T_0)-P(t,T_n)$ divided by the traded annuity, hence a martingale under the annuity measure, and $V_0=A(0)\,\mathbb E^A[(S(T_0)-K)^+]$ gives Black's swaption formula. Dropping $\tau_i$ ignores the fixed-leg day count; $1-P(t,T_n)$ holds only for a spot start; a single payment at $T_n$ is not the swap's value.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Market models (Hull Ch. 29)); deck class-14, "Swaptions via the annuity measure"; Hull 9th Global ch. 29; Jarrow ch. 14

Q: A tenor structure $T_0<T_1<\dots<T_M$ has simple forwards $F_i(t)$ for $[T_{i-1},T_i]$ with accruals $\tau_i$, volatilities $\sigma_i(t)$ and Brownian motions $Z_i$ with $d\langle Z_i,Z_j\rangle=\rho_{ij}dt$; $\mathbb Q^{T}$ has numeraire $P(t,T)$. Which specification of the LMM is correct?
- $dF_i=\sigma_i(t)F_i\,dZ_i$ under $\mathbb Q^{T_{i-1}}$, since $F_i$ fixes at $T_{i-1}$; measures linked through $P(t,T_{i-1})/P(t,T_i)=1+\tau_iF_i(t)$
- $dF_i=\sigma_i(t)\,dZ_i$ under $\mathbb Q^{T_i}$, since $F_i$ is a traded-asset ratio; measures linked through $P(t,T_{i-1})/P(t,T_i)=1+\tau_iF_i(t)$
- $dF_i=\sigma_i(t)F_i\,dZ_i$ under $\mathbb Q^{T_i}$, since $F_i$ is a traded-asset ratio; measures linked through $P(t,T_{i-1})/P(t,T_i)=1+\tau_iF_i(t)$
- $dF_i=\sigma_i(t)F_i\,dZ_i$ under $\mathbb Q^{T_i}$, since $F_i$ is a traded-asset ratio; measures linked through $P(t,T_i)/P(t,T_{i-1})=1+\tau_iF_i(t)$
<!-- YW5zOjI= -->
> Each forward is lognormal and driftless under its own payment-date measure $\mathbb Q^{T_i}$, because $1+\tau_iF_i=P(t,T_{i-1})/P(t,T_i)$ is a price ratio with numeraire $P(t,T_i)$. The log-volatility of that ratio, $\tau_i\sigma_iF_i/(1+\tau_iF_i)$, is the Girsanov shift between neighbouring measures. The fixing date is the wrong numeraire; normal dynamics are a different (Bachelier-type) model; the inverted ratio is $1/(1+\tau_iF_i)$.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (LMM (Pelsser Ch. 8; Glasserman 3.7; Jäckel "BGM/J")); deck class-14, "The LIBOR / forward market model (LMM)"; Pelsser ch. 8; Shreve II 10.4

## conditions

Q: In the LMM, forwards $F_i$ on $[T_{i-1},T_i]$ have accruals $\tau_i$, volatilities $\sigma_i$ and correlations $\rho_{ij}$, and the terminal measure $\mathbb Q^{T_M}$ has numeraire $P(t,T_M)$. Which drift of $dF_i/F_i$, for $i<M$, keeps every bond price divided by $P(t,T_M)$ a martingale?
- $+\sigma_i\sum_{j=i+1}^{M}\frac{\rho_{ij}\tau_j\sigma_jF_j}{1+\tau_jF_j}$, positive, because each move toward a later numeraire adds drift
- $-\sigma_i\sum_{j=1}^{i}\frac{\rho_{ij}\tau_j\sigma_jF_j}{1+\tau_jF_j}$, non-positive, summing over the forwards that reset up to $F_i$
- $0$ for every $i$, since each $F_i$ is a ratio of traded assets and so a martingale under any forward measure $\mathbb Q^{T_k}$
- $-\sigma_i\sum_{j=i+1}^{M}\frac{\rho_{ij}\tau_j\sigma_jF_j}{1+\tau_jF_j}$, non-positive, summing over the forwards that come after $F_i$
<!-- YW5zOjM= -->
> $F_i$ is driftless only under $\mathbb Q^{T_i}$. Moving to $\mathbb Q^{T_M}$ chains Girsanov shifts through the ratios $1+\tau_jF_j$ for $j=i+1,\dots,M$, each contributing $-\sigma_i\rho_{ij}\tau_j\sigma_jF_j/(1+\tau_jF_j)$, so terminal-measure drifts are non-positive and $F_M$ alone is driftless. The positive sum over $j\le i$ belongs to the spot measure; a ratio of traded assets is a martingale only under its own numeraire. The course's check: caplets must reprice Black under every measure implemented.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (LMM); Common pitfalls; deck class-14, "The LIBOR / forward market model (LMM)", "Pitfalls"; Glasserman 3.7; Pelsser ch. 8

Q: A Hull–White trinomial tree is built for $x$ with $dx=-ax\,dt+\sigma\,dW$, $\Delta x=\sigma\sqrt{3\Delta t}$ and nodes $x=j\Delta x$, then shifted to $r=x+\alpha_i$ at slice $i$; $Q_{i,j}$ are Arrow–Debreu prices and $P(0,t)$ today's discount factors. Which pair of conditions does the construction impose?
- Branching switches beyond $j_{\max}=\lceil0.184/(a\Delta t)\rceil$ to keep probabilities positive; $\alpha_i$ solves $\sum_jQ_{i,j}e^{-(\alpha_i+j\Delta x)\Delta t}=P(0,t_{i+1})$
- Branching switches beyond $j_{\max}=\lceil0.184/(a\Delta t)\rceil$ to keep probabilities positive; $\alpha_i$ is chosen so that $\mathbb E^{\mathbb Q}[r_{t_i}]$ equals the forward $f(0,t_i)$
- Branching switches beyond $j_{\max}=\lceil0.184\,a\Delta t\rceil$ to keep the tree recombining; $\alpha_i$ solves $\sum_jQ_{i,j}e^{-(\alpha_i+j\Delta x)\Delta t}=P(0,t_{i+1})$
- Branching never switches, since normal branching matches both moments at every node $j$; $\alpha_i$ solves $\sum_jQ_{i,j}e^{-(\alpha_i+j\Delta x)\Delta t}=P(0,t_{i+1})$
<!-- YW5zOjA= -->
> Normal branching has $p_m=\frac23-j^2M^2$ with $M=-a\Delta t$, which turns negative for large $|j|$; switching to inward branching beyond the smallest integer above $0.184/(a\Delta t)$ keeps all probabilities positive. The shift $\alpha_i$ is set by forward induction so the tree reprices $P(0,t_{i+1})$ exactly, which is the no-arbitrage fit to today's curve. Matching $\mathbb E[r]$ to the forward ignores the convexity term; $0.184\,a\Delta t$ inverts the scaling.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Trinomial tree (Pelsser 5.3; Hull Ch. 31)); Common pitfalls; deck class-14, "Hull--White trinomial tree"; Pelsser 5.3; Hull 9th Global ch. 31

## assumptions

Q: A caplet on a forward $L$ with fixing $T_{i-1}$ is priced under its forward measure assuming either $dL=\sigma L\,dW$ (Black) or $dL=\sigma_N\,dW$ (Bachelier). What does the lognormal assumption buy, and what breaks when rates are near zero or negative?
- It buys a closed form and positive forwards; near zero or below, nothing breaks, since Black still prices once the forward is floored at zero
- It buys a closed form and normal increments; near zero or below, Bachelier fails as well, since its density puts no mass below zero
- It buys a closed form and positive forwards; near zero or below, $\ln(L_0/K)$ is undefined or explosive, so normal vols are quoted instead
- It buys model-free prices and positive forwards; near zero or below, the caplet must be priced under $\mathbb Q^{T_{i-1}}$ instead of $\mathbb Q^{T_i}$
<!-- YW5zOjI= -->
> Lognormal $L$ makes the forward-measure expectation a zero-rate Black–Scholes call and keeps $L>0$. That positivity is the problem when rates are low or negative: $\ln(L_0/K)$ is undefined for non-positive arguments and lognormal vols explode near zero, so the market quotes normal (Bachelier) vols, or a shifted lognormal, and the course says which vol a quote is. Bachelier is Gaussian and puts mass below zero; the measure does not change with the vol convention.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Market models (Hull Ch. 29)); deck class-14, "Black's caplet formula via the forward measure", "Pitfalls"; Hull 9th Global ch. 29

Q: In HJM, $df(t,T)=\alpha(t,T)\,dt+\sigma(t,T)\cdot d\tilde W_t$ under $\mathbb Q$. What does the choice $\sigma(t,T)=\sigma e^{-a(T-t)}$ with one Brownian factor buy, and what is given up?
- A general $\sigma(t,T)$ already makes $r$ Markov; the exponential only buys closed-form bonds, and gives up the exact fit to today's curve
- It makes $r$ Markov (Hull–White) with closed-form bonds and bond options; it gives up decorrelation, since all rates are perfectly correlated
- It makes $r$ Markov (Hull–White) with closed-form bonds and bond options; it gives up the exact fit to today's curve, which needs $a=0$
- It makes forwards lognormal (an LMM) with Black caplets; it gives up decorrelation, since all forward rates are then perfectly correlated
<!-- YW5zOjE= -->
> With $\sigma(t,T)=\sigma e^{-a(T-t)}$ the HJM model is Hull–White: the short rate is Markov, bonds are affine and bond options have closed forms, and $a$ sets how fast volatility decays along the curve. With one factor all rates are perfectly correlated, which is what the multi-factor LMM relaxes. A general $\sigma(t,T)$ makes $r$ non-Markov (simulate the curve); Hull–White still fits today's curve exactly through $\theta(t)$ for any $a$; the forwards are Gaussian, not lognormal.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (HJM; Hull–White (Pelsser Ch. 5; Hull Ch. 31)); deck class-14, "HJM: the drift condition", "Hull--White: bonds and bond options"; Henrard App. A (Gaussian HJM); Glasserman 3.6

## formal-results

Q: In Hull–White, $dr=(\theta(t)-ar)\,dt+\sigma\,dW$ under $\mathbb Q$ with $\theta$ fitted to today's discount curve $P(0,\cdot)$. A European call expiring at $T$ with strike $K$ on a zero-coupon bond maturing at $s>T$ is worth $P(0,s)N(h)-KP(0,T)N(h-\sigma_P)$ with $h=\frac1{\sigma_P}\ln\frac{P(0,s)}{KP(0,T)}+\frac{\sigma_P}2$. Which $\sigma_P$, and which reason, are correct?
- $\sigma_P=\frac\sigma a(1-e^{-a(s-T)})\sqrt{\frac{1-e^{-2aT}}{2a}}$, as $\ln P(T,s)$ is affine in the Gaussian $r_T$ with that standard deviation
- $\sigma_P=\frac\sigma a(1-e^{-a(s-T)})\sqrt{T}$, as $\ln P(T,s)$ is affine in the Gaussian $r_T$, whose variance grows like $\sigma^2T$
- $\sigma_P=\frac\sigma a(1-e^{-aT})\sqrt{\frac{1-e^{-2a(s-T)}}{2a}}$, as $\ln P(T,s)$ is affine in the Gaussian $r_T$ with that standard deviation
- $\sigma_P=\frac\sigma a(1-e^{-a(s-T)})\sqrt{\frac{1-e^{-2aT}}{2a}}$, valid only for constant $\theta$, since a fitted $\theta(t)$ makes $r_T$ non-Gaussian
<!-- YW5zOjA= -->
> $P(T,s)=A(T,s)e^{-B(T,s)r_T}$ with $B(T,s)=(1-e^{-a(s-T)})/a$, and $r_T$ is Gaussian with standard deviation $\sigma\sqrt{(1-e^{-2aT})/(2a)}$; their product is $\sigma_P$, and the option is a Black-type formula on a lognormal bond. A deterministic $\theta(t)$ shifts the mean of $r_T$ only, so the fitted model stays Gaussian. $\sqrt T$ ignores mean reversion in the variance of $r_T$; swapping $T$ and $s-T$ mixes the bond's residual life with the option's expiry.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Hull–White (Pelsser Ch. 5; Hull Ch. 31)); deck class-14, "Hull--White: bonds and bond options"; Hull 9th Global ch. 31; Pelsser ch. 5

Q: In one-factor Hull–White, $P(T_0,T_i)=A(T_0,T_i)e^{-B(T_0,T_i)r}$ with $B>0$. A European option expiring at $T_0$ with strike $1$ is written on a coupon bond paying $c_i$ at $T_i$. Which statement of Jamshidian's decomposition, with the hypothesis it needs, is correct?
- It is $\sum_ic_i$ options on $P(T_0,T_i)$, each struck at $P(0,T_i)$; it holds in any multi-factor affine model with every loading $B$ positive
- It is one option on $P(T_0,T_n)$ scaled by $\sum_ic_i$; it needs only that each $P(T_0,T_i)$ is lognormal, which the affine form guarantees
- It is $\sum_ic_i$ options on $P(T_0,T_i)$ struck at $K_i=P(T_0,T_i;r^\ast)$, $r^\ast$ setting the bond to $1$; it holds in any term-structure model
- It is $\sum_ic_i$ options on $P(T_0,T_i)$ struck at $K_i=P(T_0,T_i;r^\ast)$, $r^\ast$ setting the bond to $1$; needs all bonds decreasing in one $r$
<!-- YW5zOjM= -->
> Find $r^\ast$ with $\sum_ic_iP(T_0,T_i;r^\ast)=1$ and set $K_i=P(T_0,T_i;r^\ast)$. Because every bond price is decreasing in the same single factor $r$, the coupon bond exceeds $1$ exactly when each $P(T_0,T_i)$ exceeds $K_i$, so the option on the sum splits into a sum of zero-coupon bond options with closed forms. With several factors the exercise regions no longer coincide; strikes at today's prices or a single bond option ignore that structure. This is how a European swaption is priced in Hull–White.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Hull–White: European swaptions by Jamshidian's decomposition); deck class-14, "Hull--White: bonds and bond options"; Hull 9th Global ch. 31; Pelsser ch. 5

## empirics

Q: A rates-model lab validates a Hull–White tree against today's discount curve, LMM Monte Carlo caplets against Black, the calibration fit to a vol grid, and a Bermudan swaption priced by Longstaff–Schwartz (LSM). Which set of acceptance criteria matches the course?
- Tree zero-coupon prices match $P(0,T)$ to $10^{-4}$; LMM caplets within 2 SE of Black; RMSE in Black vol %; LSM in-sample price as an upper bound
- Tree zero-coupon prices match $P(0,T)$ to $10^{-8}$; LMM caplets exactly equal to Black; RMSE in bp of normal vol; LSM in-sample price as a lower bound
- Tree zero-coupon prices match $P(0,T)$ to $10^{-8}$; LMM caplets within 2 SE of Black; RMSE in bp of normal vol; LSM on fresh paths as a lower bound
- Tree zero-coupon prices match $P(0,T)$ to $10^{-8}$; LMM caplets within 2 SE of Black; RMSE in bp of normal vol; LSM on fresh paths as an upper bound
<!-- YW5zOjI= -->
> The tree is fitted to the curve by construction, so its bond prices must match to $10^{-8}$. LMM caplets reprice Black only up to Monte Carlo error, hence the 2 SE band. Fit is measured in bp of normal vol. An exercise rule fitted by regression and then applied on independent paths is suboptimal, so it gives a lower bound; on the same paths the regression overfits and the price is biased high, so it is no bound at all. The gap to a dual upper bound measures the rule.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Trinomial tree; Bermudan swaptions by LSM); Common pitfalls; deck class-14, "Lab brief", "Calibration"; Glasserman 3.7; Jäckel "Monte Carlo in the BGM/J framework"

Q: A Bermudan swaption is priced in a model with parameters $\boldsymbol\theta$ calibrated so that model vols $\mathbf c(\boldsymbol\theta)$ equal market vols $\boldsymbol\sigma^{\text{mkt}}$; $V$ is the price and a vega bucket is its sensitivity to one market vol node (expiry × tenor). Which calibration and bucket method match the course?
- Calibrate to the caplet strip, where mean reversion is best identified; bump each parameter in $\boldsymbol\theta$ with no recalibration, $\partial V/\partial\boldsymbol\sigma^{\text{mkt}}\approx\frac{\partial V}{\partial\boldsymbol\theta}$ node by node
- Calibrate to the co-terminal swaption strip; bump each market vol with recalibration, $\partial V/\partial\boldsymbol\sigma^{\text{mkt}}=\frac{\partial V}{\partial\boldsymbol\theta}\bigl(\frac{\partial\mathbf c}{\partial\boldsymbol\theta}\bigr)^{-1}$
- Calibrate to the co-terminal swaption strip; bump each market vol with recalibration, $\partial V/\partial\boldsymbol\sigma^{\text{mkt}}=\frac{\partial V}{\partial\boldsymbol\theta}\frac{\partial\mathbf c}{\partial\boldsymbol\theta}$
- Calibrate to the full swaption grid; bump each node in its own quoted convention, $\partial V/\partial\boldsymbol\sigma^{\text{mkt}}=\frac{\partial V}{\partial\boldsymbol\theta}\bigl(\frac{\partial\mathbf c}{\partial\boldsymbol\theta}\bigr)^{-1}$
<!-- YW5zOjE= -->
> A Bermudan's risk sits in the co-terminal swaptions, its hedge instruments, so the model is calibrated to that strip (mean reversion is poorly identified from caps). A bucket must include recalibration, otherwise it measures parameter risk, not quote risk; by the implicit function theorem $d\boldsymbol\theta/d\boldsymbol\sigma^{\text{mkt}}=(\partial\mathbf c/\partial\boldsymbol\theta)^{-1}$, so one adjoint sweep gives all buckets. Omitting the inverse maps the wrong way, and mixing lognormal and normal bumps across nodes is a named pitfall.
> Ref: rules/14_short-rate-hjm-lmm.md, Key concepts (Vega buckets); Common pitfalls; deck class-14, "Calibration", "Vega buckets", "Pitfalls"; Rebonato ch. 19–22
