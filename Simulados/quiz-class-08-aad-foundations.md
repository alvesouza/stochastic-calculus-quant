---
quiz: "Class 08 — Algorithmic and Adjoint Differentiation: foundations"
tags:
  foundations: "Foundations: problem, conditions, result"
  formal-setup: "Formal setup: space, filtration, model, claim"
  conditions: "Solution conditions: no-arbitrage, martingale, replication"
  assumptions: "Assumptions and what they buy"
  formal-results: "Formal results: theorems with hypotheses"
  empirics: "Estimation and empirical tests"
---

## foundations

Q: A pricer is a composition $F=\phi_L\circ\dots\circ\phi_1:\mathbb R^n\to\mathbb R^m$ with layer Jacobians $J_1,\dots,J_L$ and $J=J_L\cdots J_1$. Which statement of the two modes of algorithmic differentiation is correct?
- Tangent mode computes $\bar y^\top J$ left to right; adjoint mode computes $J\dot x$ right to left; a full Jacobian needs $n$ adjoint sweeps in all
- Tangent mode computes $J\dot x$ right to left; adjoint mode computes $\bar y^\top J$ left to right; full Jacobian: $n$ tangent or $m$ adjoint sweeps
- Tangent mode computes $J\dot x$ right to left; adjoint mode computes $\bar y^\top J$ left to right; both need $n\cdot m$ sweeps for a full Jacobian
- Tangent mode computes $J\dot x$ by bumping inputs; adjoint mode computes $J^\top\bar y$ symbolically; a full Jacobian needs one sweep of either
<!-- YW5zOjE= -->
> Tangent mode propagates a direction $\dot x$ with the evaluation (one column of $J$ per sweep); adjoint mode propagates a row $\bar y^\top$ backwards (one row per sweep). For a price, $m=1$ and $n$ is large, so one adjoint sweep gives the whole gradient. AD is neither bumping nor symbolic algebra: it applies the chain rule to the operations executed.
> Ref: rules/08_aad.md, Key concepts (Tangent mode, Adjoint mode); Griewank and Walther, *Evaluating Derivatives*

Q: In the reverse sweep, intermediates $v_i=\varphi_i(v_j)_{j\prec i}$ carry adjoints $\bar v_j=\partial f/\partial v_j$, seeded with $\bar y=1$. Which update rule is correct?
- $\bar v_j=\bar v_i\,\partial\varphi_i/\partial v_j$, assigned for the last child $i$ of $v_j$ visited in the sweep
- $\bar v_j=\sum_{i\succ j}\bar v_i\,\partial v_j/\partial\varphi_i$, summed over all the children of $v_j$
- $\bar v_j=\sum_{i\succ j}\bar v_i\,\partial\varphi_i/\partial v_j$, accumulated over all children $i$ of $v_j$
- $\bar v_j=\prod_{i\succ j}\bar v_i\,\partial\varphi_i/\partial v_j$, multiplied over the children of $v_j$
<!-- YW5zOjI= -->
> By the chain rule a variable's sensitivity is the sum of the contributions of every node it feeds, so adjoints accumulate with $+=$. Assignment loses all but one path (in $x_1x_2+\sin x_1$, $x_1$ feeds two nodes); the inverted partial and the product have no chain-rule meaning.
> Ref: rules/08_aad.md, Key concepts (Adjoint mode) and Common pitfalls; Griewank and Walther, *Evaluating Derivatives*

## formal-setup

Q: An operator-overloaded `Number` records each operation on a tape for a Monte Carlo pricer. What must a tape node store, and how is memory kept bounded?
- Parent indices and local partials; tape and sweep one path at a time, sum $\bar\theta$, then rewind to a mark
- The full Jacobian of the program; store it once per simulation and multiply it by $\bar y$ at the end of all paths
- Only the node's value; recompute the local partials in the reverse sweep, so memory stays $O(1)$ for every path
- Parent indices and local partials; keep the tape of all paths and sweep once at the end, since memory is free
<!-- YW5zOjA= -->
> The reverse sweep needs, for each node, which parents to send adjoints to and with what local partial; memory is proportional to the number of recorded operations. Per-path taping with a rewind mark keeps memory at one path; storing all paths grows without bound, and forming the full Jacobian is exactly the cost AD avoids.
> Ref: rules/08_aad.md, Key concepts (Tape and memory); Henrard (HE) Appendix C.3

Q: An Euler scheme $X_{k+1}=F_k(X_k,\theta)$ with $d$ state variables ends in a payoff $P(X_N)$, and $D_k=\partial F_k/\partial X_k$. Which recursion gives all deltas $\partial P/\partial X_0$, and at what cost per step?
- Forward: $\dot X_{k+1}=D_k\dot X_k$ seeded with $\dot X_0=e_1$ only, $O(d)$ per step, giving all deltas at once
- Adjoint: $\bar X_k=D_k\bar X_{k+1}$ (column vector), $O(d^3)$ per step, giving one delta per backward sweep
- Forward: $\partial X_{k+1}/\partial X_0=D_k\,\partial X_k/\partial X_0$ as matrices, $O(d^2)$ per step, all deltas at once
- Adjoint: $\bar X_k=\bar X_{k+1}D_k$ (row vector) from $\bar X_N=\partial P/\partial X_N$, $O(d^2)$ per step
<!-- YW5zOjM= -->
> $\partial P/\partial X_0=\frac{\partial P}{\partial X_N}D_{N-1}\cdots D_0$. Multiplying from the left by a row vector costs $O(d^2)$ per step and yields every delta in one backward sweep; forward mode must carry a $d\times d$ matrix ($O(d^3)$ per step), or one direction per sweep. This is the Giles–Glasserman result for the LMM.
> Ref: rules/08_aad.md, Key concepts (AAD and pathwise MC); Giles and Glasserman, "Smoking adjoints" (Risk, 2006)

## conditions

Q: Calibrated parameters $\theta^*(m)$ solve $R(\theta,m)=0$, with $R$ the first-order conditions of a least-squares fit to market quotes $m$. Under which condition, and with which formula, does $d\theta^*/dm$ exist?
- If $\partial_mR$ is invertible: $\dfrac{d\theta^*}{dm}=-(\partial_mR)^{-1}\partial_\theta R$
- If $\partial_\theta R$ is symmetric: $\dfrac{d\theta^*}{dm}=(\partial_\theta R)^{-1}\partial_mR$
- If $\partial_\theta R$ is invertible: $\dfrac{d\theta^*}{dm}=-(\partial_\theta R)^{-1}\partial_mR$
- If $R$ is linear in $m$: $\dfrac{d\theta^*}{dm}=-\partial_mR\,(\partial_\theta R)^{-1}$
<!-- YW5zOjI= -->
> Differentiating $R(\theta^*(m),m)=0$ gives $\partial_\theta R\,\frac{d\theta^*}{dm}+\partial_mR=0$; the implicit function theorem needs $\partial_\theta R$ invertible (a well-identified calibration). The sign and the side of the inverse matter; invertibility of $\partial_mR$ is irrelevant.
> Ref: rules/08_aad.md, Key concepts (Calibration and the implicit function theorem); Henrard (HE) Appendix C.3

Q: An exotic is worth $V(\theta^*(m),m)$ with $R(\theta^*,m)=0$ and $\partial_\theta R$ invertible. Which adjoint system gives $dV/dm$ for every quote with one linear solve?
- $\partial_\theta R\,\lambda=\partial_mV$, then $\dfrac{dV}{dm}=\partial_\theta V-\lambda^\top\partial_mR$
- $\lambda^\top\partial_\theta R=\partial_\theta V$, then $\dfrac{dV}{dm}=\partial_mV-\lambda^\top\partial_mR$
- $\lambda^\top\partial_mR=\partial_\theta V$, then $\dfrac{dV}{dm}=\partial_mV+\lambda^\top\partial_\theta R$
- $\lambda^\top\partial_\theta R=\partial_\theta V$, then $\dfrac{dV}{dm}=\partial_mV+\lambda^\top\partial_mR$
<!-- YW5zOjE= -->
> Substituting $d\theta^*/dm=-(\partial_\theta R)^{-1}\partial_mR$ into $dV/dm=\partial_mV+\partial_\theta V\,d\theta^*/dm$ and grouping $\lambda^\top=\partial_\theta V(\partial_\theta R)^{-1}$ gives one solve regardless of the number of quotes. A plus sign drops the minus from the theorem; the other systems solve with the wrong matrix.
> Ref: rules/08_aad.md, Key concepts (Calibration and the implicit function theorem); Henrard (HE) Appendix C.3

## assumptions

Q: AAD of a Monte Carlo pricer reproduces the pathwise estimator. For a digital $\mathbb 1_{\{S_T>K\}}$ smoothed by the call spread $[(S_T-K+\varepsilon)^+-(S_T-K-\varepsilon)^+]/(2\varepsilon)$ under a smooth density, what holds?
- Without smoothing AAD returns the correct delta, since the tape records the jump at $K$ as one more node with its partial
- Smoothing removes the bias entirely, and the pathwise variance stays $O(1)$ for every $\varepsilon>0$
- Smoothing gives bias $O(\varepsilon)$ and pathwise variance $O(\varepsilon^{-2})$, so $\varepsilon$ should be large
- Unsmoothed, AAD returns $0$ on every path; smoothed, bias $O(\varepsilon^2)$ and variance $O(\varepsilon^{-1})$
<!-- YW5zOjM= -->
> AAD inherits the pathwise method's Lipschitz requirement: a branch `if (S > K)` records only the branch taken, so the derivative is zero a.e. The symmetric call spread is Lipschitz, with bias $O(\varepsilon^2)$ and variance $O(1/\varepsilon)$; $\varepsilon$ is chosen by the bias–variance trade-off, or LR is used near the kink.
> Ref: rules/08_aad.md, Key concepts (Payoff regularisation); Glasserman (GL) 7.2

Q: The cheap-gradient result assumes a scalar output. Which choice of mode is right for $F:\mathbb R^n\to\mathbb R^m$?
- $m=1$, $n$ large: adjoint, one sweep; $n=1$: tangent, one sweep, with no tape
- $m=1$, $n$ large: tangent, one sweep; $n=1$: adjoint, $m$ sweeps, with a tape
- $n=500$, $m=3$: tangent, $3$ sweeps; $n=1$: adjoint, one sweep, with no tape
- Any $n,m$: adjoint, one sweep, since the cost bound holds for vector outputs too
<!-- YW5zOjA= -->
> Adjoint costs one sweep per output, tangent one per input. A price ($m=1$) with many inputs is the adjoint case; a single Greek ($n=1$) is cheaper in tangent mode, which needs no tape. For $\mathbb R^{500}\to\mathbb R^3$, three adjoint sweeps; the bound does not cover many outputs in one sweep.
> Ref: rules/08_aad.md, Key concepts (Cost result) and Common pitfalls; Griewank and Walther, *Evaluating Derivatives*

## formal-results

Q: Which statement of the cheap-gradient principle for $f:\mathbb R^n\to\mathbb R$ is correct?
- The adjoint gradient costs $O(n)$ times $f$ in time and only constant memory, exactly as tangent mode does
- The adjoint gradient costs at most a small constant (about $4$ in operation counts) times $f$, whatever $n$; memory grows with the tape
- The adjoint gradient costs at most $4$ times $f$ in time and in memory, independent of $n$ and of the number of operations
- The adjoint gradient costs at most a small constant times $f$ only when every operation is linear, so $\max$ and $\exp$ break it in general
<!-- YW5zOjE= -->
> The time bound (Griewank–Walther, Capriotti–Giles) is a small multiple of one evaluation whatever $n$; the price is memory, proportional to the operations taped. Nonlinear elementary operations are fine since only their local partials are needed; tangent mode is the one whose cost scales with $n$. In practice tape overhead moves the ratio, so the lab measures it.
> Ref: rules/08_aad.md, Key concepts (Cost result); Griewank and Walther, *Evaluating Derivatives*

Q: One GBM path: $a=(r-\tfrac12\sigma^2)T+\sigma\sqrt TZ$, $S_T=S_0e^a$, $P=e^{-rT}(S_T-K)^+$. The reverse sweep with $\bar P=1$ gives which $\bar r$, and what is its mean?
- $\bar r=-Te^{-rT}(S_T-K)^+$, with mean $-T\,C$, the discounting effect only
- $\bar r=Te^{-rT}S_T\mathbb 1_{\{S_T>K\}}$, with mean $TS_0N(d_+)$, the drift effect only
- $\bar r=TKe^{-rT}\mathbb 1_{\{S_T>K\}}$, with mean $KTe^{-rT}N(d_-)$, the BSM rho
- $\bar r=TKe^{-rT}\mathbb 1_{\{S_T>K\}}$, with mean $KTe^{-rT}N(d_+)$, the BSM rho
<!-- YW5zOjI= -->
> Two contributions: $-TP$ from the discount factor and $\bar a\,T=Te^{-rT}\mathbb 1_{\{S_T>K\}}S_T$ from the drift; they combine to $TKe^{-rT}\mathbb 1_{\{S_T>K\}}$, whose risk-neutral mean uses $\tilde{\mathbb P}(S_T>K)=N(d_-)$. Each partial term alone misses the other path through $r$.
> Ref: rules/08_aad.md, Key concepts (AAD and pathwise MC); Shreve II (S-II) ch. 5 (BSM rho)

## empirics

Q: An adjoint implementation is checked without finite-difference step sizes by the dot-product test, for random $\dot x$ and $\bar y$. Which identity must hold, and to what accuracy?
- $\bar y^\top\dot x=(J^\top\bar y)^\top(J\dot x)$, to about $10^{-6}$ relative
- $\bar y^\top(J^\top\dot x)=(J\bar y)^\top\dot x$, to machine precision
- $\|J\dot x\|=\|J^\top\bar y\|$ for unit $\dot x,\bar y$, to machine precision
- $\bar y^\top(J\dot x)=(J^\top\bar y)^\top\dot x$, to machine precision
<!-- YW5zOjM= -->
> Tangent and adjoint must be transposes of the same linear map, so $\langle\bar y,J\dot x\rangle=\langle J^\top\bar y,\dot x\rangle$ exactly up to round-off: it checks every adjoint rule with no step size. The $10^{-6}$ target belongs to the comparison with central finite differences ($h\approx\epsilon^{1/3}|x|$), which carries truncation error.
> Ref: rules/08_aad.md, Key concepts (Implementation choices) and deck "Testing AAD"; Griewank and Walther, *Evaluating Derivatives*

Q: The lab measures adjoint time divided by pricing time as the number of inputs $n$ grows from $10$ to $500$ (basket deltas and vegas). Which outcome and checks confirm the theory?
- A flat ratio near a small constant (target $\le5$) while FD grows linearly; tape bytes per path constant with rewinding
- A ratio growing like $\sqrt n$ for AAD and like $n$ for FD; tape bytes per path growing like $n$ with rewinding
- A ratio below $1$ for AAD, since the backward sweep reuses the primal; tape bytes per path halving at each rewind
- A flat ratio for FD and a linear one for AAD, since the tape must store one node per input on every simulated path
<!-- YW5zOjA= -->
> The cheap-gradient bound predicts a flat cost ratio in $n$ for the adjoint, while bump-and-revalue needs $n+1$ or $2n$ revaluations. Memory per path should stay constant once the tape is rewound between paths; growth signals a missing rewind. A ratio below one is impossible since the primal must run first.
> Ref: rules/08_aad.md, Key concepts (Cost result; Tape and memory); deck "Lab brief"
