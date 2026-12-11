---
quiz: "Class 12 — Yield-curve construction and the risk-free rate: derivations"
tags:
  ois: "Discount factors, compounding, OIS and CDI"
  curve: "Bootstrapping, interpolation and multi-curve"
  risk: "DV01, key-rate deltas and the Jacobian"
---

## ois

Q: An OIS floating leg over $[T_s,T_e]$ pays at $T_e$ the amount $\prod_k(1+r_k\delta_k)-1$ per unit notional, where $r_k$ are daily overnight fixings and $\delta_k$ day fractions. In a single-curve world with discount factors $P(0,T)$, what is its value today?
- $P(0,T_e)-P(0,T_s)$
- $1-P(0,T_e)$
- $P(0,T_e)\sum_kr_k\delta_k$
- $P(0,T_s)-P(0,T_e)$
<!-- YW5zOjM= -->
> Invest 1 at $T_s$ and roll it overnight: at $T_e$ you hold $\prod_k(1+r_k\delta_k)$, a self-financing strategy worth 1 at $T_s$, hence $P(0,T_s)$ today. Subtract the 1 paid at $T_e$, worth $P(0,T_e)$. The answer $1-P(0,T_e)$ is right only for a spot-starting leg ($T_s=0$); the reversed difference has the wrong sign; the sum of simple accruals ignores compounding and the randomness of future fixings.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Compounded overnight rate); deck class-12, "OIS: compounded overnight leg and telescoping"; Hull 9th Global ch. 9 (9.2 the OIS rate, 9.3 OIS discounting)
> Similar: rules/12_yield-curve-risk-free.md, Self-check question 2

Q: A forward-starting OIS runs from $T_0$ to $T_n$ with fixed-leg accruals $\tau_i$ paid at $T_1,\dots,T_n$ and discount factors $P(0,T)$ from a single curve. Which fixed rate $S$ gives it zero value?
- $S=\frac{1-P(0,T_n)}{\sum_i\tau_iP(0,T_i)}$
- $S=\frac{P(0,T_0)-P(0,T_n)}{\sum_i\tau_iP(0,T_i)}$
- $S=\frac{P(0,T_0)-P(0,T_n)}{\sum_iP(0,T_i)}$
- $S=\frac{P(0,T_0)-P(0,T_n)}{\tau_nP(0,T_n)}$
<!-- YW5zOjE= -->
> The compounded floating leg telescopes to $P(0,T_0)-P(0,T_n)$, and the fixed leg is worth $S\sum_i\tau_iP(0,T_i)$ (the annuity); equating gives the formula. $1-P(0,T_n)$ is the spot-start special case $T_0=0$. Dropping $\tau_i$ treats every period as one year; the last option discounts the whole fixed leg as a single final payment.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Compounded overnight rate); Henrard ch. 6 (More Instruments: OIS, compounded coupons)

Q: Between two pillars $t_1<t_2$ the curve is interpolated linearly in $\ln P(0,t)$. Using $f(t)=-\partial_t\ln P(0,t)$, what is the instantaneous forward on $(t_1,t_2)$?
- $f(t)=\frac{\ln P(t_1)-\ln P(t_2)}{t_2-t_1}$, constant on $(t_1,t_2)$
- $f(t)=\frac{\ln P(t_2)-\ln P(t_1)}{t_2-t_1}$, constant on $(t_1,t_2)$
- $f(t)=\frac{1}{t_2-t_1}\Big(\frac{P(t_1)}{P(t_2)}-1\Big)$, constant on $(t_1,t_2)$
- $f(t)=\frac{\ln P(t_1)-\ln P(t_2)}{t_2-t_1}\cdot\frac{t}{t_2}$, linear on $(t_1,t_2)$
<!-- YW5zOjA= -->
> If $\ln P$ is linear in $t$, its derivative is the constant slope $(\ln P(t_2)-\ln P(t_1))/(t_2-t_1)$, and $f$ is minus that: piecewise-flat forwards, positive when discount factors fall. The sign-flipped option forgets the minus in $f=-\partial_t\ln P$. The simple-compounded forward $F(t_1,t_2)$ is a different object; it equals the flat instantaneous forward only to first order.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Interpolation (Henrard ch. 4)); Henrard ch. 4 (Interpolation)
> Similar: rules/12_yield-curve-risk-free.md, Self-check question 1

Q: DI1 vertices at $du_1<du_2$ business days have discount factors $P(du)=(1+r)^{-du/252}$. B3's flat-forward-252 rule keeps the daily forward constant per business day between vertices. Which interpolation gives $P(du)$ for $du_1<du<du_2$?
- $P(du)=P(du_1)+\frac{du-du_1}{du_2-du_1}\big(P(du_2)-P(du_1)\big)$
- $P(du)=P(du_1)\left(\frac{P(du_2)}{P(du_1)}\right)^{\frac{du_2-du}{du_2-du_1}}$
- $P(du)=P(du_1)\left(\frac{P(du_2)}{P(du_1)}\right)^{\frac{du-du_1}{du_2-du_1}}$
- $P(du)=P(du_1)\left(\frac{P(du_2)}{P(du_1)}\right)^{\frac{dc-dc_1}{dc_2-dc_1}}$
<!-- YW5zOjI= -->
> A constant forward per business day means $\ln P$ is linear in $du$, so the ratio $P(du_2)/P(du_1)$ is spread geometrically with exponent $(du-du_1)/(du_2-du_1)$: it returns $P(du_1)$ at $du_1$ and $P(du_2)$ at $du_2$. The exponent $(du_2-du)/(du_2-du_1)$ swaps the endpoints. Calendar days $dc$ break the 252 convention; linear in $P$ is not flat-forward.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Interpolation: BRL flat-forward 252); Carreira–Brostowicz ch. 3 (BRL rates; DI1); B3 Curves Manual
> Similar: rules/12_yield-curve-risk-free.md, Self-check question 3

Q: A DI1 contract has rate $r$ (252 basis) and $du$ business days to expiry; the CDI fixings $\text{CDI}_i$ are annual rates on the same basis. Which settlement price $\text{PU}$ and daily accrual factor are correct?
- $\text{PU}=100{,}000\,(1+r)^{-dc/360}$ and accrual $\prod_i(1+\text{CDI}_i)^{1/252}$
- $\text{PU}=100{,}000\,(1+r)^{-du/252}$ and accrual $\prod_i(1+\text{CDI}_i)^{1/252}$
- $\text{PU}=100{,}000\,/\,(1+r\,du/252)$ and accrual $\prod_i(1+\text{CDI}_i/252)$
- $\text{PU}=100{,}000\,(1+r)^{-du/252}$ and accrual $\prod_i(1+\text{CDI}_i/360)$
<!-- YW5zOjE= -->
> BRL rates are exponential in business days over 252: $\text{PU}=100{,}000/(1+r)^{du/252}$, and each day's CDI accrues $(1+\text{CDI}_i)^{1/252}$. Dividing CDI by 360 imports the SOFR/€STR ACT/360 simple convention; simple interest over $du/252$ is the linear convention the BRL curve does not use.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Compounded overnight rate; Interpolation: DI1 settlement price); Carreira–Brostowicz ch. 3 (BRL rates; DI1; "my first numéraire")

## curve

Q: In a multi-curve setup, $P_D$ is the OIS discount curve and $P_X$ the pseudo-discount curve of index $X$, with $F^X_j=\frac1{\tau_j}\big(\frac{P_X(t_{j-1})}{P_X(t_j)}-1\big)$ and $F^D_j$ defined the same way from $P_D$. Which is the par rate of a swap on index $X$ (fixed accruals $\tau_i$, floating accruals $\tau_j$)?
- $S=\frac{\sum_j\tau_jP_X(t_j)F^X_j}{\sum_i\tau_iP_D(t_i)}$
- $S=\frac{P_D(t_0)-P_D(t_n)}{\sum_i\tau_iP_D(t_i)}$
- $S=\frac{\sum_j\tau_jP_D(t_j)F^D_j}{\sum_i\tau_iP_X(t_i)}$
- $S=\frac{\sum_j\tau_jP_D(t_j)F^X_j}{\sum_i\tau_iP_D(t_i)}$
<!-- YW5zOjM= -->
> Project each floating coupon from the index curve ($F^X_j$) and discount every cash flow, fixed and floating, with $P_D$: $S=\sum_j\tau_jP_D(t_j)F^X_j/\sum_i\tau_iP_D(t_i)$. The telescoped $P_D(t_0)-P_D(t_n)$ is the single-curve shortcut, valid only if $P_X=P_D$ (no basis). Discounting with $P_X$ uses the index curve for a job it does not do.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Multi-curve (Henrard ch. 2–3)); Henrard ch. 2 (The Multi-curve Framework Foundations)
> Similar: rules/12_yield-curve-risk-free.md, Self-check question 6

Q: A curve is bootstrapped from quotes $q\in\mathbb R^n$ by solving residuals $R_i(z,q)=\text{model}_i(z)-q_i=0$ for pillar values $z$, with Jacobian $J_{ik}=\partial R_i/\partial z_k$. A trade has zero-rate gradient $\nabla_zV$. Which gives its par-quote gradient $\nabla_qV$?
- $\nabla_qV=J^{-\top}\nabla_zV$
- $\nabla_qV=J^{-1}\nabla_zV$
- $\nabla_qV=J^{\top}\nabla_zV$
- $\nabla_qV=-J^{-\top}\nabla_zV$
<!-- YW5zOjA= -->
> Differentiating $R(z(q),q)=0$: $J\,\partial z/\partial q-I=0$, so $\partial z/\partial q=J^{-1}$. Then $\nabla_qV^\top=\nabla_zV^\top J^{-1}$, i.e. $\nabla_qV=J^{-\top}\nabla_zV$. Forgetting the transpose gives $J^{-1}$; the minus sign would apply only with residuals written as $q_i-\text{model}_i$. With AAD, one adjoint sweep gives $\nabla_zV$ and one solve with $J^\top$ gives all par sensitivities.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Par-to-zero transform; Bootstrapping (Henrard ch. 5)); Henrard ch. 5 (5.6 Root-finding and Jacobian), Appendix C.3 (Algorithmic differentiation)
> Similar: rules/12_yield-curve-risk-free.md, Self-check question 5

## risk

Q: A zero-coupon bond pays notional $N$ at $T$ and is priced with continuous zero rate $z$, $V=Ne^{-zT}$. With the convention $\text{DV01}=-\frac{\partial V}{\partial z}\times10^{-4}$, which is its DV01?
- $\text{DV01}=-NTe^{-zT}\times10^{-4}$
- $\text{DV01}=Ne^{-zT}\times10^{-4}$
- $\text{DV01}=NTe^{-zT}\times10^{-4}$
- $\text{DV01}=\frac{NT}{1+z}e^{-zT}\times10^{-4}$
<!-- YW5zOjI= -->
> $\partial V/\partial z=-NTe^{-zT}$, so with the leading minus the DV01 is positive: $NTe^{-zT}\times10^{-4}$, the value gained for a 1 bp fall. The negative option drops the sign convention; omitting $T$ forgets the chain rule; the $1/(1+z)$ factor is the modified-duration adjustment for annual compounding, which does not arise with $e^{-zT}$.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Risk); deck class-12, "DV01"; Hull 9th Global ch. 4 (4.8–4.9 duration/convexity)

Q: A curve is bootstrapped from quotes $q_1,\dots,q_n$ (a smooth map $q\mapsto z(q)$) and a trade has value $V$. Let $\mathbf 1$ be the vector of ones. To first order, which identity links the key-rate deltas to the parallel DV01?
- $\sum_k\frac{\partial V}{\partial q_k}=\frac{dV}{d\epsilon}\Big|_{z+\epsilon\mathbf 1}$
- $\sum_k\frac{\partial V}{\partial z_k}=\frac{dV}{d\epsilon}\Big|_{q+\epsilon\mathbf 1}$
- $\sum_k\frac{\partial V}{\partial q_k}=\frac1n\frac{dV}{d\epsilon}\Big|_{q+\epsilon\mathbf 1}$
- $\sum_k\frac{\partial V}{\partial q_k}=\frac{dV}{d\epsilon}\Big|_{q+\epsilon\mathbf 1}$
<!-- YW5zOjM= -->
> By the chain rule, $\frac{d}{d\epsilon}V(z(q+\epsilon\mathbf 1))=\nabla_qV\cdot\mathbf 1=\sum_k\partial V/\partial q_k$: par key rates sum to the parallel *par* DV01. Mixing a par-quote sum with a zero-rate parallel bump (or the reverse) equates two different objects: bumping all zero rates is not the same as bumping all quotes and re-bootstrapping. The $1/n$ factor confuses a sum with an average.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (Risk: key-rate deltas); Nawalkha–Soto–Beliaeva ch. 9 (Key Rate Durations); Henrard ch. 6 (6.7 Portfolio hedging)
> Similar: rules/12_yield-curve-risk-free.md, Self-check question 4

Q: A book has par-quote gradient $\nabla_qV$ and is hedged with the curve instruments themselves, whose present values have sensitivity matrix $\partial\text{PV}_{\text{hedges}}/\partial q$ to the quotes. Which hedge notionals $h$ neutralise all key rates?
- $h=-\big(\partial\text{PV}_{\text{hedges}}/\partial q\big)^{-1}\nabla_qV$
- $h=+\big(\partial\text{PV}_{\text{hedges}}/\partial q\big)^{-1}\nabla_qV$
- $h=-\big(\partial\text{PV}_{\text{hedges}}/\partial q\big)^{-1}J^{-\top}\nabla_qV$
- $h=-\big(\partial\text{PV}_{\text{hedges}}/\partial q\big)\,\nabla_qV$
<!-- YW5zOjA= -->
> Neutrality requires $\nabla_qV+(\partial\text{PV}_{\text{hedges}}/\partial q)\,h=0$, so $h=-(\cdot)^{-1}\nabla_qV$; with the curve instruments as hedges each one moves exactly one bucket and the matrix is diagonal. The plus sign doubles the risk. Applying $J^{-\top}$ again converts a gradient that is already in quote space.
> Ref: rules/12_yield-curve-risk-free.md, Key concepts (AAD for curve risk); Henrard ch. 6 (6.7 Portfolio hedging)
