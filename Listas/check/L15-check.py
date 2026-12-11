"""L15 (local vol, stochastic vol, jumps): reproduces and asserts every number in the answer key.

Run: python Listas/check/L15-check.py   (deterministic; Monte Carlo cross-checks use fixed seeds)
"""
from math import exp, log, sqrt, factorial, pi
import numpy as np
from scipy.stats import norm
from scipy.integrate import quad

N = norm.cdf
SHOW = False


def close(a, b, tol=5e-5):
    if SHOW:
        print(round(float(a), 8), b)
    assert abs(a - b) <= tol, (a, b)


def bs_call(S, K, T, s, r, q=0.0):
    d1 = (log(S / K) + (r - q + s * s / 2) * T) / (s * sqrt(T)); d2 = d1 - s * sqrt(T)
    return S * exp(-q * T) * N(d1) - K * exp(-r * T) * N(d2)


def bs_put(S, K, T, s, r, q=0.0):
    return bs_call(S, K, T, s, r, q) - S * exp(-q * T) + K * exp(-r * T)


# ---- Q1  DMP 23-1 -------------------------------------------------------------------------
close(1 - 6 * exp(-5), 0.959572, 1e-6)
close(6 * exp(-5), 0.040428, 1e-6)

# ---- Q3  DMP 18-2  sticky delta ------------------------------------------------------------
def sd_vol(K, S, tau):
    c = 0.02 * log(K / S) / sqrt(tau)
    return (0.18 + sqrt(0.18**2 - 4 * c)) / 2
close(sd_vol(1000, 1000, 1), 0.18, 1e-12); close(sd_vol(1000, 1000, 0.25), 0.18, 1e-12)
close(sd_vol(900, 1000, 1), 0.191031, 1e-6); close(sd_vol(900, 1000, 0.25), 0.200971, 1e-6)
for tau in (1, 0.25):
    s_ = sd_vol(900, 1000, tau)
    close(s_, 0.18 - 0.02 * log(0.9) / (s_ * sqrt(tau)), 1e-12)   # fixed point
close(log(0.9), -0.105361, 1e-6)

# ---- Q4, Q5  DMP 24-1, 24-2  Merton puts ---------------------------------------------------
S, K, T, sg, r, lam = 25000.0, 24000.0, 2 / 52, 0.20, 0.02, 5.0


def merton_put(muJ, dJ, nmax=60):
    k = exp(muJ + dJ * dJ / 2) - 1
    lp = lam * (1 + k)
    tot = 0.0; rows = []
    for n in range(nmax):
        w = exp(-lp * T) * (lp * T) ** n / factorial(n)
        sn = sqrt(sg * sg + n * dJ * dJ / T)
        rn = r - lam * k + n * log(1 + k) / T
        p = bs_put(S, K, T, sn, rn)
        tot += w * p; rows.append((w, sn, rn, p))
    return tot, rows, k, lp


p1, rows1, k1, lp1 = merton_put(-0.10, 0.0)
close(k1, -0.095163, 1e-6); close(lp1, 4.524187, 1e-6)
close(p1, 236.4735, 1e-3)
close(bs_put(S, K, T, sg, r), 71.2232, 1e-3)
close(rows1[0][0], 0.840291, 1e-6); close(rows1[1][0], 0.146217, 1e-6); close(rows1[2][0], 0.012721, 1e-6)
close(rows1[0][2], 0.495813, 1e-6); close(rows1[1][2], -2.104187, 1e-6)
close(rows1[0][3], 26.2172, 1e-3); close(rows1[1][3], 1102.9092, 1e-3); close(rows1[2][3], 3760.0049, 1e-3)
p2, rows2, k2, lp2 = merton_put(-0.10, 0.05)
close(k2, -0.094031, 1e-6); close(lp2, 4.529845, 1e-6)
close(p2, 260.0396, 1e-3)
close(rows2[1][1], 0.324037, 1e-6); close(rows2[1][2], -2.077346, 1e-6)
# Monte Carlo cross-check of both prices
rng = np.random.default_rng(15)
M = 2_000_000
for muJ, dJ, ref in ((-0.10, 0.0, p1), (-0.10, 0.05, p2)):
    k = exp(muJ + dJ * dJ / 2) - 1
    n = rng.poisson(lam * T, M)
    X = log(S) + (r - lam * k - sg * sg / 2) * T + n * muJ + dJ * np.sqrt(n) * rng.standard_normal(M) \
        + sg * sqrt(T) * rng.standard_normal(M)
    mc = exp(-r * T) * np.maximum(K - np.exp(X), 0).mean()
    close(mc, ref, 2.0)
# martingale: E[S_T] = S e^{rT}
n = rng.poisson(lam * T, M)
X = log(S) + (r - lam * k2 - sg * sg / 2) * T - 0.10 * n + 0.05 * np.sqrt(n) * rng.standard_normal(M) + sg * sqrt(T) * rng.standard_normal(M)
close(np.exp(X).mean() / (S * exp(r * T)), 1.0, 1e-3)

# ---- Q6  DMP 15-1  Dupire by finite differences --------------------------------------------
Sig = lambda K: 0.10 * exp(-(K / 1000 - 1))
c = lambda K, T: bs_call(1000, K, T, Sig(K), 0.0)
close(Sig(990), 0.101005, 1e-6); close(Sig(1010), 0.099005, 1e-6)
close(c(990, 1), 45.2747, 1e-3); close(c(1000, 1), 39.8776, 1e-3); close(c(1010, 1), 34.8786, 1e-3)
close(c(1000, 1.01), 40.0763, 1e-3)
fly = c(990, 1) - 2 * c(1000, 1) + c(1010, 1); cal = c(1000, 1.01) - c(1000, 1)
close(fly, 0.398115, 1e-5); close(cal, 0.198725, 1e-5)
lv2 = 2 * (cal / 0.01) / (1000**2 * fly / 100)
close(lv2, 0.0099833, 1e-6); close(sqrt(lv2), 0.099917, 1e-5)
# exact derivatives
h = 1e-3
cT = (c(1000, 1 + h) - c(1000, 1 - h)) / (2 * h)
cKK = (c(1000 + 0.1, 1) - 2 * c(1000, 1) + c(1000 - 0.1, 1)) / 0.01
close(sqrt(2 * cT / (1000**2 * cKK)), 0.100001, 2e-5)

# ---- Q9  Heston variance moments and the variance swap --------------------------------------
v0, kap, th, xi, T1 = 0.0225, 1.5, 0.04, 0.5, 1.0
e = exp(-kap * T1)
Ev = th + (v0 - th) * e
Vv = v0 * xi**2 / kap * (e - e * e) + th * xi**2 / (2 * kap) * (1 - e)**2
Kv = th + (v0 - th) * (1 - e) / (kap * T1)
close(e, 0.223130, 1e-6); close(Ev, 0.036095, 1e-6); close(Vv, 0.002662, 1e-6); close(sqrt(Vv), 0.051593, 1e-5)
close(Kv, 0.030937, 1e-6); close(sqrt(Kv), 0.175888, 1e-6)
# simulation check (full-truncation Euler, fine grid)
rng = np.random.default_rng(16)
M, ns = 200_000, 400; dt = T1 / ns
v = np.full(M, v0); I = np.zeros(M)
for _ in range(ns):
    vp = np.maximum(v, 0)
    I += vp * dt
    v = v + kap * (th - vp) * dt + xi * np.sqrt(vp * dt) * rng.standard_normal(M)
vp = np.maximum(v, 0)
close(vp.mean(), Ev, 5e-4); close(vp.var(), Vv, 2e-4); close(I.mean(), Kv, 5e-4)

# ---- Q10  Heston characteristic function ----------------------------------------------------
def heston_cf(u, S0, r, q, T, v0, kappa, theta, xi, rho):
    iu = 1j * u
    b = kappa - rho * xi * iu
    d = np.sqrt(b * b + xi**2 * (iu + u * u))
    g = (b - d) / (b + d)
    E = np.exp(-d * T)
    C = iu * (r - q) * T + kappa * theta / xi**2 * ((b - d) * T - 2 * np.log((1 - g * E) / (1 - g)))
    D = (b - d) / xi**2 * (1 - E) / (1 - g * E)
    return np.exp(iu * log(S0) + C + D * v0)


def call_gp(S0, K, r, q, T, *p):
    cf = lambda u: heston_cf(u, S0, r, q, T, *p)
    k = log(K)
    f1 = lambda u: (np.exp(-1j * u * k) * cf(u - 1j) / (1j * u * cf(-1j))).real
    f2 = lambda u: (np.exp(-1j * u * k) * cf(u) / (1j * u)).real
    P1 = 0.5 + quad(f1, 1e-10, 200, limit=500)[0] / pi
    P2 = 0.5 + quad(f2, 1e-10, 200, limit=500)[0] / pi
    return S0 * exp(-q * T) * P1 - K * exp(-r * T) * P2, P1, P2


hp = (0.04, 1.5, 0.04, 0.5, -0.7)
close(abs(heston_cf(0.0, 100, 0, 0, 1, *hp)), 1.0, 1e-12)
close(heston_cf(-1j, 100, 0, 0, 1, *hp).real, 100.0, 1e-9)          # E[S_T] = S0 (r = q = 0)
# E[ln S_T] from the derivative of the CF at 0 equals ln S0 - 0.5 * int E[v]
du = 1e-5
m1 = ((heston_cf(du, 100, 0, 0, 1, *hp) - heston_cf(-du, 100, 0, 0, 1, *hp)) / (2j * du)).real
close(m1, log(100) - 0.5 * 0.04, 1e-8)
callH, P1, P2 = call_gp(100, 100, 0, 0, 1, *hp)
close(callH, 7.0243, 1e-3)
close(P1, 0.6393, 1e-3); close(P2, 0.5691, 1e-3)
close(bs_call(100, 100, 1, 0.2, 0), 7.9656, 1e-3)
# xi -> 0 limit reproduces Black-Scholes with sigma^2 = theta = v0
cs, _, _ = call_gp(100, 110, 0, 0, 1, 0.04, 1.5, 0.04, 1e-4, -0.7)
close(cs, bs_call(100, 110, 1, 0.2, 0), 5e-4)
# Monte Carlo cross-check of the Heston call
rng = np.random.default_rng(17)
M, ns = 200_000, 200; dt = 1.0 / ns
x = np.full(M, log(100.0)); v = np.full(M, 0.04)
for _ in range(ns):
    z1 = rng.standard_normal(M); z2 = -0.7 * z1 + sqrt(1 - 0.49) * rng.standard_normal(M)
    vp = np.maximum(v, 0)
    x += -0.5 * vp * dt + np.sqrt(vp * dt) * z1
    v += 1.5 * (0.04 - vp) * dt + 0.5 * np.sqrt(vp * dt) * z2
close(np.maximum(np.exp(x) - 100, 0).mean(), callH, 0.06)

# ---- intermediate numbers quoted in the text --------------------------------------------
close(-0.08 * log(0.9), 0.0084289, 1e-7); close(sqrt(0.0324 + 0.0084289), 0.202062, 1e-6); close(sqrt(0.0324 + 2 * 0.0084289), 0.221941, 1e-6)
close(lp1 * T, 0.174007, 1e-6); close(S * exp(-0.1), 22620.9, 0.1)
close(cal / 0.01, 19.8725, 1e-4); close(fly / 100, 0.00398115, 1e-8)
close(e - e * e, 0.173343, 1e-6); close((1 - e)**2, 0.603527, 1e-6); close(0.00375 * (e - e * e), 0.00065004, 1e-8)
close(0.04 * 0.25 / 3 * (1 - e)**2, 0.00201176, 1e-8)
print("L15: all checks passed")
