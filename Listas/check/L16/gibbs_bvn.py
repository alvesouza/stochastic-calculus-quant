"""KPT Exercise 11.7: Monte Carlo integration vs Gibbs sampling for a standard bivariate normal with correlation rho."""
import numpy as np


def run(rho, R, seed=0, burn=100):
    rng = np.random.default_rng(seed)
    # (a) Monte Carlo integration: direct draws from the joint posterior
    z1, z2 = rng.standard_normal(R), rng.standard_normal(R)
    mc1, mc2 = z1, rho * z1 + np.sqrt(1 - rho**2) * z2
    # (b) Gibbs: theta1 | theta2 ~ N(rho*theta2, 1-rho^2) and theta2 | theta1 ~ N(rho*theta1, 1-rho^2)
    s = np.sqrt(1 - rho**2); t2 = 0.0; g = np.empty((R, 2))
    for r in range(burn + R):
        t1 = rho * t2 + s * rng.standard_normal()
        t2 = rho * t1 + s * rng.standard_normal()
        if r >= burn:
            g[r - burn] = t1, t2
    return (mc1.mean(), mc1.std(), mc2.mean(), mc2.std()), (g[:, 0].mean(), g[:, 0].std(), g[:, 1].mean(), g[:, 1].std())


if __name__ == "__main__":
    for R in (100, 10_000):
        for rho in (0.0, 0.5, 0.9, 0.99, 0.999):
            mc, gb = run(rho, R, seed=116)
            print(f"R={R:6d} rho={rho:5.3f}  MC mean/sd theta1 {mc[0]: .3f} {mc[1]:.3f}   Gibbs mean/sd theta1 {gb[0]: .3f} {gb[1]:.3f}")
