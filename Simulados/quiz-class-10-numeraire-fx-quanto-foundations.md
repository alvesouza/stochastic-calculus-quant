---
quiz: "Class 10 — Change of numeraire, FX and quantos: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: Let $\tilde{\mathbb P}$ be the domestic risk-neutral measure on $(\Omega,\mathcal F,(\mathcal F_t))$ with discount factor $D(t)=e^{-\int_0^tR(u)\,du}$, and let $N(t)>0$ be a candidate numeraire. Define $\tilde{\mathbb P}^{(N)}$ on $\mathcal F_T$ by $d\tilde{\mathbb P}^{(N)}/d\tilde{\mathbb P}=D(T)N(T)/N(0)$. Which statement is the change-of-numeraire theorem, with the hypothesis that makes it hold?
- For every traded $S$, $S(t)N(t)$ is a $\tilde{\mathbb P}^{(N)}$-martingale; it needs only $N(t)>0$, not that $N$ be the price of a traded asset
- For every traded $S$, $S(t)/N(t)$ is a $\tilde{\mathbb P}^{(N)}$-martingale; it needs only $N(t)>0$, not that $D(t)N(t)$ be a martingale
- For every traded $S$, $S(t)/N(t)$ is a $\tilde{\mathbb P}^{(N)}$-martingale; it needs $N$ traded, so $D(t)N(t)$ is a $\tilde{\mathbb P}$-martingale
- For every traded $S$, $D(t)S(t)/N(t)$ is a $\tilde{\mathbb P}^{(N)}$-martingale; it needs $N$ traded, so $D(t)N(t)$ is a $\tilde{\mathbb P}$-martingale
<!-- YW5zOjI= -->
> The density $Z(t)=D(t)N(t)/N(0)$ must be a positive $\tilde{\mathbb P}$-martingale with $Z(0)=1$ for $\tilde{\mathbb P}^{(N)}$ to be a probability measure; that is exactly the statement that $N$ is a traded price. Bayes' rule then gives $\tilde{\mathbb E}^{(N)}[S(T)/N(T)\mid\mathcal F_t]=\tilde{\mathbb E}[D(T)S(T)\mid\mathcal F_t]/(D(t)N(t))=S(t)/N(t)$. Positivity alone does not make $Z$ a martingale; keeping $D$ in the ratio double-discounts; the product $SN$ is not a relative price.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Numeraire change (Shreve II 9.2)); deck class-10, "Change-of-numeraire theorem"; Shreve II ch. 9 (9.2 numéraire)

Q: Domestic and foreign short rates are constants $r$ and $r_f$; $Q(t)$ is domestic units per foreign unit with $dQ=Q(\mu\,dt+\sigma\,d\tilde W)$ under the domestic risk-neutral measure $\tilde{\mathbb P}$, $D(t)=e^{-rt}$, and $M^f(t)=e^{r_ft}$ is the foreign money market. Which no-arbitrage condition fixes $\mu$, and which forward price follows?
- $D(t)Q(t)M^f(t)$ must be a $\tilde{\mathbb P}$-martingale, so $\mu=r-r_f$ and $F(0,T)=Q_0e^{(r-r_f)T}$
- $D(t)Q(t)$ must be a $\tilde{\mathbb P}$-martingale, as for a plain stock, so $\mu=r$ and $F(0,T)=Q_0e^{rT}$
- $e^{-r_ft}Q(t)$ must be a $\tilde{\mathbb P}$-martingale, as foreign cash, so $\mu=r_f$ and $F(0,T)=Q_0e^{r_fT}$
- $D(t)Q(t)M^f(t)$ must be a $\tilde{\mathbb P}$-martingale, so $\mu=r_f-r$ and $F(0,T)=Q_0e^{(r_f-r)T}$
<!-- YW5zOjA= -->
> The asset a domestic investor can hold is the foreign deposit valued in domestic money, $QM^f$; its discounted price must have zero drift, and the product rule gives drift $-r+\mu+r_f$, so $\mu=r-r_f$. Then $F(0,T)=\tilde{\mathbb E}[Q(T)]=Q_0e^{(r-r_f)T}$, which is covered interest parity. $Q$ alone is not a traded asset (foreign cash earns $r_f$), and the sign-flipped drift is the classic quote-direction error.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Domestic and foreign measures (9.3); Covered interest parity); deck class-10, "FX in continuous time: the drift of the exchange rate"; Shreve II ch. 9 (9.3 foreign and domestic risk-neutral measures)

## formal-setup

Q: In the FX model with constant domestic and foreign rates $r$ and $r_f$, $Q(t)$ domestic units per foreign unit and $M^f(t)=e^{r_ft}$ the foreign money market, which process is the traded domestic asset whose discounted price must be a martingale under the domestic risk-neutral measure?
- $Q(t)$ itself, since one unit of foreign currency is a domestic asset that pays nothing while it is held
- $Q(t)/M^f(t)$, the exchange rate deflated by the foreign money market, since foreign cash is discounted at $r_f$
- $M^f(t)$ in foreign units, since the domestic investor sees the deposit's growth directly in foreign currency
- $Q(t)M^f(t)$, the foreign money market in domestic units, since foreign cash held earns $r_f$ like a dividend
<!-- YW5zOjM= -->
> The primitive the domestic pricing problem needs is a price in domestic units of something that can be held: the foreign deposit, worth $Q(t)M^f(t)$. That is why the exchange rate behaves like a stock with continuous dividend yield $r_f$. Treating $Q$ itself as the traded asset ignores the foreign interest and gives drift $r$; prices in foreign units are not domestic prices at all.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Domestic and foreign measures (9.3)); deck class-10, "FX in continuous time: the drift of the exchange rate"; Shreve II ch. 9 (9.3 foreign and domestic risk-neutral measures)

Q: A foreign stock $S$ (in foreign units, no dividends) has volatility $\sigma_S$; the rate $X$ (domestic per foreign) has volatility $\sigma_X$; their Brownian drivers have correlation $\rho$; rates $r$ (domestic) and $r_f$ (foreign) are constant. Which domestic traded asset pins the drift $\mu_S^{\text{dom}}$ of $S$ under the domestic risk-neutral measure, and what drift results?
- $S(t)$ itself, held by a domestic investor as a domestic asset; so $\mu_S^{\text{dom}}=r$
- $X(t)S(t)$, the stock valued in domestic money; so $\mu_S^{\text{dom}}=r_f-\rho\sigma_S\sigma_X$
- $S(t)/X(t)$, the stock valued in domestic money; so $\mu_S^{\text{dom}}=r_f+\rho\sigma_S\sigma_X$
- $X(t)S(t)$, the stock valued in domestic money; so $\mu_S^{\text{dom}}=r-r_f-\rho\sigma_S\sigma_X$
<!-- YW5zOjE= -->
> The domestic investor holds the stock valued in domestic units, $XS$, which must drift at $r$. Itô's product rule gives drift $\mu_S+(r-r_f)+\rho\sigma_S\sigma_X$, so $\mu_S^{\text{dom}}=r_f-\rho\sigma_S\sigma_X$. $S$ alone is a foreign-currency price, not a domestic asset; dividing by $X$ converts in the wrong direction; the last option forgets that the FX drift $r-r_f$ is already inside the drift of $XS$.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Quanto (Hull Ch. 30; Wystup 1.7.10)); deck class-10, "Quantos: a foreign asset paid in domestic currency"; Hull 9th Global ch. 30 (quanto adjustments)

## conditions

Q: With spot $Q_0$ (domestic per foreign) and constant continuously compounded rates $r$ (domestic) and $r_f$ (foreign), a forward purchase of one foreign unit at $T$ is replicated by borrowing domestic, converting and depositing foreign. Which position and no-arbitrage forward are correct?
- Borrow $Q_0$ domestic, buy one foreign unit and deposit it at $r_f$ until $T$; zero cost at $0$ forces $F(0,T)=Q_0e^{(r+r_f)T}$
- Borrow $Q_0e^{-rT}$ domestic, buy $e^{-rT}$ foreign units, deposit at $r_f$; zero cost at $0$ forces $F(0,T)=Q_0e^{(r_f-r)T}$
- Borrow $Q_0e^{-r_fT}$ domestic, buy $e^{-r_fT}$ foreign units, deposit at $r$; zero cost at $0$ forces $F(0,T)=Q_0e^{rT}$
- Borrow $Q_0e^{-r_fT}$ domestic, buy $e^{-r_fT}$ foreign units, deposit at $r_f$; zero cost at $0$ forces $F(0,T)=Q_0e^{(r-r_f)T}$
<!-- YW5zOjM= -->
> The foreign deposit must grow to exactly one unit at $T$, so it starts at $e^{-r_fT}$ units, costing $Q_0e^{-r_fT}$ domestic, which is borrowed at $r$ and repaid as $Q_0e^{(r-r_f)T}$. A zero-cost portfolio delivering one foreign unit for that amount must match the forward, else there is arbitrage. Borrowing $Q_0$ overshoots the foreign leg; foreign cash earns $r_f$, not $r$.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Covered interest parity); deck class-10, "Covered interest parity (CIP)"; Hull 9th Global 5.10 (currency forwards)

Q: Under $\tilde{\mathbb P}$ with Brownian motion $\tilde W$, a traded price $S$ and a traded numeraire $N>0$ satisfy $d(DS)=DS\,\sigma\cdot d\tilde W$ and $d(DN)=DN\,\nu\cdot d\tilde W$, with $D$ the discount factor. Which Brownian motion $\tilde W^{(N)}$ under $\tilde{\mathbb P}^{(N)}$, and which dynamics of $S/N$, meet the martingale condition for relative prices?
- $\tilde W^{(N)}=\tilde W+\int_0^t\nu\,du$; $d(S/N)=(S/N)(\sigma+\nu)\cdot d\tilde W^{(N)}$
- $\tilde W^{(N)}=\tilde W-\int_0^t\sigma\,du$; $d(S/N)=(S/N)(\sigma-\nu)\cdot d\tilde W^{(N)}$
- $\tilde W^{(N)}=\tilde W-\int_0^t\nu\,du$; $d(S/N)=(S/N)(\sigma-\nu)\cdot d\tilde W^{(N)}$
- $\tilde W^{(N)}=\tilde W-\int_0^t\nu\,du$; $d(S/N)=(S/N)\,\sigma\cdot d\tilde W^{(N)}$
<!-- YW5zOjI= -->
> The density is the stochastic exponential of $\int\nu\cdot d\tilde W$, so Girsanov shifts the Brownian motion by the numeraire's volatility $\nu$, not the asset's. Itô's quotient rule then gives a driftless relative price with volatility $\sigma-\nu$: relative volatility equals asset volatility minus numeraire volatility. Keeping $\sigma$ alone forgets that dividing by $N$ removes its volatility; the plus signs reverse the Girsanov shift.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Numeraire change (Shreve II 9.2)); deck class-10, "Which Brownian motion? Volatility of the numeraire"; Shreve II ch. 9 (9.2 numéraire)

## assumptions

Q: Let $S$ be a traded non-dividend asset, $B(t,T)$ the zero-coupon bond maturing at $T$, $\tilde{\mathbb P}$ the risk-neutral and $\tilde{\mathbb P}^T$ the $T$-forward measure, with forward price $F_S(0,T)=S_0/B(0,T)$. What does the assumption of deterministic interest rates buy, and what breaks without it?
- Deterministic rates make $\tilde{\mathbb P}^T=\tilde{\mathbb P}$, so futures $\tilde{\mathbb E}[S_T]$ equals the forward; with random rates correlated with $S$ the two differ by a convexity term
- Deterministic rates give the forward as $e^{-rT}\tilde{\mathbb E}[S_T]$; with random rates the forward is still $\tilde{\mathbb E}[S_T]$, since the futures price is a $\tilde{\mathbb P}^T$-martingale too
- Deterministic rates make $S_t/B(t,T)$ a $\tilde{\mathbb P}$-martingale; with random rates neither the forward nor the futures price can be written as an expectation under any measure
- Deterministic rates are needed for $F_S(0,T)=S_0/B(0,T)$ itself; with random rates the forward becomes $S_0e^{\int_0^Tr}$ and then coincides with the futures price $\tilde{\mathbb E}[S_T]$
<!-- YW5zOjA= -->
> The density of $\tilde{\mathbb P}^T$ is $D(T)/B(0,T)$, identically one when rates are deterministic, so the two measures coincide and the futures price ($\tilde{\mathbb P}$-martingale) equals the forward ($\tilde{\mathbb P}^T$-martingale). With stochastic rates correlated with $S$, the measures differ and so do the two prices: a convexity adjustment. The forward formula $S_0/B(0,T)$ is static replication and holds regardless; the futures price is a $\tilde{\mathbb P}$-martingale, not a $\tilde{\mathbb P}^T$ one.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts ($T$-forward measure (9.4)); deck class-10, "The $T$-forward measure"; Shreve II ch. 9 (9.4 forward measures); Hull 9th Global ch. 30

Q: The quanto forward $F^{\mathcal Q}=F_Se^{-\rho\sigma_S\sigma_XT}$ assumes constant rates and volatilities, $X$ quoted as domestic per foreign with volatility $\sigma_X$, and $\rho$ the correlation between the foreign asset $S$ (volatility $\sigma_S$, forward $F_S$) and $X$. If $\rho'$ is instead the correlation measured against the reciprocal quote $1/X$, which statement is correct?
- $\rho'=\rho$ because correlation does not change when a quote is inverted, so $F^{\mathcal Q}=F_Se^{-\rho'\sigma_S\sigma_XT}$
- $\rho'=-\rho$ while $1/X$ keeps volatility $\sigma_X$, so $F^{\mathcal Q}=F_Se^{+\rho'\sigma_S\sigma_XT}$
- $\rho'=-\rho$ and $1/X$ has volatility $1/\sigma_X$, so $F^{\mathcal Q}=F_Se^{+\rho'\sigma_ST/\sigma_X}$
- $\rho'=-\rho$ while $1/X$ keeps volatility $\sigma_X$, so $F^{\mathcal Q}=F_Se^{-\rho'\sigma_S\sigma_XT}$
<!-- YW5zOjE= -->
> By Itô, $d\ln(1/X)=-d\ln X$, so the reciprocal has the same volatility $\sigma_X$ and a Brownian driver of opposite sign: the measured correlation flips, $\rho'=-\rho$. The adjustment $-\rho\sigma_S\sigma_X$ was derived for the domestic-per-foreign quote, so written in $\rho'$ it becomes $+\rho'\sigma_S\sigma_X$. Plugging $\rho'$ into the original formula is the sign error the course warns about.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Quanto); Common pitfalls; deck class-10, "Pitfalls"; Wystup 1.7.10 (Quanto Options)

## formal-results

Q: With constant $r$ (domestic), $r_f$ (foreign) and $\sigma$, $Q$ is domestic per foreign with forward $F=\tilde{\mathbb E}[Q(T)]$ under the domestic risk-neutral measure $\tilde{\mathbb P}$, and $\tilde{\mathbb P}^f$ is the foreign risk-neutral measure. Which statement resolves Siegel's paradox correctly?
- $\tilde{\mathbb E}[1/Q(T)]=e^{\sigma^2T}/F$ by Jensen, while $\tilde{\mathbb E}^f[1/Q(T)]=1/F$; each forward is unbiased under its own measure
- $\tilde{\mathbb E}[1/Q(T)]=1/F$ as well, since CIP holds in both directions; the apparent gap comes only from the day-count difference between the legs
- $\tilde{\mathbb E}[1/Q(T)]=e^{-\sigma^2T}/F$ by Jensen, so the foreign forward is biased upward and the reciprocal rate admits arbitrage
- $\tilde{\mathbb E}^f[1/Q(T)]=e^{\sigma^2T}/F$, while $\tilde{\mathbb E}[1/Q(T)]=1/F$; the domestic measure prices both currencies' forwards
<!-- YW5zOjA= -->
> $1/x$ is convex, so under $\tilde{\mathbb P}$ the expectation of $1/Q(T)$ exceeds $1/F$; for the lognormal it is $e^{\sigma^2T}/F$. Under $\tilde{\mathbb P}^f$, whose numeraire is the foreign money market, $1/Q$ drifts at $r_f-r$ and $1/F$ is unbiased. There is no arbitrage: the two expectations are under different measures, each tied to its own numeraire. The inequality goes up, not down.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Domestic and foreign measures (9.3); Siegel); deck class-10, "Domestic and foreign measures; Siegel's paradox"; Shreve II ch. 9 (9.3 foreign and domestic risk-neutral measures)

Q: Under constant $r$ (domestic), $r_f$ (foreign) and $\sigma$, with $Q$ (domestic per foreign) lognormal, spot $Q_0$, strike $K$, $\tilde{\mathbb P}$ the domestic and $\tilde{\mathbb P}^f$ the foreign risk-neutral measure, which statement of the Garman–Kohlhagen call price is complete and correct?
- $C=Q_0e^{-rT}N(d_1)-Ke^{-r_fT}N(d_2)$, with $N(d_2)=\tilde{\mathbb P}(Q_T>K)$ and $N(d_1)=\tilde{\mathbb P}^f(Q_T>K)$
- $C=Q_0e^{-r_fT}N(d_1)-Ke^{-rT}N(d_2)$, with $N(d_1)=\tilde{\mathbb P}(Q_T>K)$ and $N(d_2)=\tilde{\mathbb P}^f(Q_T>K)$
- $C=Q_0e^{-r_fT}N(d_1)-Ke^{-rT}N(d_2)$, with $N(d_2)=\tilde{\mathbb P}(Q_T>K)$ and $N(d_1)=\tilde{\mathbb P}^T(Q_T>K)$
- $C=Q_0e^{-r_fT}N(d_1)-Ke^{-rT}N(d_2)$, with $N(d_2)=\tilde{\mathbb P}(Q_T>K)$ and $N(d_1)=\tilde{\mathbb P}^f(Q_T>K)$
<!-- YW5zOjM= -->
> The strike leg is paid in domestic cash, so it is discounted at $r$ and weighted by the domestic exercise probability $N(d_2)$. The asset leg $e^{-rT}\tilde{\mathbb E}[Q_T\mathbf 1_{Q_T>K}]$ is priced by switching to the numeraire $QM^f$, which gives $Q_0e^{-r_fT}\tilde{\mathbb P}^f(Q_T>K)=Q_0e^{-r_fT}N(d_1)$. Swapping the discount rates or the measures breaks the derivation; with constant rates the $T$-forward measure equals $\tilde{\mathbb P}$, so it would give $N(d_2)$ twice.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Garman–Kohlhagen); deck class-10, "Garman--Kohlhagen: derivation"; Shreve II ch. 9 (9.3); Hull 9th Global 17.2

## empirics

Q: The onshore USD rate in Brazil (cupom cambial $c$, linear ACT/360 over $dc$ calendar days) is estimated from the reference spot $S$ (PTAX, BRL per USD), the DOL futures price $F$ and the DI1 Pré rate $r_{\text{pre}}$ (BUS/252 compounded over $du$ business days). Which estimator follows from onshore covered interest parity?
- $c=\bigl(\tfrac{F}{S}(1+r_{\text{pre}})^{du/252}-1\bigr)\tfrac{360}{dc}$
- $c=\bigl(\tfrac{S}{F}(1+r_{\text{pre}})^{dc/360}-1\bigr)\tfrac{252}{du}$
- $c=\bigl(\tfrac{S}{F}(1+r_{\text{pre}})^{du/252}-1\bigr)\tfrac{360}{dc}$
- $c=\bigl(\tfrac{S}{F}(1+r_{\text{pre}}\tfrac{du}{252})-1\bigr)\tfrac{360}{dc}$
<!-- YW5zOjI= -->
> No arbitrage between investing one real in the Pré curve and converting to dollars, earning the cupom and selling forward gives $1+c\,dc/360=(S/F)(1+r_{\text{pre}})^{du/252}$; each leg keeps its own convention. Inverting $S/F$ flips the direction of the conversion; swapping the day counts or compounding the Pré rate linearly mixes conventions and creates a fake spread of many basis points.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Brazil: the cupom cambial (CB Ch. 5–6; B3 Curves Manual)); deck class-10, "The Brazilian cupom cambial: definition"; Carreira–Brostowicz ch. 6

Q: An implied foreign rate is measured from a market forward $F_{\text{mkt}}$ via $1+r_f^{\text{impl}}\tau=\frac{Q_0}{F_{\text{mkt}}}(1+r\tau)$, with $Q_0$ spot, $r$ the domestic rate and $\tau$ the accrual fraction, and the basis is $b=r_f^{\text{impl}}-r_f^{\text{OIS}}$ with $r_f^{\text{OIS}}$ the foreign OIS rate. Which reading of a measured $b\neq0$, and which threat to the measurement, are correct?
- $b\neq0$ is a riskless profit a trader can lock in; the threat is stale spot data, so PTAX should be used as an exact tradable spot
- $b\neq0$ prices funding, balance-sheet and convertibility risk, not free money; the threat is mixing day counts across the legs
- $b\neq0$ means the OIS curves are mis-estimated and must be refitted until $b=0$; the threat is the BUS/252 count in the BRL leg
- $b\neq0$ is the Siegel convexity term $e^{\sigma^2T}$; the threat is ignoring FX volatility, so $b$ should be rescaled by $\sigma^2T$
<!-- YW5zOjE= -->
> Since 2008 forwards deviate from CIP computed with OIS rates because of balance-sheet costs, dollar-funding demand, counterparty and convertibility risk; the basis is a price of those, not an arbitrage. The measurement threat is conventions: ACT/360 money market, BUS/252 compounded Pré and linear-360 cupom must each be used on its own leg. PTAX is a fixing, not a tradable spot at an instant; Siegel's term is a measure effect, not a rate spread.
> Ref: rules/10_numeraire-fx-quanto.md, Key concepts (Covered interest parity, cross-currency basis); Common pitfalls; deck class-10, "Cross-currency basis: when CIP fails"; Carreira–Brostowicz ch. 6
