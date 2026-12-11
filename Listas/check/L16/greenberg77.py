"""Greenberg Exercise 7.7: y_i = beta x_i + u_i, u_i ~ N(0,1), beta ~ G(2,1); M-H with a tailored truncated Student-t(5) independence kernel."""
import numpy as np
from scipy.stats import t as student_t


def mode_and_scale(x, y):
    sxy, sxx = x @ y, x @ x
    bhat = ((sxy - 1) + np.sqrt((sxy - 1) ** 2 + 4 * sxx)) / (2 * sxx)
    return bhat, 1.0 / (1.0 / bhat**2 + sxx)            # scale factor = -1 / (d^2 log post / d beta^2) at bhat


def log_post(b, x, y):
    return np.log(b) - b - 0.5 * np.sum((y - b * x) ** 2) if b > 0 else -np.inf


def run(n=50, G=10_000, burn=1_000, seed=77):
    rng = np.random.default_rng(seed)
    beta_true = rng.gamma(2.0, 1.0)                      # G(2,1): shape 2, rate 1
    x = rng.standard_normal(n); y = beta_true * x + rng.standard_normal(n)
    bhat, V = mode_and_scale(x, y); sc = np.sqrt(V)
    kern = student_t(df=5, loc=bhat, scale=sc)
    lk = lambda b: kern.logpdf(b)                        # truncation constant cancels in the M-H ratio
    def draw():
        while True:
            b = kern.rvs(random_state=rng)
            if b > 0:
                return b
    b = bhat; out = np.empty(G); acc = 0
    for g in range(burn + G):
        c = draw()
        if np.log(rng.random()) < log_post(c, x, y) - log_post(b, x, y) + lk(b) - lk(c):
            b = c; acc += g >= burn
        if g >= burn:
            out[g - burn] = b
    return beta_true, bhat, sc, out.mean(), out.std(), acc / G, x, y


if __name__ == "__main__":
    bt, bh, sc, m, s, a, x, y = run()
    print(f"beta drawn from prior {bt:.4f}; mode {bh:.4f}; kernel scale {sc:.4f}; posterior mean {m:.4f} sd {s:.4f}; acceptance {a:.3f}")
