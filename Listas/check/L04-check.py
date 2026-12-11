"""L04 (Ito integral and Ito-Doeblin formula): reproduce and assert every number in the answer key.

Run from anywhere: python Listas/check/L04-check.py  (deterministic: sympy, Gauss-Hermite, fixed seeds).
Monte Carlo checks use fixed seeds and tolerances of about 4 standard errors.
"""
import numpy as np
import sympy as sp
from math import sqrt, pi, exp
from scipy.stats import norm

close = lambda a, b, tol=1e-9: abs(a - b) <= tol * max(1.0, abs(b))
rng = np.random.default_rng(20261211)


def paths(P, n, T=1.0):
    """P Brownian paths on n equal steps of [0,T]; returns (t grid, W with W[:,0]=0, increments)."""
    dW = rng.standard_normal((P, n)) * sqrt(T / n)
    W = np.hstack([np.zeros((P, 1)), np.cumsum(dW, axis=1)])
    return np.linspace(0, T, n + 1), W, dW


t_, x_, s_, a_, x0_, T_ = sp.symbols("t x s a x0 T", real=True)

# ---------------- Q1 (Oksendal 3.1): summation by parts is exact; left sums -> int s dB
t, W, dW = paths(2000, 400)
lhs = (t[:-1] * dW).sum(1)                              # sum s_j dB_j
rhs = t[-1] * W[:, -1] - (W[:, 1:] * np.diff(t)).sum(1)  # t B_t - sum B_{j+1} ds_j
assert np.allclose(lhs, rhs, atol=1e-12)                # exact discrete identity
# L2 distance between sum B_{j+1} ds and sum B_j ds is sum ds^2 / ... -> E = sum dt_j^3/... small
gap = ((W[:, 1:] - W[:, :-1]) * np.diff(t)).sum(1)
assert np.mean(gap**2) < 1e-4                           # theory: sum dt^3 = 1/n^2 = 6.25e-6

# ---------------- Q2 (Hull 14.11): B = exp(-x (T-t)); Ito drift and volatility
s = sp.symbols("s", positive=True)
B = sp.exp(-x_ * (T_ - t_))
mu_x, sig_x = a_ * (x0_ - x_), s * x_
drift = sp.diff(B, t_) + mu_x * sp.diff(B, x_) + sp.Rational(1, 2) * sig_x**2 * sp.diff(B, x_, 2)
vol = sig_x * sp.diff(B, x_)
assert sp.simplify(drift / B - (x_ - a_ * (x0_ - x_) * (T_ - t_) + sp.Rational(1, 2) * s**2 * x_**2 * (T_ - t_) ** 2)) == 0
assert sp.simplify(vol / B + s * x_ * (T_ - t_)) == 0

# ---------------- Q3 (S-II 4.5): d log S drift alpha - sigma^2/2 (f = log, dS dS = sigma^2 S^2 dt)
S, al, sg = sp.symbols("S alpha sigma", positive=True)
f = sp.log(S)
assert sp.simplify(sp.diff(f, S) * al * S + sp.Rational(1, 2) * sp.diff(f, S, 2) * sg**2 * S**2 - (al - sg**2 / 2)) == 0
assert sp.simplify(sp.diff(f, S) * sg * S - sg) == 0

# ---------------- Q4 (S-II 4.2): illustration Delta = (1,-2,0.5) on thirds of [0,1]; Var I(1) = 1.75
n = 3
t, W, dW = paths(400_000, n)
I1 = dW @ np.array([1.0, -2.0, 0.5])
assert abs(I1.mean()) < 4 * sqrt(1.75 / 4e5)
assert abs(I1.var() - 1.75) < 4 * 1.75 * sqrt(2 / 4e5)

# ---------------- Q5 (S-II 4.3): X = W(s)(W(t)-W(s)), s=1, t=2: E X^2 = 1, E X^4 = 9 (kurtosis 9)
z, w = np.polynomial.hermite_e.hermegauss(30)
w = w / w.sum()
ss, tt = 1.0, 2.0
Z1, Z2 = np.meshgrid(z, z, indexing="ij"); W2 = np.outer(w, w)
X = sqrt(ss) * Z1 * sqrt(tt - ss) * Z2
assert close(float((W2 * X**2).sum()), ss * (tt - ss))
assert close(float((W2 * X**4).sum()), 9 * ss**2 * (tt - ss) ** 2)
assert close(float((W2 * X**4).sum()) / float((W2 * X**2).sum()) ** 2, 9.0)

# ---------------- Q6 (S-II 4.4): half-sample QV, uniform n=50, T=1: E = 0.5, Var = T^2/(2n) = 0.01
n, T = 50, 1.0
P = 100_000
dt = T / n
dA = rng.standard_normal((P, n)) * sqrt(dt / 2)          # W(t_j*) - W(t_j)
dB = rng.standard_normal((P, n)) * sqrt(dt / 2)          # W(t_{j+1}) - W(t_j*)
Q = (dA**2).sum(1)
assert abs(Q.mean() - 0.5) < 4 * sqrt(0.01 / P)
assert abs(Q.var() - T**2 / (2 * n)) < 0.03 * T**2 / (2 * n)
Wl = np.hstack([np.zeros((P, 1)), np.cumsum(dA + dB, axis=1)])[:, :-1]
strat = ((Wl + dA) * (dA + dB)).sum(1)
WT = (dA + dB).sum(1)
assert np.mean((strat - 0.5 * WT**2) ** 2) < 0.02     # -> 0 as n grows (equals Var Q + ... ~ 1/(2n))

# ---------------- Q7 (S-II 4.13): rho(s) = 0.9 tanh(B1(s)); recover W2, check independence moments
n, P = 500, 20_000
t, W1, dW1 = paths(P, n)
dW2 = rng.standard_normal((P, n)) * sqrt(1 / n)
rho = 0.9 * np.tanh(W1[:, :-1])
dB2 = rho * dW1 + np.sqrt(1 - rho**2) * dW2
dW2_rec = (dB2 - rho * dW1) / np.sqrt(1 - rho**2)
assert np.allclose(dW2_rec, dW2, atol=1e-12)
B2_1 = dB2.sum(1)
assert abs(np.var(B2_1) - 1) < 0.05                    # B2 is a BM: Var B2(1) = 1
assert abs(np.mean(W1[:, -1] * dW2.sum(1))) < 0.05

# ---------------- Q8 (Oksendal 4.14): representations; E F and L2 residual of the Ito sum
n, P, T = 2000, 4000, 1.0
t, W, dW = paths(P, n, T)
Bl, tl = W[:, :-1], t[:-1]
cases = {
    "a": (W[:, -1], 0.0, np.ones_like(Bl)),
    "b": ((W[:, :-1] * (T / n)).sum(1) + 0 * W[:, -1], 0.0, np.broadcast_to(T - tl, Bl.shape)),
    "c": (W[:, -1] ** 2, T, 2 * Bl),
    "d": (W[:, -1] ** 3, 0.0, 3 * Bl**2 + 3 * (T - tl)),
    "e": (np.exp(W[:, -1]), exp(T / 2), np.exp(Bl + (T - tl) / 2)),
    "f": (np.sin(W[:, -1]), 0.0, np.exp(-(T - tl) / 2) * np.cos(Bl)),
}
for k, (F, EF, fpath) in cases.items():
    resid = F - EF - (fpath * dW).sum(1)
    assert np.mean(resid**2) < 5e-3, (k, np.mean(resid**2))
    assert abs(F.mean() - EF) < 4 * F.std() / sqrt(P) + 1e-12, k
# exact means (Gauss-Hermite): E e^{B_T} = e^{T/2}, E B_T^3 = 0, E sin B_T = 0
assert close(float(w @ np.exp(z)), exp(0.5), 1e-12)

# ---------------- Q9 (original): Newton / Halley refinement of Phi^{-1}; constants -x/2 and (x^2+2)/12
e, a, b = sp.symbols("e a b")
fr = e + a * e**2 / 2 + b * e**3 / 6                       # f/f'(r) near the root
fp = sp.diff(fr, e); fpp = sp.diff(fp, e)
halley = e - 2 * fr * fp / (2 * fp**2 - fr * fpp)
newton = e - fr / fp
assert sp.simplify(sp.series(halley, e, 0, 4).removeO() - (a**2 / 4 - b / 6) * e**3) == 0
assert sp.simplify(sp.series(newton, e, 0, 3).removeO() - (a / 2) * e**2) == 0
xs = sp.symbols("x")
assert sp.simplify((xs**2 / 4 - (xs**2 - 1) / 6) - (xs**2 + 2) / 12) == 0
u = 0.975
xstar = norm.ppf(u)
assert close(xstar, 1.959963984540054, 1e-12)
x0 = xstar + 1e-3
eN = (x0 - (norm.cdf(x0) - u) / norm.pdf(x0)) - xstar
E0 = (norm.cdf(x0) - u) / norm.pdf(x0)
eH = (x0 - E0 / (1 + x0 * E0 / 2)) - xstar
assert abs(eN - (-xstar / 2) * 1e-6) < 0.01 * xstar / 2 * 1e-6      # ~ -9.80e-7
assert abs(eH - (xstar**2 + 2) / 12 * 1e-9) < 0.02 * (xstar**2 + 2) / 12 * 1e-9   # ~ 4.87e-10
assert close(-xstar / 2 * 1e-6, -9.79982e-7, 1e-5) and close((xstar**2 + 2) / 12 * 1e-9, 4.8679e-10, 1e-4)

# ---------------- Q10 (S-II 4.19): E[B W] = 0, E[B W^2] = (4/3) sqrt(2/pi) t^{3/2}
n, P = 1000, 40_000
t, W, dW = paths(P, n)
sgn = np.where(W[:, :-1] >= 0, 1.0, -1.0)
Bt = (sgn * dW).sum(1)
c = 4 / 3 * sqrt(2 / pi)
assert close(c, 1.0638460, 1e-6)
assert abs(np.mean(Bt * W[:, -1])) < 4 * np.std(Bt * W[:, -1]) / sqrt(P)
assert abs(np.mean(Bt * W[:, -1] ** 2) - c) < 4 * np.std(Bt * W[:, -1] ** 2) / sqrt(P)
assert abs(np.var(Bt) - 1) < 0.03

# ---------------- Q11 (S-II 4.14): f'' = x^2, T = 1, n = 100: Var sum Z_j = (n-1)(2n-1)/n^3
n = 100
v = (n - 1) * (2 * n - 1) / n**3
assert close(v, 0.019701, 1e-9)
assert close(6 / n**2 * sum((j / n) ** 2 for j in range(n)), v, 1e-12)
P = 40_000
t, W, dW = paths(P, n)
Zsum = (W[:, :-1] ** 2 * (dW**2 - 1 / n)).sum(1)
assert abs(Zsum.mean()) < 4 * Zsum.std() / sqrt(P)
assert abs(Zsum.var() - v) < 0.05 * v

print("L04-check: all assertions passed")
