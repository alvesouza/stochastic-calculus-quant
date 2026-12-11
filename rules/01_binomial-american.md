# Unit 01 - No-arbitrage in discrete time: the binomial model and American exercise

> **Class** - 01 (deck: Aula/class-01/class-01-binomial-american.pdf; lab: Labs/lab-01-binomial-american/)
> **Main book** - Shreve I (S-I) Ch. 1 "The Binomial No-Arbitrage Pricing Model" and Ch. 4 "American Derivative Securities", with the S-I Solution Manual
> **Other refs** - Baxter–Rennie (BR) Ch. 2 "Discrete processes"; Hull 9th Global (HU) Ch. 13 "Binomial trees" and 21.1–21.4; Joshi et al. (JO) Ch. 2 (option pricing questions); C++: Armstrong (AM) Ch. 1–6, Schlögl (SC) Ch. 3, Duffy (DU) Ch. 11–12. Haugh, "Martingale Pricing Theory in Discrete-Time and Discrete-Space Models": <https://martin-haugh.github.io/files/ContinuousFE/MartingalePricingDiscreteModels.pdf>
> **Model course** - Columbia IEOR E4706 (Haugh, Fall 2016) block (1) "forwards, swaps, futures, options, put–call parity, binomial" and block (2) "martingale pricing in discrete time"; page <https://martin-haugh.github.io/teaching/foundations-fe>

---
## Learning goals
- Price a claim by **replication** in the one-period model and read the risk-neutral probabilities off the replicating portfolio.
- State the no-arbitrage condition $0 < d < 1+r < u$ and explain why it is necessary and sufficient in the binomial model.
- Price path-independent and path-dependent European claims by **backward induction** on an $N$-period tree.
- Price American claims as an **optimal-stopping** problem; identify the early-exercise region and the exercise boundary.
- Parameterise CRR and Jarrow–Rudd trees from $(\sigma, r, q, \Delta t)$ and show convergence to Black–Scholes as $N\to\infty$, including the odd/even oscillation.

## Key concepts

**One-period model.** Stock $S_0 \to uS_0$ or $dS_0$, money-market growth $1+r$. A claim paying $V_1(H), V_1(T)$ is replicated by $\Delta_0$ shares and $X_0-\Delta_0S_0$ in cash:
$$
\Delta_0=\frac{V_1(H)-V_1(T)}{(u-d)S_0},\qquad
V_0=\frac{1}{1+r}\bigl[\tilde p\,V_1(H)+\tilde q\,V_1(T)\bigr],\qquad
\tilde p=\frac{1+r-d}{u-d},\ \tilde q=1-\tilde p .
$$
**No-arbitrage (S-I Ch. 1).** The model admits no arbitrage iff $0<d<1+r<u$, i.e. iff $\tilde p\in(0,1)$. The probabilities $\tilde p,\tilde q$ do not depend on the real-world $p$: pricing uses only the span of the payoffs.

**Multi-period backward induction.** With $V_N$ given,
$$
V_n(\omega_1\dots\omega_n)=\frac{1}{1+r}\bigl[\tilde p\,V_{n+1}(\omega_1\dots\omega_nH)+\tilde q\,V_{n+1}(\omega_1\dots\omega_nT)\bigr],
\qquad
\Delta_n=\frac{V_{n+1}(\cdots H)-V_{n+1}(\cdots T)}{S_{n+1}(\cdots H)-S_{n+1}(\cdots T)} .
$$
Equivalently $V_n=\tilde{\mathbb E}_n\!\left[V_N/(1+r)^{N-n}\right]$: discounted prices are $\tilde{\mathbb P}$-martingales (risk-neutral pricing formula).

**Recombining trees.** For path-independent payoffs, $V_n$ depends only on $(n, j)$ with $S_{n,j}=S_0u^jd^{n-j}$: $O(N^2)$ work, $O(N)$ memory if one vector is overwritten in place.

**CRR and Jarrow–Rudd parameterisations** (continuous yield $q$, step $\Delta t=T/N$):
$$
\text{CRR: } u=e^{\sigma\sqrt{\Delta t}},\ d=1/u,\ \tilde p=\frac{e^{(r-q)\Delta t}-d}{u-d};\qquad
\text{JR: } u,d=e^{(r-q-\sigma^2/2)\Delta t\pm\sigma\sqrt{\Delta t}},\ \tilde p=\tfrac12 .
$$
Both match the first two moments of $\log S_{t+\Delta t}/S_t$ to $O(\Delta t)$, so the tree price converges to Black–Scholes. For vanillas the error is $O(1/N)$ with an oscillating term because the strike's position relative to the nodes changes with $N$ (odd/even pattern; averaging $N$ and $N+1$ or placing the strike on a node removes most of it).

**American claims (S-I Ch. 4).** With intrinsic value $G_n$,
$$
V_N=\max(G_N,0),\qquad V_n=\max\!\Bigl(G_n,\ \tfrac{1}{1+r}\bigl[\tilde pV_{n+1}^H+\tilde qV_{n+1}^T\bigr]\Bigr).
$$
$V_n=\max_{\tau\in\mathcal S_n}\tilde{\mathbb E}_n\!\left[\mathbb 1_{\{\tau\le N\}}(1+r)^{-(\tau-n)}G_\tau\right]$ over stopping times $\tau\ge n$. The discounted price is the smallest $\tilde{\mathbb P}$-**supermartingale** dominating the discounted intrinsic value (Snell envelope); $\tau^*=\min\{n: V_n=G_n\}$ is optimal. Consequences: with $r>0$ and no dividends the American call equals the European call; the American put has a non-trivial exercise boundary $S^*(t)$, increasing in $t$ toward $K$ at expiry.

**Discrete dividends.** A known cash dividend $D$ at $t_D$ breaks recombination if subtracted from $S$; the standard fix models $S^*=S-\mathrm{PV}(D)$ on the tree and adds $\mathrm{PV}(D)$ back at each node (HU Ch. 21). A proportional dividend $\delta$ keeps recombination: multiply nodes after $t_D$ by $1-\delta$.

## Common pitfalls
- Using the real-world $p$ in the expectation: the drift of the stock never enters the price.
- Forgetting $q$ in $\tilde p$ (prices FX or index options as if no carry), or using $e^{r\Delta t}$ for $1+r$ in one place and simple compounding in another.
- Comparing tree and Black–Scholes prices at a single $N$: the oscillation can make $N=500$ look worse than $N=499$. Fit the convergence on a grid of $N$.
- CRR with large $\Delta t$ and high $r-q$ can give $\tilde p\notin(0,1)$: check it at construction.
- For the American put, comparing with intrinsic value only at expiry; the max must be taken at every node.
- Reporting the early-exercise boundary from a coarse tree without smoothing: the node-level boundary is a staircase.

## Code patterns

Python: vectorised backward induction (one vector, overwritten).
```python
import numpy as np
def crr(S, K, r, q, sigma, T, N, call=True, american=False):
    dt = T / N; u = np.exp(sigma*np.sqrt(dt)); d = 1/u
    p = (np.exp((r-q)*dt) - d) / (u - d); disc = np.exp(-r*dt)
    assert 0 < p < 1, "no-arbitrage violated: 0 < p < 1"
    ST = S * u**np.arange(N, -1, -1) * d**np.arange(0, N+1)
    V = np.maximum(ST - K, 0) if call else np.maximum(K - ST, 0)
    for n in range(N-1, -1, -1):
        V = disc * (p*V[:-1] + (1-p)*V[1:])
        if american:
            Sn = S * u**np.arange(n, -1, -1) * d**np.arange(0, n+1)
            V = np.maximum(V, (Sn-K) if call else (K-Sn))
    return V[0]
```

C++20 (`Labs/qlib/include/qlib/binomial.hpp`): the same loop, in-place.
```cpp
namespace qlib {
enum class Exercise { European, American };
inline double crr(OptionType t, Exercise ex, const BSInputs& in, int N) {
    const double dt = in.T / N, u = std::exp(in.sigma * std::sqrt(dt)), d = 1.0 / u;
    const double p = (std::exp((in.r - in.q) * dt) - d) / (u - d), disc = std::exp(-in.r * dt);
    auto payoff = [&](double s) { return t == OptionType::Call ? std::max(s - in.K, 0.0)
                                                               : std::max(in.K - s, 0.0); };
    std::vector<double> V(N + 1);
    for (int j = 0; j <= N; ++j) V[j] = payoff(in.S * std::pow(u, 2 * j - N));
    for (int n = N - 1; n >= 0; --n)
        for (int j = 0; j <= n; ++j) {
            V[j] = disc * (p * V[j + 1] + (1 - p) * V[j]);
            if (ex == Exercise::American) V[j] = std::max(V[j], payoff(in.S * std::pow(u, 2 * j - n)));
        }
    return V[0];
}
}  // namespace qlib
```

## Self-check questions
1. Show that if $1+r\ge u$ there is an arbitrage, and construct it.
2. Why does the replicating price not depend on $p$, and what does $p$ still affect?
3. Derive the CRR $\tilde p$ with a continuous dividend yield $q$. What changes for an FX option?
4. Prove that the American call on a non-dividend stock is never exercised early when $r>0$.
5. Explain the odd/even oscillation of the CRR price in $N$ and one way to remove it.
6. Why is the discounted American price a supermartingale but not a martingale under $\tilde{\mathbb P}$?
7. How would you obtain delta and gamma from the tree without re-pricing?
