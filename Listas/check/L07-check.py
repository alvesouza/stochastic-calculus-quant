"""L07 check: reproduces and asserts every number in lista-L07-monte-carlo-greeks.tex.

Run: python Listas/check/L07-check.py   (deterministic: closed forms + seeded MC confirmations)
"""
from math import exp, log, sqrt, pi
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import norm

N, phi = norm.cdf, norm.pdf


def close(a, b, tol):
    assert abs(a - b) <= tol, (a, b, tol)


def bs(S0, K, r, s, T):
    u = s * sqrt(T)
    d1 = (log(S0 / K) + (r + s * s / 2) * T) / u
    d2 = d1 - u
    return d1, d2, S0 * N(d1) - K * exp(-r * T) * N(d2)


def call_moments(S0, K, r, s, T):
    """E[(S_T-K)^+], E[((S_T-K)^+)^2], E[(S_T-K)^+ S_T] (undiscounted) under GBM."""
    d1, d2, _ = bs(S0, K, r, s, T)
    u = s * sqrt(T)
    ES1 = S0 * exp(r * T) * N(d1)                    # E[S_T 1{S_T>K}]
    ES2 = S0**2 * exp((2 * r + s * s) * T) * N(d1 + u)  # E[S_T^2 1{S_T>K}]
    P = N(d2)
    return ES1 - K * P, ES2 - 2 * K * ES1 + K * K * P, ES2 - K * ES1


# ======================= Q1  Hull 21.8: stratified estimate of pi ======================
mid = (np.arange(10) + 0.5) / 10
X, Y = np.meshgrid(mid, mid)
inside = ((X - .5)**2 + (Y - .5)**2 < .25).sum()
assert inside == 80
pi_strat = 4 * inside / 100
close(pi_strat, 3.20, 1e-12)
var1 = pi * (4 - pi)                                 # per-trial variance of 4*1{in}
close(var1, 2.6968, 1e-4); close(sqrt(var1), 1.6422, 1e-4); close(sqrt(var1 / 100), 0.1642, 1e-4)
close(3.04 - 1.96 * 0.169, 2.71, 0.005); close(3.04 + 1.96 * 0.169, 3.37, 0.005)


def cell_area(x0, x1, y0, y1):
    def L(x):
        h = sqrt(max(.25 - (x - .5)**2, 0.))
        return max(0., min(y1, .5 + h) - max(y0, .5 - h))
    return quad(L, x0, x1, limit=200, epsabs=1e-13)[0]


p = np.array([[cell_area(i / 10, (i + 1) / 10, j / 10, (j + 1) / 10) * 100 for j in range(10)]
              for i in range(10)])
close(p.sum() / 100, pi / 4, 1e-9)
n_full, n_empty = int((p > 1 - 1e-12).sum()), int((p < 1e-12).sum())
assert (n_full, n_empty, 100 - n_full - n_empty) == (60, 12, 28), (n_full, n_empty)
var_jit = 16 / 100**2 * (p * (1 - p)).sum()          # variance of the jittered estimate
se_jit = sqrt(var_jit)
close(se_jit, 0.0843, 1e-4)
close((sqrt(var1 / 100) / se_jit)**2, 3.79, 0.01)    # variance-reduction factor
rng = np.random.default_rng(821)
R = 20000
U = rng.random((R, 10, 10, 2))
xs = (np.arange(10)[None, :, None] + U[..., 0]) / 10
ys = (np.arange(10)[None, None, :] + U[..., 1]) / 10
est = 4 * ((xs - .5)**2 + (ys - .5)**2 < .25).mean(axis=(1, 2))
close(est.mean(), pi, 0.003); close(est.std(), se_jit, 0.002)
print(f"Q1  grid pi={pi_strat:.2f}  crude sd/trial={sqrt(var1):.4f} se={sqrt(var1/100):.4f}  "
      f"cells full/empty/cut={n_full}/{n_empty}/{100-n_full-n_empty}  jitter se={se_jit:.4f}  "
      f"factor={(sqrt(var1/100)/se_jit)**2:.2f}  [MC mean {est.mean():.4f} sd {est.std():.4f}]")

# ======================= Q2  Hull 21.24: Cholesky for three normals ===================
r12, r13, r23 = 0.5, 0.3, 0.2
a21, a22 = r12, sqrt(1 - r12**2)
a31, a32 = r13, (r23 - r12 * r13) / sqrt(1 - r12**2)
a33 = sqrt(1 - a31**2 - a32**2)
det = 1 - r12**2 - r13**2 - r23**2 + 2 * r12 * r13 * r23
close(a33**2, det / (1 - r12**2), 1e-14)
A = np.array([[1, 0, 0], [a21, a22, 0], [a31, a32, a33]])
C = np.array([[1, r12, r13], [r12, 1, r23], [r13, r23, 1]])
assert np.allclose(A @ A.T, C) and np.allclose(np.linalg.cholesky(C), A)
close(a22, 0.866025, 1e-6); close(a32, 0.057735, 1e-6); close(a33, 0.952190, 1e-6); close(det, 0.68, 1e-12)
close(1 - .9**2 - .9**2 - 0 + 0, -0.62, 1e-12)        # rho12=rho13=0.9, rho23=0 inconsistent
eps = rng.standard_normal((10**6, 3)) @ A.T
assert np.allclose(np.corrcoef(eps.T), C, atol=3e-3)
print(f"Q2  a22={a22:.6f} a32={a32:.6f} a33={a33:.6f} det={det:.2f}")

# ======================= Q4  Hull 21.22: antithetic for Table 21.2 ====================
S0, K, r, s, T = 50., 50., .05, .3, .5
d1, d2, c = bs(S0, K, r, s, T)
close(d1, 0.2239, 1e-4); close(d2, 0.0118, 1e-4); close(c, 4.817, 5e-4)
u, m, D = s * sqrt(T), (r - s * s / 2) * T, exp(-r * T)
_, E2, _ = call_moments(S0, K, r, s, T)
varY = D * D * E2 - c * c
Pboth = 2 * N(d2) - 1                                # P(-d2 < Z < d2)
ES_both = S0 * exp(r * T) * (N(d2 - u) - N(-d1))     # E[S(Z) 1{both ITM}] = E[S(-Z) 1{...}]
EYY = D * D * (S0**2 * exp(2 * m) * Pboth - 2 * K * ES_both + K * K * Pboth)
cov = EYY - c * c
rho = cov / varY
var_anti = (varY + cov) / 2
close(sqrt(varY), 7.4270, 1e-4); close(EYY, 0.0000934, 1e-7); close(cov, -23.2076, 1e-4)
close(rho, -0.4207, 1e-4); close(sqrt(var_anti), 3.9970, 1e-4)
close(1 + rho, 0.5793, 1e-4)
se_crude, se_anti = sqrt(varY / 1000), sqrt(var_anti / 1000)
close(se_crude, 0.2349, 1e-4); close(se_anti, 0.1264, 1e-4)
close(sqrt(varY / 2000), 0.1661, 1e-4); close(1 / (1 + rho), 1.73, 0.005)
Z = rng.standard_normal(10**6)
ST = lambda z: S0 * np.exp(m + u * z)
Ya, Yb = D * np.maximum(ST(Z) - K, 0), D * np.maximum(ST(-Z) - K, 0)
close(Ya.std(), sqrt(varY), 0.02); close(np.corrcoef(Ya, Yb)[0, 1], rho, 3e-3)
close(((Ya + Yb) / 2).mean(), c, 0.01)
print(f"Q4  d1={d1:.4f} d2={d2:.4f} c={c:.4f} sdY={sqrt(varY):.4f} E[YY~]={EYY:.6f} cov={cov:.4f} "
      f"rho={rho:.4f} sd_pair={sqrt(var_anti):.4f} se1000 crude={se_crude:.4f} anti={se_anti:.4f}")

# ======================= Common Greeks parameters =======================================
S0, K, r, s, T = 100., 100., .03, .2, 1.
d1, d2, c = bs(S0, K, r, s, T)
u, m, D = s * sqrt(T), (r - s * s / 2) * T, exp(-r * T)
close(d1, 0.25, 1e-12); close(d2, 0.05, 1e-12)
close(c, 9.4134, 1e-4); d2f_ = lambda S: (log(S / K) + (r - s * s / 2) * T) / u
delta, gamma, vega = N(d1), phi(d1) / (S0 * u), S0 * sqrt(T) * phi(d1)
close(delta, 0.5987, 1e-4); close(gamma, 0.019333, 1e-6); close(vega, 38.6668, 1e-4)
dig = D * N(d2)
ddig = D * phi(d2) / (S0 * u)
vdig = -D * phi(d2) * d1 / s
close(dig, 0.5046, 1e-4)
close(ddig, 0.019333, 1e-6)
print(f"    c={c:.4f} delta={delta:.4f} gamma={gamma:.6f} vega={vega:.4f} dig={dig:.4f} "
      f"ddig={ddig:.6f} vdig={vdig:.4f}")
rng = np.random.default_rng(7)
n = 10**6
Z = rng.standard_normal(n)
G = np.exp(m + u * Z)                                # S_T / S0
ST = S0 * G

# ======================= Q5  control variate with X = e^{-rT} S_T ======================
E1, E2, ESX = call_moments(S0, K, r, s, T)
varY = D * D * E2 - c * c
varX = S0**2 * (exp(s * s * T) - 1)
covXY = D * D * ESX - c * S0
beta = covXY / varX
rhoXY = covXY / sqrt(varX * varY)
close(sqrt(varY), 14.1109, 1e-4); close(sqrt(varX), 20.2017, 1e-4); close(covXY, 259.9083, 1e-4)
close(beta, 0.6369, 1e-4); close(rhoXY, 0.9118, 1e-4); close(1 - rhoXY**2, 0.1687, 1e-4)
close(1 / (1 - rhoXY**2), 5.93, 0.005)
Yc = D * np.maximum(ST - K, 0); Xc = D * ST
close(np.cov(Yc, Xc)[0, 1] / Xc.var(), beta, 3e-3)
Ycv = Yc - beta * (Xc - S0)
close(Ycv.var() / Yc.var(), 1 - rhoXY**2, 3e-3); close(Ycv.mean(), c, 0.02)
print(f"Q5  sdY={sqrt(varY):.4f} sdX={sqrt(varX):.4f} cov={covXY:.4f} beta={beta:.4f} "
      f"rho={rhoXY:.4f} 1-rho2={1-rhoXY**2:.4f}  [MC ratio {Ycv.var()/Yc.var():.4f}]")

# ======================= Q6  FD delta of the call: bias, variance, optimal h ===========
V3 = -gamma / S0 * (1 + d1 / u)                      # third S0-derivative of the BS call
close(V3, -0.0004350, 1e-7)
a = V3 / 6
call = lambda S: bs(S, K, r, s, T)[2]
for h in (0.5, 1., 2.):
    fd = (call(S0 + h) - call(S0 - h)) / (2 * h)
    close(fd - delta, a * h * h, 2e-6 * h**4)       # bias = a h^2 + O(h^4)
sY2 = varY
hstar = lambda n: (sY2 / (4 * a * a * n))**(1 / 6)
rmse_ind = lambda h, n: sqrt(a * a * h**4 + sY2 / (2 * n * h * h))
close(hstar(10**6), 4.5997, 1e-4); close(rmse_ind(hstar(10**6), 10**6), 0.002657, 1e-6)
spw2 = exp(s * s * T) * N(d1 + u) - delta**2         # variance of the pathwise delta
close(spw2, 0.3427, 1e-4); close(sqrt(spw2 / 10**6), 0.000585, 1e-6)
close(a * hstar(10**6)**2, -0.00153, 1e-5); close((rmse_ind(hstar(10**6), 10**6) / sqrt(spw2 / 10**6))**2, 20.6, 0.1)
# CRN: Var of the difference quotient at h=1 by MC, close to the pathwise variance
h = 1.
DQ = D * (np.maximum((S0 + h) * G - K, 0) - np.maximum((S0 - h) * G - K, 0)) / (2 * h)
# exact Var of the CRN difference quotient at h=1 (quadrature over z)
lo, hi = -d2f_(S0 + h), -d2f_(S0 - h)        # z-thresholds: (S0+h)G=K and (S0-h)G=K
g = lambda z: exp(m + u * z)
q = lambda z: D * ((S0 + h) * g(z) - K) / (2 * h)
M1 = quad(lambda z: q(z) * phi(z), lo, hi)[0] + quad(lambda z: D * g(z) * phi(z), hi, 12)[0]
M2 = quad(lambda z: q(z)**2 * phi(z), lo, hi)[0] + quad(lambda z: (D * g(z))**2 * phi(z), hi, 12)[0]
var_crn1 = M2 - M1 * M1
close(M1, (call(S0 + h) - call(S0 - h)) / 2, 1e-9)
close(var_crn1, 0.3364, 1e-4); close(DQ.var(), var_crn1, 2e-3)
Dind = D * (np.maximum((S0 + h) * G - K, 0)
            - np.maximum((S0 - h) * np.exp(m + u * rng.standard_normal(n)) - K, 0)) / (2 * h)
close(Dind.var(), sY2 / (2 * h * h), 1.5)
print(f"Q6  V'''={V3:.7f} a={a:.3e} h*(1e6)={hstar(10**6):.4f} rmse*={rmse_ind(hstar(10**6),10**6):.6f} "
      f"var_pw={spw2:.4f} se_pw={sqrt(spw2/1e6):.6f}  [exact var CRN h=1 {var_crn1:.4f}, MC {DQ.var():.4f}; indep {Dind.var():.1f}"
      f" vs {sY2/2:.1f}]")

# ======================= Q7  CRN with a digital payoff ================================
d2f = lambda S: (log(S / K) + m) / u
digp = lambda S: D * N(d2f(S))
h = 0.5
ph = N(d2f(S0 + h)) - N(d2f(S0 - h))
var_dq = D * D * ph * (1 - ph) / (4 * h * h)
close(ph, 0.0199204, 1e-7); close(var_dq, 0.0183866, 1e-7)
close(D * ddig / (2 * h), 0.0187620, 1e-7)             # leading-order O(1/h) term
close(sqrt(var_dq / 10**6), 0.0001356, 1e-7)
DQd = D * ((S0 + h) * G > K) - D * ((S0 - h) * G > K)
DQd = DQd / (2 * h)
close(DQd.var(), var_dq, 3e-4); close(DQd.mean(), (digp(S0 + h) - digp(S0 - h)) / (2 * h), 3e-4)
# bias constant: third derivative of the digital price (analytic, checked against a FD stencil)


def Vd3(S):
    x = d2f(S)
    return -D * phi(x) / (S**3 * u) * ((1 / u - x - x * x / u) / u - 2 - 2 * x / u)


hh = 0.05
st = (digp(S0 + 2 * hh) - 2 * digp(S0 + hh) + 2 * digp(S0 - hh) - digp(S0 - 2 * hh)) / (2 * hh**3)
close(Vd3(S0), st, 1e-8)
ad = Vd3(S0) / 6
close(Vd3(S0), -0.0000429, 1e-7)
close(2 + 3 * d2 / u + (d2 * d2 - 1) / u**2, -22.19, 0.005)
bd = D * ddig / 2                                     # Var(DQ) ~ bd / h
hd = (bd / (4 * ad * ad * 10**6))**(1 / 5)
close(hd, 2.15, 0.01)
close(sqrt(ad * ad * hd**4 + bd / (10**6 * hd)), 0.0000739, 1e-7)
print(f"Q7  p_h={ph:.7f} var={var_dq:.7f} lead={D*ddig/(2*h):.7f} se={sqrt(var_dq/1e6):.7f} "
      f"Vd'''={Vd3(S0):.3e} h*={hd:.2f} rmse*={sqrt(ad*ad*hd**4+bd/(1e6*hd)):.7f} [MC var {DQd.var():.6f}]")

# ======================= Q8  pathwise delta and vega of the call =======================
pw_d = D * (ST > K) * G
pw_v = D * (ST > K) * ST * (sqrt(T) * Z - s * T)
close(pw_d.mean(), delta, 2e-3); close(pw_v.mean(), vega, 0.1)
close(pw_d.var(), spw2, 2e-3)
# E[S_T Z 1{Z>-d2}] = S0 e^{rT} [u N(d1) + phi(d1)]
lhs = quad(lambda z: S0 * exp(m + u * z) * z * phi(z), -d2, 12)[0]
close(lhs, S0 * exp(r * T) * (u * N(d1) + phi(d1)), 1e-9)
print(f"Q8  MC pathwise delta {pw_d.mean():.4f} (exact {delta:.4f})  vega {pw_v.mean():.3f} (exact {vega:.4f})")

# ======================= Q9  likelihood-ratio scores ===================================
sc_d = Z / (S0 * u)
sc_v = (Z * Z - 1) / s - Z * sqrt(T)
sc_g = (Z * Z - 1 - Z * u) / (S0**2 * u * u)
for sc in (sc_d, sc_v, sc_g):
    close(sc.mean() / sc.std(), 0, 3e-3)
dg = (ST > K).astype(float)
close((D * dg * sc_d).mean(), ddig, 3e-4)
close((D * dg * sc_v).mean(), vdig, 0.01)
close(vdig, -0.4833, 1e-4)
cg = D * np.maximum(ST - K, 0)
close((cg * sc_g).mean(), gamma, 1e-3)
close((cg * sc_d).mean(), delta, 5e-3)
close((cg * sc_v).mean(), vega, 0.5)
# vega of the digital, analytic d/dsigma of e^{-rT} N(d2)
eps_ = 1e-6
close((bs(S0, K, r, s + eps_, T)[1] - bs(S0, K, r, s - eps_, T)[1]) / (2 * eps_) * phi(d2) * D, vdig, 1e-7)
# LR delta of the digital: closed-form variance
var_lr_dig = D * D * (N(d2) - d2 * phi(d2)) / (S0 * u)**2 - ddig**2
close(var_lr_dig, 0.0008035, 1e-7)
close((D * dg * sc_d).var(), var_lr_dig, 3e-6)
close(var_dq / var_lr_dig, 22.88, 0.01)
print(f"Q9  ddig={ddig:.6f} vdig={vdig:.4f} var LR dig delta={var_lr_dig:.4e} "
      f"ratio FD-CRN(h=.5)/LR={var_dq/var_lr_dig:.1f}  [MC LR gamma {(cg*sc_g).mean():.5f}]")

# ======================= Q10 pathwise failure, mixed gamma =============================
mixed = D * (ST > K) * ST / S0**2 * (Z / u - 1)
close(mixed.mean(), gamma, 3e-4)
e = quad(lambda z: S0 * exp(m + u * z) * (z / u - 1) * phi(z), -d2, 12)[0] * D / S0**2
close(e, gamma, 1e-10)
# variance of the mixed estimator: E[...^2] via the 2u-tilt; W ~ N(0,1), c' = -(d1+u)
cp = -(d1 + u)
EW0, EW1, EW2 = N(d1 + u), phi(cp), cp * phi(cp) + N(d1 + u)
E2m = D * D * exp((2 * r + s * s) * T) / S0**2 * (EW0 + 2 * EW1 / u + EW2 / u**2)
var_mixed = E2m - gamma**2
close(mixed.var(), var_mixed, 2e-5)
lr_g = cg * sc_g
close(var_mixed, 0.001402, 1e-6)
E2lr = quad(lambda z: (D * max(S0 * exp(m + u * z) - K, 0) * (z * z - 1 - z * u) / (S0 * u)**2)**2 * phi(z),
            -d2, 14)[0]
var_lrg = E2lr - gamma**2
close(var_lrg, 0.01788, 1e-5); close(var_lrg / var_mixed, 12.75, 0.01); close(lr_g.var(), var_lrg, 5e-4)
print(f"Q10 mixed gamma MC {mixed.mean():.5f} (exact {gamma:.6f}) var={var_mixed:.6f} "
      f"LR gamma var={var_lrg:.5f} [MC {mixed.var():.6f}, {lr_g.var():.5f}]")

# ======================= Q11 importance sampling for a deep-OTM digital ================
K2 = 200.
cK = (log(K2 / S0) - m) / u                          # digital pays iff Z > cK
close(cK, 3.4157, 1e-4)
p = N(-cK)
close(p, 3.181e-4, 1e-7)
price = D * p
close(price, 3.087e-4, 1e-7)
rel_crude = sqrt((1 - p) / (10**5 * p))
close(rel_crude, 0.1773, 1e-4)
m2 = lambda mu: exp(mu * mu) * N(-cK - mu)            # E_mu[(1{Z>c} w)^2]
mills = lambda x: phi(x) / N(-x)
mu_star = brentq(lambda mu: 2 * mu - mills(mu + cK), 0., 10.)
close(mu_star, 3.5538, 1e-4)
for mu in (cK, mu_star):
    vr = (p - p * p) / (m2(mu) - p * p)
    print(f"    mu={mu:.4f}: second moment={m2(mu):.4e} var={m2(mu)-p*p:.4e} VR factor={vr:.1f} "
          f"rel err n=1e5 {sqrt((m2(mu)-p*p)/1e5)/p:.5f}")
close((p - p * p) / (m2(cK) - p * p), 816.9, 0.1)
close((p - p * p) / (m2(mu_star) - p * p), 827.0, 0.1)
close(sqrt((m2(mu_star) - p * p) / 1e5) / p, 0.00617, 1e-5)
close(m2(cK), 4.9037e-7, 1e-11); close(m2(mu_star), 4.8562e-7, 1e-11); close(p * (1 - p), 3.1795e-4, 1e-8)
close(sqrt((m2(cK) - p * p) / 1e5) / p, 0.00620, 1e-5)
assert m2(mu_star) < m2(cK) < m2(0) and abs(m2(0) - p) < 1e-15
rng = np.random.default_rng(11)
Zi = rng.standard_normal(10**5) + mu_star
Wi = (Zi > cK) * np.exp(-mu_star * Zi + mu_star**2 / 2)
close(Wi.mean(), p, 4 * Wi.std() / sqrt(10**5))
close(Wi.var(), m2(mu_star) - p * p, 0.05 * (m2(mu_star) - p * p))
print(f"Q11 c={cK:.4f} p={p:.4e} price={price:.4e} crude rel err(1e5)={rel_crude:.4f} mu*={mu_star:.4f} "
      f"[MC IS {Wi.mean():.4e}]")
print("all L07 checks passed")
