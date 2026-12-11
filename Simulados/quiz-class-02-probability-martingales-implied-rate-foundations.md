---
quiz: "Class 02 — Probability, Martingales and the Implied Rate: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: On a probability space $(\Omega,\mathcal F,\mathbb P)$, let $X$ be integrable and $\mathcal G\subseteq\mathcal F$ a sub-$\sigma$-algebra. How is $\mathbb E[X\mid\mathcal G]$ defined?
- As the number $\mathbb E[X\mathbb 1_A]/\mathbb P(A)$, computed for the event $A\in\mathcal G$ that has occurred
- As any $\mathcal G$-measurable random variable $Y$ with $\mathbb E[Y]=\mathbb E[X]$, the case $A=\Omega$ of averaging
- As any $\mathcal G$-measurable random variable $Y$ with $\int_AY\,d\mathbb P=\int_AX\,d\mathbb P$ for all $A\in\mathcal G$
- As any $\mathcal F$-measurable random variable $Y$ with $\int_AY\,d\mathbb P=\int_AX\,d\mathbb P$ for all $A\in\mathcal F$
<!-- YW5zOjI= -->
> Two conditions: $\mathcal G$-measurability (the estimate uses only the information in $\mathcal G$) and partial averaging on every $A\in\mathcal G$. Averaging over $\Omega$ alone does not pin $Y$ down; requiring it on all of $\mathcal F$ returns $X$ itself; and the conditional expectation is a random variable, not one number.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Conditional expectation); Shreve II (S-II) ch. 2, Definition 2.3.1

Q: In the $N$-period binomial model with factors $u,d$, rate $r$ and risk-neutral probabilities $\tilde p,\tilde q$, which pricing condition makes discounted self-financing wealth $X_n/(1+r)^n$ a $\tilde{\mathbb P}$-martingale?
- $\tilde{\mathbb E}_n[S_{n+1}]=(1+r)S_n$, i.e. $\tilde pu+\tilde qd=1+r$; then it holds for any adapted $\Delta_n$
- $\mathbb E_n[S_{n+1}]=(1+r)S_n$ under the real $\mathbb P$; then it holds only for the replicating $\Delta_n$
- $\tilde{\mathbb E}_n[S_{n+1}]=S_n$, i.e. $\tilde pu+\tilde qd=1$; then it holds for every adapted $\Delta_n$
- $\tilde{\mathbb E}_n[S_{n+1}]=(1+r)S_n$, i.e. $\tilde pu+\tilde qd=1+r$; then it holds only for $\Delta_n\ge0$
<!-- YW5zOjA= -->
> The martingale condition is on the discounted stock: $\tilde pu+\tilde qd=1+r$. Discounted self-financing wealth is then a martingale whatever the adapted $\Delta_n$ (long or short), so no strategy turns zero into a sure profit. The real drift plays no role; dropping the $1+r$ makes the undiscounted price a martingale, which is wrong when $r\neq0$.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (State prices, Martingales); Shreve I (S-I) ch. 2, 2.4

## formal-setup

Q: On coin-toss space $\Omega=\{H,T\}^3$, let $\mathcal F_n$ be the sets determined by the first $n$ tosses, $A_H=\{\omega_1=H\}$, $A_T=\{\omega_1=T\}$, and $S_n$ the binomial stock price. Which statement is correct?
- $\mathcal F_1$ contains all eight singletons $\{\omega\}$, and $S_3$ is $\mathcal F_2$-measurable since the tree recombines
- $\mathcal F_1=\{\emptyset,\Omega\}$, and $S_3$ is $\mathcal F_2$-measurable since $S_3=uS_2$ or $dS_2$
- $\mathcal F_1=\{\emptyset,\Omega,A_H,A_T\}$, and $S_3$ is $\mathcal F_2$-measurable since it depends on $S_2$
- $\mathcal F_1=\{\emptyset,\Omega,A_H,A_T\}$, and $S_3$ is not $\mathcal F_2$-measurable since it depends on $\omega_3$
<!-- YW5zOjM= -->
> A filtration encodes information over time: after one toss you can say whether $\omega_1=H$, nothing finer. $S_3$ needs $\omega_3$, which is not known at time 2, so it is not $\mathcal F_2$-measurable; recombination reduces the number of nodes, not the information needed. $\mathcal F_0=\{\emptyset,\Omega\}$, not $\mathcal F_1$.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Probability space and information); Shreve I (S-I) ch. 2, 2.1

Q: Let $Z\ge0$ with $\mathbb E Z=1$ under $\mathbb P$, and define $\tilde{\mathbb P}(A)=\mathbb E[Z\mathbb 1_A]$. Which statement is correct?
- $\tilde{\mathbb E}X=\mathbb E[X/Z]$, and $\tilde{\mathbb P}\sim\mathbb P$ (same null sets) holds whenever $Z\ge0$ a.s.
- $\tilde{\mathbb E}X=\mathbb E[XZ]$, and $\tilde{\mathbb P}\sim\mathbb P$ needs $Z>0$ a.s., and then $\mathbb EY=\tilde{\mathbb E}[Y/Z]$
- $\tilde{\mathbb E}X=\mathbb E[X]\,\mathbb E[Z]$, and $\tilde{\mathbb P}\sim\mathbb P$ requires $Z>0$ a.s., in which case $Z=1$ a.s. as well
- $\tilde{\mathbb E}X=\mathbb E[XZ]$, and $\tilde{\mathbb P}\sim\mathbb P$ holds whenever $Z\ge0$ a.s., with $\mathbb EY=\tilde{\mathbb E}[YZ]$
<!-- YW5zOjE= -->
> $Z=d\tilde{\mathbb P}/d\mathbb P$ reweights outcomes: $\tilde{\mathbb E}X=\mathbb E[XZ]$. If $Z=0$ on a set of positive $\mathbb P$-probability, that set is $\tilde{\mathbb P}$-null and the measures are not equivalent; only with $Z>0$ can one go back via $1/Z$. Factoring $\mathbb E[XZ]$ into $\mathbb E X\,\mathbb E Z$ assumes independence.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Change of measure); Shreve II (S-II) ch. 1, Theorem 1.6.1

## conditions

Q: On a finite $\Omega$ with $\mathbb P(\omega)>0$, let $Z=\tilde{\mathbb P}/\mathbb P$ and $Z_n=\mathbb E_n[Z]$. For an $\mathcal F_m$-measurable $Y$ and $n\le m$, which identity converts a $\tilde{\mathbb P}$-conditional expectation into a $\mathbb P$-one?
- $\tilde{\mathbb E}_n[Y]=\mathbb E_n[ZY]$
- $\tilde{\mathbb E}_n[Y]=Z_n\,\mathbb E_n[Z_mY]$
- $\tilde{\mathbb E}_n[Y]=\mathbb E_n[Z_mY]/Z_m$
- $\tilde{\mathbb E}_n[Y]=\mathbb E_n[Z_mY]/Z_n$
<!-- YW5zOjM= -->
> The Radon–Nikodým process must be normalised by its value at the conditioning date: $\tilde{\mathbb E}_n[Y]=\frac{1}{Z_n}\mathbb E_n[Z_mY]$. Without dividing by $Z_n$ the result is not a conditional expectation (it does not integrate to the right value on $\mathcal F_n$ sets); $Z_m$ is not $\mathcal F_n$-measurable, so it cannot sit outside $\mathbb E_n$.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Change of measure); Shreve I (S-I) ch. 3, Lemma 3.2.6

Q: European call $C$ and put $P$ on an index with dividend yield $q$, same strike $K$ and expiry $T$; spot $S_0$, forward $F=F(0,T)$ and discount factor $D(T)$. Which no-arbitrage relation must hold?
- $C-P=S_0-D(T)K$
- $C-P=D(T)F-K$
- $C-P=D(T)(F-K)$
- $C-P=F-D(T)K$
<!-- YW5zOjI= -->
> Long call minus put pays $S_T-K$, a forward at $K$, worth $D(T)(F-K)$ today. $S_0-D(T)K$ is right only without dividends (with yield $q$ it is $S_0e^{-qT}-D(T)K$); the other two discount only one leg of the forward.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Put–call parity); Hull (HU) ch. 11, 11.4

## assumptions

Q: Put–call parity $C-P=D(T)(F-K)$ is called model-free. What does its derivation actually assume?
- European exercise at a common $(K,T)$, static replication and no arbitrage; no dynamics for $S$
- A lognormal $S_T$ with constant $\sigma$, so that $C$ and $P$ both follow Black–Scholes at the same $(K,T)$
- Constant $r$ and no dividends, so that $F=S_0e^{rT}$ is known and the forward can be replicated
- European exercise and complete markets, so that a unique $\tilde{\mathbb P}$ prices both $C$ and $P$
<!-- YW5zOjA= -->
> Parity follows from the payoff identity $(S_T-K)^+-(K-S_T)^+=S_T-K$ and static replication: no model for $S$, no unique measure, no dividend model (dividends sit inside $F$). What it does need is European exercise: with early exercise the identity at $T$ no longer pins down today's prices.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Put–call parity); Hull (HU) ch. 11, 11.4

Q: An implied discount factor is estimated from put–call parity across strikes. What breaks if American options (e.g. on SPY) are used instead of European ones (e.g. SPX)?
- Nothing, since early exercise of a call is never optimal, so $C^{Am}-P^{Am}=D(T)(F-K)$ still holds exactly
- Parity holds only as inequalities, so the early-exercise premium in $C-P$ biases $\hat D(T)$ and $\hat r_T$
- Parity holds exactly but with $S_0$ in place of $F$, so $\hat D(T)$ is unbiased while $\hat F$ loses its meaning
- Parity fails only for deep in-the-money strikes, so trimming them leaves $\hat D(T)$ and $\hat r_T$ unbiased
<!-- YW5zOjE= -->
> Equality needs European exercise. American calls and puts satisfy only bounds on $C-P$, and the put's early-exercise premium (present at every strike, larger in the money) contaminates the regression, so the slope is no longer $D(T)$. The call argument fails too on a dividend payer such as SPY.
> Ref: rules/02_probability-martingales-implied-rate.md, Common pitfalls; Hull (HU) ch. 11, 11.4

## formal-results

Q: Which statement of the fundamental theorems of asset pricing on a finite $\Omega$, for a chosen numeraire, is correct?
- No arbitrage iff an equivalent martingale measure exists; the market is complete iff that measure is unique
- No arbitrage iff a unique equivalent martingale measure exists; completeness iff some measure makes prices martingales
- No arbitrage iff a martingale measure exists, equivalent or not; the market is complete iff that measure is unique
- No arbitrage iff discounted prices are martingales under $\mathbb P$; completeness iff $\mathbb P$ is the only such measure
<!-- YW5zOjA= -->
> First theorem: existence of an equivalent martingale measure. Second: uniqueness. Equivalence matters: a measure that ignores a state $\mathbb P$ charges can miss an arbitrage paying in that state. Uniqueness is completeness, not no-arbitrage; and the real measure need not be a martingale measure at all.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (First fundamental theorem); Haugh, "Martingale Pricing Theory in Discrete-Time and Discrete-Space Models"

Q: For $X\in L^2(\mathcal F)$ and a sub-$\sigma$-algebra $\mathcal G$, which statement of the projection characterisation of $\mathbb E[X\mid\mathcal G]$ is correct and complete?
- It minimises $\mathbb E(X-Y)^2$ over constant $Y\in\mathbb R$, with $\mathbb E[X-\mathbb E[X\mid\mathcal G]]=0$ as its first-order condition; so $\operatorname{Var}X=\operatorname{Var}\mathbb E[X\mid\mathcal G]$
- It minimises $\mathbb E(X-Y)^2$ over $Y\in L^2(\mathcal G)$, and is orthogonal to its own error term; so $\operatorname{Var}X=\operatorname{Var}\mathbb E[X\mid\mathcal G]-\mathbb E\operatorname{Var}(X\mid\mathcal G)$
- It minimises $\mathbb E|X-Y|$ over all $Y\in L^1(\mathcal G)$, with $\mathbb E[(X-\mathbb E[X\mid\mathcal G])Y]=0$ for each such $Y$; so $\operatorname{Var}X\ge\operatorname{Var}\mathbb E[X\mid\mathcal G]$
- It minimises $\mathbb E(X-Y)^2$ over $Y\in L^2(\mathcal G)$, its error orthogonal to $L^2(\mathcal G)$; so $\operatorname{Var}X=\mathbb E\operatorname{Var}(X\mid\mathcal G)+\operatorname{Var}\mathbb E[X\mid\mathcal G]$
<!-- YW5zOjM= -->
> $L^2(\mathcal G)$ is a closed subspace, and the conditional expectation is the orthogonal projection onto it: the error is orthogonal to every $\mathcal G$-measurable square-integrable $Y$ (taking $Y=\mathbb 1_A$ gives partial averaging). The variance decomposition adds the two pieces. Minimising over constants gives $\mathbb EX$; the absolute-error criterion gives a conditional median.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Conditional expectation); Arguin (AR) ch. 4, 4.2

## empirics

Q: For one expiry $T$, mid prices give $y_i=C(K_i)-P(K_i)$, regressed by weighted least squares as $y_i=a-bK_i+\varepsilon_i$. Which set of estimators is correct?
- $\hat D=\hat a/\hat b$, $\hat F=\hat b$, $\hat r_T=-\ln(\hat a/\hat b)/T$, and $\operatorname{se}(\hat r_T)\approx\operatorname{se}(\hat b)/T$
- $\hat D=\hat b$, $\hat F=\hat a/\hat b$, $\hat r_T=-\ln\hat b/T$, and $\operatorname{se}(\hat r_T)\approx\operatorname{se}(\hat b)/(T\hat b)$
- $\hat D=\hat b$, $\hat F=\hat a$, $\hat r_T=-\ln\hat a/T$, and $\operatorname{se}(\hat r_T)\approx\operatorname{se}(\hat a)/(T\hat a)$
- $\hat D=\hat b$, $\hat F=\hat a\hat b$, $\hat r_T=\ln\hat b/T$, and $\operatorname{se}(\hat r_T)\approx\hat b\,\operatorname{se}(\hat b)/T$
<!-- YW5zOjE= -->
> Matching $y=D(T)F-D(T)K$ gives slope $b=D(T)$ and intercept $a=D(T)F$, so $\hat F=\hat a/\hat b$ and $\hat r_T=-\ln\hat b/T$ (continuous compounding). The delta method with $\partial r/\partial b=-1/(Tb)$ gives the standard error. The intercept is $DF$, not $F$; $\ln\hat b/T$ has the wrong sign for $\hat b<1$.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Put–call parity regression); Hull (HU) ch. 11, 11.4

Q: Box-spread rates $r^{\text{box}}_T=-\frac1T\ln\frac{B}{K_2-K_1}$ are compared with T-bill and compounded SOFR rates of the same maturity. Which procedure and reading are correct?
- Compare the quoted numbers directly in bp; a positive box–T-bill spread is an arbitrage, so any gap reveals stale quotes
- Average $r^{\text{box}}_T$ over all strike pairs as independent draws, so its standard error shrinks like $1/\sqrt{\#\text{pairs}}$
- Map each rate to a discount factor, convert to one basis, then take bp spreads; a gap reflects funding, margin and tax
- Convert SOFR and T-bills to continuous compounding but keep the box rate simple, since $B$ is a price of a payoff $K_2-K_1$
<!-- YW5zOjI= -->
> Rates quoted on different bases (continuous ACT/365, SOFR ACT/360 simple, T-bill discount yield) must be mapped to discount factors and one convention before spreads mean anything. A box is secured borrowing at the clearing house, so a spread is not an arbitrage; and all strike pairs share the same quotes, so they are highly correlated, not independent observations.
> Ref: rules/02_probability-martingales-implied-rate.md, Key concepts (Box spread) and Common pitfalls; Hull (HU) ch. 12, 12.3
