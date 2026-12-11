"""Blocked Gibbs sampler for the exact-discretisation Vasicek AR(1) r_t = a + b r_{t-1} + e_t, e_t ~ N(0, s2),
flat prior on (a, b) restricted to 0 < b < 1 and p(s2) propto 1/s2. Uses only the sufficient statistics."""
import numpy as np
from scipy.stats import truncnorm

n, dt = 120, 1 / 12
xbar, ybar, Sxx, Sxy, Syy = 0.0400, 0.0399, 0.0100, 0.0095, 0.009975
bhat = Sxy / Sxx


def rss(a, b):
    return Syy - 2 * b * Sxy + b * b * Sxx + n * (ybar - a - b * xbar) ** 2


def run(G=20_000, burn=1_000, seed=4):
    rng = np.random.default_rng(seed)
    a, b = ybar - bhat * xbar, bhat; out = np.empty((G, 3))
    for g in range(burn + G):
        s2 = (rss(a, b) / 2) / rng.gamma(n / 2)                       # s2 | a, b ~ IG(n/2, RSS/2)
        sd = np.sqrt(s2 / Sxx)                                        # b | s2 ~ N(bhat, s2/Sxx) on (0, 1)
        b = truncnorm.rvs((0 - bhat) / sd, (1 - bhat) / sd, loc=bhat, scale=sd, random_state=rng)
        a = ybar - b * xbar + np.sqrt(s2 / n) * rng.standard_normal()  # a | b, s2 ~ N(ybar - b xbar, s2/n)
        if g >= burn:
            kap = -np.log(b) / dt
            out[g - burn] = kap, a / (1 - b), np.sqrt(2 * kap * s2 / (1 - b * b))
    return out


if __name__ == "__main__":
    o = run()
    for j, nm in enumerate(("kappa", "theta", "sigma")):
        q = np.quantile(o[:, j], [0.05, 0.5, 0.95])
        print(f"{nm:6s} mean {o[:, j].mean():.5f}  median {q[1]:.5f}  90% interval [{q[0]:.5f}, {q[2]:.5f}]")
