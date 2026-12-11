"""L14 (short-rate, HJM and LMM models): reproduces and asserts every number in the answer key.

Run: python Listas/check/L14-check.py   (deterministic; Monte Carlo cross-checks use fixed seeds)
"""
from math import exp, log, sqrt
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

N = norm.cdf
SHOW = False


def close(a, b, tol=5e-5):
    if SHOW:
        print(round(float(a), 8), b)
    assert abs(a - b) <= tol, (a, b)


# ---- Q1  Hull 29.5  Black caplet ---------------------------------------------------------
L, dlt, F, K, s, tk = 1000, 0.25, 0.12, 0.13, 0.12, 1.25
P = exp(-0.115 * 1.5)
d1 = (log(F / K) + s * s * tk / 2) / (s * sqrt(tk)); d2 = d1 - s * sqrt(tk)
cpl = L * dlt * P * (F * N(d1) - K * N(d2))
close(P, 0.841558, 1e-6); close(d1, -0.529521, 1e-6); close(d2, -0.663685, 1e-6)
close(N(d1), 0.298222, 1e-6); close(N(d2), 0.253446, 1e-6)
close(cpl, 0.5972, 1e-4)

# ---- Q3  Hull 29.23  receiver swaption -------------------------------------------------
A = sum(1.08 ** -i for i in range(5, 10))
Fs = (1.08 ** -4 - 1.08 ** -9) / A
close(A, 2.934761, 1e-6); close(Fs, 0.08, 1e-12)
Ks, sg, T = 0.076, 0.25, 4.0
d1 = (log(Fs / Ks) + sg * sg * T / 2) / (sg * sqrt(T)); d2 = d1 - sg * sqrt(T)
close(d1, 0.352587, 1e-6); close(d2, -0.147413, 1e-6)
close(N(-d1), 0.362199, 1e-6); close(N(-d2), 0.558597, 1e-6)
rec = 1e6 * A * (Ks * N(-d2) - Fs * N(-d1))
close(rec, 39553.09, 0.01)
pay = 1e6 * A * (Fs * N(d1) - Ks * N(d2))
close(pay - rec, 1e6 * A * (Fs - Ks), 1e-6)   # payer - receiver = forward swap
close(pay, 51292.13, 0.01)


# ---- Q4  Hull 31.11  HW zero-coupon bond call -------------------------------------------
def zbc(L, K, P0T, P0s, a, sig, T, s_):
    sp = sig / a * (1 - exp(-a * (s_ - T))) * sqrt((1 - exp(-2 * a * T)) / (2 * a))
    h = log(L * P0s / (P0T * K)) / sp + sp / 2
    return L * P0s * N(h) - K * P0T * N(h - sp), sp, h


c, sp, h = zbc(100, 68, exp(-0.1), exp(-0.5), 0.08, 0.01, 1.0, 5.0)
close(sp, 0.032907, 1e-6); close(h, -0.419249, 1e-6); close(c, 0.4390, 1e-4)
close(exp(-0.1), 0.904837, 1e-6); close(exp(-0.5), 0.606531, 1e-6)

# ---- Q5  Hull 31.12  HW coupon-bond option by Jamshidian ---------------------------------
a, sig = 0.05, 0.015
R = 2 * log(1.03)
P0 = lambda t: exp(-R * t)
B = lambda t, T: (1 - exp(-a * (T - t))) / a
lnA = lambda t, T: log(P0(T) / P0(t)) + B(t, T) * R - sig**2 / (4 * a**3) * (exp(-a * T) - exp(-a * t))**2 * (exp(2 * a * t) - 1)
Pt = lambda r, t, T: np.exp(lnA(t, T) - B(t, T) * r)
T0 = 2.1
close(R, 0.059118, 1e-6)
close(exp(lnA(T0, 2.5)), 0.999732, 1e-6); close(exp(lnA(T0, 3.0)), 0.998656, 1e-6)
close(B(T0, 2.5), 0.396027, 1e-6); close(B(T0, 3.0), 0.880050, 1e-6)
rs = brentq(lambda r: 2.5 * Pt(r, T0, 2.5) + 102.5 * Pt(r, T0, 3.0) - 99, -1, 1)
close(rs, 0.066244, 1e-6)
K1, K2 = 2.5 * Pt(rs, T0, 2.5), 102.5 * Pt(rs, T0, 3.0)
close(K1, 2.434614, 1e-6); close(K2, 96.565386, 1e-6); close(K1 + K2, 99.0, 1e-9)
c1, sp1, h1 = zbc(2.5, K1, P0(T0), P0(2.5), a, sig, T0, 2.5)
c2, sp2, h2 = zbc(102.5, K2, P0(T0), P0(3.0), a, sig, T0, 3.0)
close(P0(T0), 0.883250, 1e-6); close(P0(2.5), 0.862609, 1e-6); close(P0(3.0), 0.837484, 1e-6)
close(sp1, 0.008176, 1e-6); close(sp2, 0.018168, 1e-6); close(h1, 0.353374, 1e-5); close(h2, 0.363366, 1e-5)
close(c1, 0.010523, 1e-6); close(c2, 0.934074, 1e-5); close(c1 + c2, 0.944596, 1e-5)
# Monte Carlo check of the HW coupon-bond call (exact simulation of r at 2.1 under the T0-forward measure)
rng = np.random.default_rng(14)
vr = sig**2 / (2 * a) * (1 - exp(-2 * a * T0))
f0 = R  # flat curve: f(0,t) = R
alpha = f0 + sig**2 / (2 * a**2) * (1 - exp(-a * T0))**2
# under Q^{T0}: E[r(T0)] = alpha - sig^2/a^2 * (1-e^{-aT0}) * ... use risk-neutral sim with discounting instead
nsteps, npath = 210, 200_000
dt = T0 / nsteps
x = np.zeros(npath); I = np.zeros(npath)
th = lambda t: a * R + sig**2 / (2 * a) * (1 - exp(-2 * a * t))   # theta(t) for a flat curve
r = np.full(npath, R)
for i in range(nsteps):
    t = i * dt
    z = rng.standard_normal(npath)
    rn = r + (th(t) - a * r) * dt + sig * sqrt(dt) * z
    I += 0.5 * (r + rn) * dt
    r = rn
payoff = np.maximum(2.5 * Pt(r, T0, 2.5) + 102.5 * Pt(r, T0, 3.0) - 99, 0)
mc = np.mean(np.exp(-I) * payoff)
close(mc, 0.9446, 0.01)

# ---- Q6  Hull 31.14  HW trinomial tree ---------------------------------------------------
a, sig, dt, Rf = 0.05, 0.015, 1.0, 0.10
dR = sig * sqrt(3 * dt); close(dR, 0.025981, 1e-6)
jmax = int(np.floor(0.184 / (a * dt))) + 1; assert jmax == 4
prob = lambda j: (1 / 6 + 0.5 * (a * a * j * j * dt * dt - a * j * dt), 2 / 3 - a * a * j * j * dt * dt,
                  1 / 6 + 0.5 * (a * a * j * j * dt * dt + a * j * dt))
close(prob(1)[0], 0.142917, 1e-6); close(prob(1)[1], 0.664167, 1e-6); close(prob(1)[2], 0.192917, 1e-6)
close(prob(2)[0], 0.121667, 1e-6); close(prob(2)[1], 0.656667, 1e-6); close(prob(2)[2], 0.221667, 1e-6)
Pz = lambda T: exp(-Rf * T)
alpha = [Rf]
Q = {0: 1.0}
for m in range(2):
    # forward induction to level m+1
    newQ = {}
    for k, q in Q.items():
        pu, pm, pd = prob(k)
        disc = exp(-(alpha[m] + k * dR) * dt)
        for jj, pp in ((k + 1, pu), (k, pm), (k - 1, pd)):
            newQ[jj] = newQ.get(jj, 0.0) + q * pp * disc
    Q = newQ
    alpha.append((log(sum(q * exp(-j * dR * dt) for j, q in Q.items())) - log(Pz(m + 2))) / dt)
    if m == 0:
        close(Q[1], 0.150806, 1e-6); close(Q[0], 0.603224, 1e-6); close(Q[-1], 0.150806, 1e-6)
close(alpha[1], 0.100113, 1e-6); close(alpha[2], 0.100428, 1e-6)
close(alpha[1] + dR, 0.126093, 1e-6); close(alpha[1] - dR, 0.074132, 1e-6)
close(alpha[2] + 2 * dR, 0.152389, 1e-6); close(alpha[2] - 2 * dR, 0.048466, 1e-6)
close(alpha[2] + dR, 0.126409, 1e-6); close(alpha[2] - dR, 0.074447, 1e-6)
close(Q[2], 0.018999, 1e-6); close(Q[1], 0.179255, 1e-6); close(Q[0], 0.416500, 1e-6)
# the tree reprices the 3-year bond
close(sum(q * exp(-(alpha[2] + j * dR) * dt) for j, q in Q.items()), Pz(3), 1e-12)

# ---- Q9  Hull-White theta(t) from a Nelson-Siegel forward curve -------------------------
b0, b1, b2, lam = 0.05, -0.02, 0.01, 0.5
a, sig = 0.1, 0.01
f = lambda t: b0 + b1 * exp(-lam * t) + b2 * lam * t * exp(-lam * t)
fp = lambda t: -lam * b1 * exp(-lam * t) + b2 * lam * exp(-lam * t) * (1 - lam * t)
theta = lambda t: fp(t) + a * f(t) + sig**2 / (2 * a) * (1 - exp(-2 * a * t))
close(theta(0), 0.0180, 1e-10); close(theta(1), 0.011762, 1e-6); close(theta(5), 0.005562, 1e-6)
close(a * b0 + sig**2 / (2 * a), 0.0055, 1e-12)
close(f(0), 0.03, 1e-12); close(f(1), 0.040902, 1e-6); close(f(5), 0.050410, 1e-6)
close(fp(1), 0.007582, 1e-6); close(fp(5), 0.000205, 1e-6)
# P(0,T) from the model equals exp(-int f): Monte Carlo with exact OU for x and the trapezoid integral
rng = np.random.default_rng(9)
Tm, n, M = 5.0, 500, 100_000
dtt = Tm / n
x = np.zeros(M); I = np.zeros(M)
phi = lambda t: f(t) + sig**2 / (2 * a * a) * (1 - exp(-a * t))**2
r_prev = np.full(M, phi(0.0))
for i in range(1, n + 1):
    x = x * exp(-a * dtt) + sig * sqrt((1 - exp(-2 * a * dtt)) / (2 * a)) * rng.standard_normal(M)
    r_new = x + phi(i * dtt)
    I += 0.5 * (r_prev + r_new) * dtt
    r_prev = r_new
from scipy.integrate import quad
P5 = exp(-quad(f, 0, 5)[0]); close(P5, 0.796493, 1e-6)
close(np.mean(np.exp(-I)), P5, 1.5e-3)

# ---- Q10  LMM drifts under the terminal measure -----------------------------------------
Lv = np.array([0.04, 0.045, 0.05]); sv = np.array([0.20, 0.18, 0.16]); tau = 1.0
rho = np.array([[exp(-0.2 * abs(i - j)) for j in range(3)] for i in range(3)])
x = tau * sv * Lv / (1 + tau * Lv)
mu = np.array([-sv[j] * sum(rho[j, k] * x[k] for k in range(j + 1, 3)) for j in range(3)])
close(rho[0, 1], 0.818731, 1e-6); close(rho[0, 2], 0.670320, 1e-6)
close(x[1], 0.0077512, 1e-7); close(x[2], 0.0076190, 1e-7)
close(mu[0], -0.0022906, 1e-7); close(mu[1], -0.0011228, 1e-7); close(mu[2], 0.0, 1e-15)
EL1 = Lv[0] * exp(mu[0] * 1.0); close(EL1, 0.039908, 1e-6)
# Monte Carlo: E^{T4}[L1(T1)] with T1 = 1, log-Euler predictor-corrector, 50 steps
rng = np.random.default_rng(10)
Mp, ns = 200_000, 50; h = 1.0 / ns
C = np.linalg.cholesky(rho)
Ls = np.tile(Lv, (Mp, 1))
def drift(Ls):
    xx = tau * sv * Ls / (1 + tau * Ls)
    out = np.zeros_like(Ls)
    for j in range(3):
        for k in range(j + 1, 3):
            out[:, j] -= sv[j] * rho[j, k] * xx[:, k]
    return out
for _ in range(ns):
    dW = rng.standard_normal((Mp, 3)) @ C.T * sqrt(h)
    m0 = drift(Ls)
    Lp = Ls * np.exp((m0 - 0.5 * sv**2) * h + sv * dW)
    mm = 0.5 * (m0 + drift(Lp))
    Ls = Ls * np.exp((mm - 0.5 * sv**2) * h + sv * dW)
close(Ls[:, 0].mean(), EL1, 2e-4)
close(Ls[:, 2].mean(), 0.05, 2e-4)


# ---- intermediate numbers quoted in the text --------------------------------------------
close(N(-0.419249), 0.337517, 1e-6); close(N(-0.419249 - 0.032907), 0.325578, 1e-6)
close(100 * exp(-0.5) * 0.337517, 20.4714, 1e-4); close(68 * exp(-0.1) * 0.325578, 20.0325, 1e-4)
close(1 - exp(-0.32), 0.273851, 1e-6); close(sqrt((1 - exp(-0.16)) / 0.16), 0.961302, 1e-6)
close(sqrt((1 - exp(-2 * 0.05 * 2.1)) / (2 * 0.05)), 1.376284, 1e-6)
close(exp(-(alpha[1] + dR)), 0.881533, 1e-6); close(exp(-alpha[1]), 0.904736, 1e-6); close(exp(-(alpha[1] - dR)), 0.928549, 1e-6)
close(Q[-1], 0.183964, 1e-6); close(Q[-2], 0.020013, 1e-6)
close(0.0005 * (1 - exp(-0.2)), 0.0000906, 1e-7); close(0.0005 * (1 - exp(-1.0)), 0.000316, 1e-6)
close(0.12 * 0.298222 - 0.13 * 0.253446, 0.0028386, 1e-7); close(1000 * 0.25 * exp(-0.1725), 210.3895, 1e-4)
close(0.076 * 0.558597 - 0.08 * 0.362199, 0.0134775, 1e-7)
print("L14: all checks passed")
