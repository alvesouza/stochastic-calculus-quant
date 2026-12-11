"""L16 (Bayesian calibration and filtering): reproduces and asserts every number in the answer key.

Run: python Listas/check/L16-check.py   (deterministic: every sampler has a fixed seed)
The programs quoted in the solutions live in Listas/check/L16/ and are imported here.
"""
import os, sys
from math import exp, log, sqrt, pi, atan
import numpy as np
from scipy.stats import norm, multivariate_normal
from scipy.integrate import quad

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "L16"))
import gibbs_bvn, mh_laplace, greenberg77, vasicek_gibbs  # noqa: E402

SHOW = False


def close(a, b, tol=5e-5):
    if SHOW:
        print(round(float(a), 8), b)
    assert abs(a - b) <= tol, (a, b)


# ---- Q1  KPT 2.3  conjugate normal: brute-force check of posterior and marginal likelihood ----
rng = np.random.default_rng(1)
T, th2, mub, hb = 8, 4.0, 1.0, 2.0
y = rng.normal(0.7, 1 / sqrt(th2), T)
h = T * th2; hbar = hb + h; mubar = (hb * mub + h * y.mean()) / hbar
lik = lambda t1: np.prod(norm.pdf(y, t1, 1 / sqrt(th2)))
py = quad(lambda t1: lik(t1) * norm.pdf(t1, mub, 1 / sqrt(hb)), -10, 10)[0]
nu = T - 1; s2 = y.var(ddof=1)
py_formula = (2 * pi) ** (-T / 2) * th2 ** (T / 2) * sqrt(hb / hbar) * exp(-0.5 * (th2 * nu * s2 + (y.mean() - mub) ** 2 / (1 / hb + 1 / h)))
close(py_formula / py, 1.0, 1e-6)
pm = quad(lambda t1: t1 * lik(t1) * norm.pdf(t1, mub, 1 / sqrt(hb)), -10, 10)[0] / py
close(pm, mubar, 1e-6)

# ---- Q3  KPT 18.1: posterior and predictive of the AR(1) with a flat prior (Monte Carlo check) ----
rng = np.random.default_rng(3)
yy = np.zeros(51)
for t in range(1, 51):
    yy[t] = 0.6 * yy[t - 1] + rng.standard_normal()
x_, z_ = yy[:-1], yy[1:]
that = x_ @ z_ / (x_ @ x_); v = 1 / (x_ @ x_)
draws = rng.normal(that, sqrt(v), 400_000); pred = draws * yy[-1] + rng.standard_normal(400_000)
close(pred.var(), 1 + yy[-1] ** 2 * v, 0.01); close(pred.mean(), that * yy[-1], 0.01)

# ---- Q4  Vasicek Gibbs (sufficient statistics of L13 Q9) ----------------------------------
n, Sxx, s2hat = 120, 0.0100, 0.00095 / 120
close(0.00095 / 2 / (n / 2 - 1), 8.0508e-6, 1e-10)
close(sqrt(s2hat / Sxx), 0.028137, 1e-6)
close(1 - norm.cdf((1 - 0.95) / sqrt(s2hat / Sxx)), 0.037781, 1e-6)
close((1 - 0.95) / sqrt(s2hat / Sxx), 1.777040, 1e-5)
o = vasicek_gibbs.run()
q = np.quantile(o, [0.05, 0.5, 0.95], axis=0)
close(o[:, 0].mean(), 0.65172, 1e-5); close(q[0, 0], 0.13695, 1e-5); close(q[2, 0], 1.23021, 1e-5)
close(o[:, 1].mean(), 0.03917, 1e-5); close(q[0, 1], 0.02138, 1e-5); close(q[2, 1], 0.04885, 1e-5)
close(o[:, 2].mean(), 0.01015, 1e-5); close(q[0, 2], 0.00911, 1e-5); close(q[2, 2], 0.01133, 1e-5)

# ---- Q5  KPT 11.7  Gibbs for the bivariate normal ---------------------------------------
for rho, ineff in ((0.0, 1.0), (0.5, 1.666667), (0.9, 9.526316), (0.99, 99.502513), (0.999, 999.500250)):
    close((1 + rho**2) / (1 - rho**2), ineff, 1e-6)
close(sqrt(9.526316 / 100), 0.308647, 1e-6); close(sqrt(99.502513 / 100), 0.997509, 1e-6); close(sqrt(999.50025 / 100), 3.161487, 1e-6)
expected = {(100, 0.0): (0.029, 0.884), (100, 0.5): (0.060, 0.906), (100, 0.9): (0.120, 1.011), (100, 0.99): (0.276, 0.634),
            (100, 0.999): (0.098, 0.208), (10_000, 0.0): (0.001, 1.003), (10_000, 0.5): (0.004, 1.005),
            (10_000, 0.9): (0.012, 1.013), (10_000, 0.99): (0.042, 0.996), (10_000, 0.999): (0.136, 1.070)}
for (R, rho), (m, s) in expected.items():
    mc, gb = gibbs_bvn.run(rho, R, seed=116)
    close(gb[0], m, 6e-4); close(gb[1], s, 6e-4)
    close(mc[0], -0.125 if R == 100 else -0.026, 6e-4); close(mc[1], 0.913 if R == 100 else 0.999, 6e-4)
# lag-1 autocorrelation of the Gibbs theta1 chain is rho^2
rng = np.random.default_rng(5); rho = 0.9; s = sqrt(1 - rho**2); t2 = 0.0; ch = np.empty(200_000)
for r in range(200_000):
    t1 = rho * t2 + s * rng.standard_normal(); t2 = rho * t1 + s * rng.standard_normal(); ch[r] = t1
close(np.corrcoef(ch[:-1], ch[1:])[0, 1], 0.81, 0.01)

# ---- Q6  KPT 11.18  M-H for the Laplace posterior ----------------------------------------
ind = {1.0: (0.386, 3.754, 0.635), 3.0: (0.075, 7.333, 0.791), 6.0: (0.041, 7.278, 0.482), 20.0: (-0.041, 7.621, 0.159), 100.0: (0.078, 5.618, 0.032)}
for d, (m, v_, a) in ind.items():
    r_ = mh_laplace.independence(d, seed=118)
    close(r_[0], m, 6e-4); close(r_[1], v_, 6e-4); close(r_[2], a, 6e-4)
rw = {1.0: (0.582, 10.849, 0.824), 4.0: (0.049, 8.090, 0.515), 10.0: (0.107, 7.554, 0.281)}
for c, (m, v_, a) in rw.items():
    r_ = mh_laplace.random_walk(c, seed=118)
    close(r_[0], m, 6e-4); close(r_[1], v_, 6e-4); close(r_[2], a, 6e-4)
close(quad(lambda t: t * t * 0.25 * exp(-abs(t) / 2), -80, 80)[0], 8.0, 1e-8)   # Laplace(scale 2) variance

# ---- Q7  Greenberg 7.7 ---------------------------------------------------------------------
bt, bh, sc, m, s_, a, x, yv = greenberg77.run()
close(bt, 2.2822, 1e-4); close(bh, 2.3313, 1e-4); close(sc, 0.1343, 1e-4); close(sc**2, 0.018024, 1e-6)
close(m, 2.3313, 1e-4); close(s_, 0.1347, 1e-4); close(a, 0.926, 6e-4)
# the mode solves the first-order condition 1/b - 1 + sum x(y - b x) = 0
close(1 / bh - 1 + x @ (yv - bh * x), 0.0, 1e-9)
close(x @ yv, 129.4846, 1e-3); close(x @ x, 55.2972, 1e-3)

# ---- Q8  bootstrap particle filter, one step by hand ---------------------------------------
mu, phi, se = -1.0, 0.9, 0.3
hp = np.array([-1.5, -0.5, -1.0, 0.0]); eta = np.array([0.4, -1.2, 0.8, 1.0]); yt = 1.6
hh = mu + phi * (hp - mu) + se * eta
for got, want in zip(hh, (-1.33, -0.91, -0.76, 0.20)):
    close(got, want, 1e-12)
lw = -0.5 * (log(2 * pi) + hh + yt * yt * np.exp(-hh))
for got, want in zip(lw, (-5.093674, -3.643871, -3.275932, -2.066914)):
    close(got, want, 1e-6)
st = np.exp(lw - lw.max())
for got, want in zip(st, (0.048472, 0.206603, 0.298490, 1.0)):
    close(got, want, 1e-6)
close(lw.max() + log(st.mean()), -3.012656, 1e-6); close(np.exp(lw).mean(), 0.049161, 1e-6)
W = st / st.sum()
for got, want in zip(W, (0.031201, 0.132986, 0.192132, 0.643681)):
    close(got, want, 1e-6)
close(1 / np.sum(W**2), 2.128119, 1e-6); close(W @ hh, -0.179799, 1e-6)
idx = np.searchsorted(np.cumsum(W), (0.3 + np.arange(4)) / 4)
assert list(idx) == [1, 2, 3, 3]
close(st.sum(), 1.553565, 1e-6)

# ---- Q9  unbiasedness of the bootstrap-filter likelihood (T = 1) -----------------------
P = se**2 / (1 - phi**2); close(P, 0.473684, 1e-6)
f = lambda t, k: norm.pdf(yt, 0, exp(t / 2)) ** k * norm.pdf(t, mu, sqrt(P))
p = quad(lambda t: f(t, 1), -20, 12)[0]; Ew2 = quad(lambda t: f(t, 2), -20, 12)[0]
cv2 = (Ew2 - p * p) / p**2
close(p, 0.036053, 1e-6); close(Ew2, 0.0028758, 1e-7); close(cv2, 1.212481, 1e-5)
close(cv2 / 100, 0.012125, 1e-6); close(-cv2 / 200, -0.006062, 1e-6); close(log(p), -3.322772, 1e-6)
rng = np.random.default_rng(9); Np, reps = 100, 40_000
hs = rng.normal(mu, sqrt(P), (reps, Np))
phat = norm.pdf(yt, 0, np.exp(hs / 2)).mean(axis=1)
close(phat.mean(), p, 2e-4); close(np.log(phat).mean(), log(p) - cv2 / 200, 5e-4)
close(np.log(phat).var(), cv2 / 100, 5e-4)

# ---- Q10  random-walk M-H on N(0,1): acceptance rate (2/pi) arctan(2/s) -----------------
for s_, a_ in ((0.5, 0.844042), (1.0, 0.704833), (2.38, 0.444906), (5.0, 0.242238)):
    close(2 / pi * atan(2 / s_), a_, 1e-6)
rng = np.random.default_rng(10); M = 2_000_000
xs = rng.standard_normal(M)
for s_ in (1.0, 2.38):
    xp = xs + s_ * rng.standard_normal(M)
    close(np.minimum(1, np.exp(-(xp**2 - xs**2) / 2)).mean(), 2 / pi * atan(2 / s_), 1.5e-3)
close(10_000 * (1 - 0.9) / (1 + 0.9), 526.3158, 1e-4)
close(1 / sqrt(526.3158), 0.043589, 1e-6)

close(hh.mean(), -0.70, 1e-12); close(np.cumsum(W)[1], 0.164187, 1e-6); close(np.cumsum(W)[2], 0.356319, 1e-6)
close(4 * 55.2972, 221.1888, 1e-9); close(2 * 55.2972, 110.5944, 1e-9); close(0.09 / 0.19, 0.473684, 1e-6)
close((0.0028758 - 0.036053**2) / 0.036053**2, 1.2125, 1e-3)
print("L16: all checks passed")
