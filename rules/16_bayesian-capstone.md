# Unit 16 - Capstone: Bayesian calibration and filtering (MCMC, particle filters) plus library integration

> **Class** - 16 (deck: Aula/class-16/class-16-bayesian-capstone.pdf; lab: Labs/lab-16-bayesian-capstone/)
> **Main book** - Greenberg, *Introduction to Bayesian Econometrics*, Part II (Ch. 5 Classical Simulation, Ch. 6 Basics of Markov Chains, Ch. 7 Simulation by MCMC Methods) and Ch. 10 (Time Series); Koop–Poirier–Tobias, *Bayesian Econometric Methods*, Ch. 11 (Basics of Bayesian Computation; 11.3 Gibbs and MH), Ch. 14 (Latent Variable Models), Ch. 17 (Stationary time series)
> **Other refs** - Øksendal Ch. 6 (The Filtering Problem); Haugh E4703 "MCMC and Bayesian Modeling": <https://martin-haugh.github.io/files/MonteCarlo/MCMC_Bayes.pdf> and the extended tutorial (SSRN 3759243): <https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3759243>; Joshi–Denson–Downes Ch. 3 and Ch. 5 (probability and numerics interview questions; image-only scan) for the final review; NumPyro docs <https://num.pyro.ai>; ArviZ docs <https://python.arviz.org>. Not on disk: Särkkä, *Bayesian Filtering and Smoothing* (see `rules/99_course_program.md`); Andrieu, Doucet & Holenstein (2010) on particle MCMC.
> **Model course** - Haugh IEOR E4703 (Spring 2017) block (7) MCMC (MH, Gibbs; 2.5 weeks) and block (8) particle filtering; Capriotti FRE 6931 "AAD and calibration" for the library-integration side

---
## Learning goals
- Write a posterior for diffusion parameters (exact or Euler likelihood), sample it with hand-written MH and Gibbs, and with NUTS in NumPyro.
- Diagnose convergence (split $\hat R$, bulk/tail ESS, trace and rank plots) and report posteriors honestly.
- Filter a latent volatility with a bootstrap particle filter and use its likelihood estimate inside particle-marginal MH (PMMH).
- Push a posterior through a pricer: posterior-predictive rates and credible intervals for exotic prices.
- Ship `qlib` as an installable Python extension whose C++ likelihood kernels the samplers call.

## Key concepts

**Bayes.** $p(\theta\mid y)\propto p(y\mid\theta)\,p(\theta)$. Posterior predictive for a future quantity $\tilde y$ (a 1-year rate, an option price): $p(\tilde y\mid y)=\int p(\tilde y\mid\theta)\,p(\theta\mid y)\,d\theta$, approximated by one draw of $\tilde y$ per posterior draw.

**Metropolis–Hastings (Greenberg Ch. 7; KPT 11.3).** From $\theta$, propose $\theta'\sim q(\cdot\mid\theta)$ and accept with probability
$$
\alpha(\theta,\theta')=\min\Big\{1,\ \frac{p(y\mid\theta')\,p(\theta')\,q(\theta\mid\theta')}{p(y\mid\theta)\,p(\theta)\,q(\theta'\mid\theta)}\Big\}.
$$
Detailed balance makes $p(\theta\mid y)$ invariant; with irreducibility and aperiodicity, ergodic averages converge. Random-walk proposals: tune the scale (adaptively during burn-in only); sample constrained parameters on an unconstrained scale ($\ln\kappa$, $\ln\sigma$) and add the log-Jacobian.

**Gibbs.** Cycle through full conditionals $p(\theta_j\mid\theta_{-j},y)$; MH-within-Gibbs for the non-conjugate blocks. Example (Vasicek, exact discretisation): $r_{t+\Delta}=a+br_t+e_t$, $e_t\sim N(0,s^2)$ is a Gaussian linear regression, so $(a,b)\mid s^2$ is normal and $s^2\mid a,b$ inverse-gamma; map draws to $\kappa=-\ln b/\Delta$, $\theta=a/(1-b)$, $\sigma^2=2\kappa s^2/(1-b^2)$ (prior restricted to $0<b<1$).

**Diffusion likelihoods.** Exact transitions where known (Vasicek Gaussian, CIR non-central $\chi^2$, Unit 13). Otherwise Euler: $x_{t+\Delta}\mid x_t\sim N(x_t+\mu(x_t;\theta)\Delta,\ \sigma^2(x_t;\theta)\Delta)$, biased for coarse $\Delta$. **Data augmentation**: insert $M-1$ latent points between observations, use the Euler likelihood on the fine grid, and alternate (latent path | $\theta$, data) and ($\theta$ | full path). Caveat: when $\sigma$ is a parameter, the fine-grid path pins it down and the Gibbs chain mixes ever more slowly as $M$ grows; reparametrise (non-centred) or use particle methods.

**Diagnostics.** Run $\ge4$ chains from dispersed starts. Split $\hat R$ (rank-normalised) compares between- and within-chain variance; require $\hat R<1.01$. Effective sample size $\text{ESS}=\frac{S}{1+2\sum_{k\ge1}\rho_k}$ (bulk and tail); require $\text{ESS}>400$ per parameter. MCSE of a posterior mean $=\text{sd}/\sqrt{\text{ESS}}$.

**Stochastic volatility model and the bootstrap particle filter.**
$$
y_t=e^{h_t/2}\varepsilon_t,\qquad h_t=\mu+\phi(h_{t-1}-\mu)+\sigma_\eta\eta_t,\qquad \varepsilon_t,\eta_t\sim N(0,1)\ \text{i.i.d.}
$$
With $N$ particles: propagate $h_t^{(i)}\sim p(h_t\mid h_{t-1}^{(i)})$, weight $w_t^{(i)}=p(y_t\mid h_t^{(i)})$, accumulate
$$
\ln\hat p(y_{1:T}\mid\theta)=\sum_{t=1}^T\ln\Big(\frac1N\sum_iw_t^{(i)}\Big),
$$
resample (systematic or multinomial) in proportion to $w_t^{(i)}$. $\hat p(y_{1:T}\mid\theta)$ is **unbiased** for the likelihood (its log is not). Filtered mean $\mathbb E[h_t\mid y_{1:t}]\approx\sum_iw_t^{(i)}h_t^{(i)}/\sum_iw_t^{(i)}$.

**PMMH (particle-marginal MH).** Use $\hat p(y\mid\theta')$ in the MH ratio and *keep the current estimate* $\hat p(y\mid\theta)$ attached to the current state (never re-estimate it). Because the estimator is unbiased, the chain targets the exact posterior. Tune $N$ so that $\text{Var}[\ln\hat p(y\mid\bar\theta)]\approx1$ at a central $\bar\theta$: too few particles make the chain stick, too many waste work.

**NUTS through a pricer.** With the likelihood written in `jax.numpy` (Heston characteristic function + a fixed-node Fourier quadrature), JAX differentiates the log-posterior and NUTS samples $(\kappa,\theta,\xi,\rho,v_0)$ from an implied-vol error likelihood $\sigma_i^{\text{mkt}}=\sigma_i^{\text{model}}(\theta)+e_i$, $e_i\sim N(0,s^2)$. The same gradients are the AAD of Unit 8.

**Posterior-predictive pricing.** For draws $\theta^{(s)}$, compute $V(\theta^{(s)})$ (e.g. a barrier under Heston); report the 90% credible interval and compare with $V(\hat\theta_{\text{point}})$. The width is parameter (model-calibration) risk; it is not a bid–ask.

## Common pitfalls
- Re-estimating the PF likelihood of the current state in PMMH (destroys exactness, chain looks better than it is).
- Judging convergence from one chain or from acceptance rate alone.
- Flat priors on $\kappa$ or $\sigma$ with weak data: improper or prior-dominated posteriors; state priors and run prior predictive checks.
- Using the Euler likelihood at monthly frequency and comparing with exact MLE as if equal.
- Weight underflow in the particle filter: work with log-weights and subtract the max.
- Treating the posterior SD of $\kappa$ as small because ESS is high: identification, not Monte Carlo error, dominates.
- Calling posterior-predictive coverage "calibrated" without a hold-out window.

## Code patterns
```python
import numpy as np, jax, jax.numpy as jnp, numpyro, numpyro.distributions as dist, arviz as az
from numpyro.infer import MCMC, NUTS

def vasicek_model(r, dt):
    kappa = numpyro.sample("kappa", dist.HalfNormal(2.0))
    theta = numpyro.sample("theta", dist.Normal(0.03, 0.03))
    sigma = numpyro.sample("sigma", dist.HalfNormal(0.05))
    m = theta + (r[:-1] - theta) * jnp.exp(-kappa * dt)
    sd = sigma * jnp.sqrt((1 - jnp.exp(-2 * kappa * dt)) / (2 * kappa))
    numpyro.sample("obs", dist.Normal(m, sd), obs=r[1:])

# mcmc = MCMC(NUTS(vasicek_model), num_warmup=1000, num_samples=1000, num_chains=4)
# mcmc.run(jax.random.PRNGKey(0), r=jnp.asarray(r), dt=1/252); az.summary(az.from_numpyro(mcmc))

def systematic_resample(p, rng):
    u = (rng.random() + np.arange(len(p))) / len(p)
    return np.minimum(np.searchsorted(np.cumsum(p), u), len(p) - 1)

def sv_bootstrap_pf(y, mu, phi, s_eta, N, rng):
    """Log-likelihood estimate of the SV model; unbiased on the likelihood scale."""
    h = mu + s_eta / np.sqrt(1 - phi**2) * rng.standard_normal(N)
    ll = 0.0
    for yt in y:
        h = mu + phi * (h - mu) + s_eta * rng.standard_normal(N)
        logw = -0.5 * (np.log(2 * np.pi) + h + yt**2 * np.exp(-h))
        m = logw.max(); w = np.exp(logw - m)
        ll += m + np.log(w.mean())
        h = h[systematic_resample(w / w.sum(), rng)]
    return ll

def rw_metropolis(logpost, x0, step, n, rng):
    """Random-walk MH; for PMMH pass a PF-based logpost (the current value is cached, never recomputed)."""
    x = np.asarray(x0, float); lp = logpost(x); out = np.empty((n, x.size)); acc = 0
    for i in range(n):
        xp = x + step * rng.standard_normal(x.size); lpp = logpost(xp)
        if np.log(rng.random()) < lpp - lp:
            x, lp, acc = xp, lpp, acc + 1
        out[i] = x
    return out, acc / n
```
```cpp
// Labs/qlib/python/bindings.cpp (addition): C++ likelihood kernel callable from the samplers.
m.def("cir_euler_loglik", [](py::array_t<double, py::array::c_style> r, double dt,
                             double kappa, double theta, double sigma) {
    auto x = r.unchecked<1>(); double ll = 0.0;
    for (py::ssize_t t = 1; t < x.shape(0); ++t) {
        const double m = x(t - 1) + kappa * (theta - x(t - 1)) * dt, v = sigma * sigma * x(t - 1) * dt;
        ll += -0.5 * (std::log(2.0 * std::numbers::pi * v) + (x(t) - m) * (x(t) - m) / v);
    }
    return ll;
});
```

## Self-check questions
1. Show that the MH kernel satisfies detailed balance with respect to the posterior.
2. Derive the Gibbs full conditionals for the Vasicek AR(1) form and the map back to $(\kappa,\theta,\sigma)$.
3. Why is $\hat p(y_{1:T}\mid\theta)$ from the bootstrap filter unbiased while $\ln\hat p$ is biased downward, and why does PMMH only need the former?
4. What happens to PMMH mixing if $\text{Var}[\ln\hat p]$ is 5? If it is 0.01?
5. Why does Gibbs-with-data-augmentation mix badly for $\sigma$ as the imputation grid gets finer?
6. Split $\hat R=1.03$ and bulk ESS $=150$ for $\kappa$: what do you change, and what do you not conclude?
7. A 90% credible interval for a barrier price is wider than the bid–ask. What does that say about hedging with the point-calibrated model?
