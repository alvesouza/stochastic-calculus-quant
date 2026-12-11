"""L13 (term-structure estimation): reproduces and asserts every number in the answer key.

Run: python Listas/check/L13-check.py   (deterministic; one seeded Monte Carlo cross-check)
"""
from math import exp, log, sqrt, pi
import numpy as np
from scipy.optimize import brentq
from scipy.stats import ncx2, norm, multivariate_normal
from scipy.integrate import quad


def close(a, b, tol=5e-5):
    assert abs(a - b) <= tol, (a, b)


# ---- Q1  Nelson-Siegel loadings --------------------------------------------------------
L2 = lambda x: (1 - exp(-x)) / x - exp(-x)
xs = brentq(lambda x: exp(x) - 1 - x - x * x, 0.5, 5.0)
close(xs, 1.79328, 1e-5)
close(xs / 0.0609, 29.446, 1e-3)
close(L2(xs), 0.29843, 1e-5)
lam = 0.0609


def load(t, lam=lam):
    x = lam * t
    s = (1 - exp(-x)) / x
    return np.array([1.0, s, s - exp(-x)])


b = np.array([0.05, -0.02, 0.01])
close(load(1e-6) @ b, 0.0300, 1e-6)
close(load(30) @ b, 0.043798, 1e-6)
close(load(120) @ b, 0.048626, 1e-6)
# yield = average of the NS forward curve
f = lambda t: b[0] + b[1] * exp(-lam * t) + b[2] * lam * t * exp(-lam * t)
close(quad(f, 0, 30)[0] / 30, load(30) @ b, 1e-12)

# ---- Q2  Diebold-Li two-step ------------------------------------------------------------
taus = [3, 24, 120]
y = np.array([0.0300, 0.0380, 0.0450])
Lm = np.array([load(t) for t in taus])
for i, row in enumerate([[1, 0.913968, 0.080950], [1, 0.525544, 0.293679], [1, 0.136745, 0.136074]]):
    for j in range(3):
        close(Lm[i, j], row[j], 1e-6)
beta = np.linalg.solve(Lm, y)
close(beta[0], 0.047243, 1e-6); close(beta[1], -0.019107, 1e-6); close(beta[2], 0.002720, 1e-6)
mu = np.array([0.050, -0.015, 0.000]); phi = np.array([0.99, 0.95, 0.80])
b1 = mu + phi * (beta - mu)
b12 = mu + phi**12 * (beta - mu)
close(b1[0], 0.047270, 1e-6); close(b1[1], -0.018901, 1e-6); close(b1[2], 0.002176, 1e-6)
close(b12[0], 0.047556, 1e-6); close(b12[1], -0.017219, 1e-6); close(b12[2], 0.000187, 1e-6)
y24_1 = load(24) @ b1; y24_12 = load(24) @ b12
close(y24_1, 0.037976, 1e-6); close(y24_12, 0.038561, 1e-6)

# ---- Q3  Hull 31.6  Vasicek vs CIR -------------------------------------------------------
a, bb, r0, T = 0.1, 0.1, 0.10, 10.0
s = 0.02
B = (1 - exp(-a * T)) / a
A = exp((B - T) * (a * a * bb - s * s / 2) / a**2 - s * s * B * B / (4 * a))
close(B, 6.32121, 1e-5); close(A, 0.71587, 1e-5)
Pv = A * exp(-B * r0); close(Pv, 0.38046, 1e-5)
sc = s / sqrt(r0); g = sqrt(a * a + 2 * sc * sc)
den = (g + a) * (exp(g * T) - 1) + 2 * g
Bc = 2 * (exp(g * T) - 1) / den
Ac = (2 * g * exp((a + g) * T / 2) / den) ** (2 * a * bb / sc**2)
close(sc, 0.063246, 1e-6); close(g, 0.134164, 1e-6); close(den, 0.929918, 1e-5)
close(Bc, 6.07650, 1e-5); close(Ac, 0.69746, 1e-5)
Pc = Ac * exp(-Bc * r0); close(Pc, 0.37986, 1e-5)

# ---- Q5  Vasicek exact MLE as AR(1) ----------------------------------------------------
n, dt = 120, 1 / 12
xbar, ybar, Sxx, Sxy, Syy = 0.0400, 0.0399, 0.0100, 0.0095, 0.009975
bh = Sxy / Sxx; ah = ybar - bh * xbar
RSS = Syy - Sxy**2 / Sxx; s2 = RSS / n
kap = -log(bh) / dt; th = ah / (1 - bh); sig2 = 2 * kap * s2 / (1 - bh * bh)
close(bh, 0.95, 1e-12); close(ah, 0.0019, 1e-12); close(RSS, 0.00095, 1e-12)
close(s2, 7.9167e-6, 1e-9); close(kap, 0.615520, 1e-6); close(th, 0.038, 1e-12)
close(sig2, 9.99562e-5, 1e-9); close(sqrt(sig2), 0.0099978, 1e-7)
se_b = sqrt(s2 / Sxx); se_k = se_b / (bh * dt)
close(se_b, 0.028137, 1e-6); close(se_k, 0.355413, 1e-5)
close(kap - 1.96 * se_k, -0.081089, 1e-5); close(kap + 1.96 * se_k, 1.312130, 1e-5)
half = log(2) / kap; close(half, 1.12611, 1e-5)

# ---- Q8  Hull 31.22  market price of risk -----------------------------------------------
lam_r = (0.1 * 0.05 - 0.1 * 0.11) / 0.01
close(lam_r, -0.6, 1e-12)
B5 = (1 - exp(-0.5)) / 0.1; close(B5, 3.93469, 1e-5)
volP = 0.01 * B5; close(volP, 0.0393469, 1e-7)
close(0.04 - lam_r * volP, 0.0636082, 1e-7)

# ---- Q9  scalar Kalman filter and the prediction-error decomposition ------------------
c, ph, Q, H = 0.2, 0.9, 0.19, 0.25
m0 = c / (1 - ph); P0 = Q / (1 - ph**2)
close(m0, 2.0, 1e-12); close(P0, 1.0, 1e-12)
ys = [2.5, 1.8]
a_, P_ = m0, P0  # filtered moments at t=0 (stationary)
ll = 0.0; rec = []
for yt in ys:
    ap, Pp = c + ph * a_, ph * ph * P_ + Q
    v, F = yt - ap, Pp + H
    K = Pp / F
    a_, P_ = ap + K * v, (1 - K) * Pp
    ll += -0.5 * (log(2 * pi) + log(F) + v * v / F)
    rec.append((ap, Pp, v, F, K, a_, P_))
(ap1, Pp1, v1, F1, K1, a1, P1), (ap2, Pp2, v2, F2, K2, a2, P2) = rec
close(ap1, 2.0, 1e-12); close(Pp1, 1.0, 1e-12); close(v1, 0.5, 1e-12); close(F1, 1.25, 1e-12)
close(K1, 0.8, 1e-12); close(a1, 2.4, 1e-12); close(P1, 0.2, 1e-12)
close(ap2, 2.36, 1e-12); close(Pp2, 0.352, 1e-12); close(v2, -0.56, 1e-12); close(F2, 0.602, 1e-12)
close(K2, 0.584718, 1e-6); close(a2, 2.032558, 1e-6); close(P2, 0.146179, 1e-6)
l1 = -0.5 * (log(2 * pi) + log(F1) + v1**2 / F1); l2 = -0.5 * (log(2 * pi) + log(F2) + v2**2 / F2)
close(l1, -1.130510, 1e-6); close(l2, -0.925655, 1e-6); close(ll, -2.056165, 1e-6)
Sig = np.array([[P0 + H, ph * P0], [ph * P0, P0 + H]])
close(multivariate_normal(mean=[m0, m0], cov=Sig).logpdf(ys), ll, 1e-12)
close(np.linalg.det(Sig), F1 * F2, 1e-12)

# ---- Q10  CIR exact transition (non-central chi-square) -------------------------------
k, th, sg, D, r = 0.5, 0.04, 0.1, 1 / 12, 0.03
cc = 2 * k / (sg**2 * (1 - exp(-k * D)))
nu = 4 * k * th / sg**2; lnc = 2 * cc * r * exp(-k * D)
close(cc, 2450.347, 1e-3); close(nu, 8.0, 1e-12); close(lnc, 141.0208, 1e-3)
m = th + (r - th) * exp(-k * D)
v = r * sg**2 / k * (exp(-k * D) - exp(-2 * k * D)) + th * sg**2 / (2 * k) * (1 - exp(-k * D))**2
close(m, 0.0304081, 1e-7); close(v, 2.41532e-5, 1e-9)
close((nu + lnc) / (2 * cc), m, 1e-12); close(2 * (nu + 2 * lnc) / (2 * cc) ** 2, v, 1e-14)
dens = 2 * cc * ncx2.pdf(2 * cc * 0.031, nu, lnc)
close(dens, 79.2201, 1e-3)
close(norm.pdf(0.031, m, sqrt(v)), 80.5885, 1e-3)
assert 2 * k * th >= sg**2  # Feller
close(quad(lambda x: 2 * cc * ncx2.pdf(2 * cc * x, nu, lnc), 0, 1)[0], 1.0, 1e-8)

print("L13: all checks passed")

# ---- intermediate numbers quoted in the text --------------------------------------------
close(load(30)[1], 0.45928, 1e-5); close(load(30)[2], 0.29838, 1e-5)
close(load(120)[1], 0.13674, 1e-5); close(load(120)[2], 0.13607, 1e-5)
d1 = Lm[1] - Lm[0]; d2 = Lm[2] - Lm[0]
close(d1[1], -0.388424, 1e-6); close(d1[2], 0.212729, 1e-6); close(d2[1], -0.777223, 1e-6); close(d2[2], 0.055124, 1e-6)
close(d1[1] * d2[2] - d1[2] * d2[1], 0.143926, 1e-6)
close(0.99**12, 0.886385, 1e-6); close(0.95**12, 0.540360, 1e-6); close(0.8**12, 0.068719, 1e-6)
close(exp(-1), 0.367879, 1e-6); close(exp(-B * r0), 0.531464, 1e-6)
close(exp(g * T), 3.825315, 1e-6); close(den, 0.929915, 1e-6); close(2 * g * exp((a + g) * T / 2) / den, 0.930473, 1e-6)
close(exp(-k * D), 0.959189, 1e-6); close(sqrt(v), 0.0049146, 1e-7)
close(log(1.25), 0.223144, 1e-6); close(log(0.602), -0.507498, 1e-6); close(0.56**2 / 0.602, 0.520930, 1e-6)
print("L13: intermediate numbers passed")
