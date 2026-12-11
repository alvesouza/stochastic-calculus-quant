"""L08 check: reproduces and asserts every number in lista-L08-aad.tex.

Run: python Listas/check/L08-check.py   (deterministic: fixed paths, fixed seed 2026 for Q9)
"""
import math
import os
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.stats import norm

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "L08"))
import aad_mc  # noqa: E402
import pitfalls  # noqa: E402

N, phi = norm.cdf, norm.pdf


def close(a, b, tol=5e-7):
    assert abs(a - b) <= tol, (a, b)


def bs(S, K, r, s, T):
    d1 = (math.log(S / K) + (r + 0.5 * s * s) * T) / (s * math.sqrt(T))
    d2 = d1 - s * math.sqrt(T)
    return S * N(d1) - K * math.exp(-r * T) * N(d2), d1, d2


# ---- Q1  y = exp(x1 x2) + x1 at (2, 0.5) ----------------------------------------------
x1, x2 = 2.0, 0.5
v1 = x1 * x2; v2 = math.exp(v1); v3 = v2 + x1
close(v3, 4.718282)
t1 = (x2 * 1 + x1 * 0); t2 = v2 * t1; dy1 = t2 + 1          # seed (1, 0)
s1 = (x2 * 0 + x1 * 1); s2 = v2 * s1; dy2 = s2 + 0          # seed (0, 1)
close(dy1, 2.359141); close(dy2, 5.436564); close(t1, 0.5, 0); close(t2, 1.359141); close(s1, 2.0, 0)
close(v2, 2.718282)
b3 = 1.0; b2 = b3; bx1 = b3; b1 = b2 * v2; bx1 += b1 * x2; bx2 = b1 * x1
close(bx1, dy1, 1e-15); close(bx2, dy2, 1e-15); close(b1, math.e, 1e-15)
lhs = 2.0 * (dy1 * 1 + dy2 * (-1)); rhs = (2.0 * bx1) * 1 + (2.0 * bx2) * (-1)
close(lhs, -6.154845); close(lhs, rhs, 1e-14)
print(f"Q1  y={v3:.6f} grad=({bx1:.6f}, {bx2:.6f}) dot-test={lhs:.6f}")

# ---- Q2  cost counting ----------------------------------------------------------------
n = 50 + 50
assert (n + 1, 2 * n, n, 1) == (101, 200, 100, 1)
n_corr = 50 * 49 // 2
assert n_corr == 1225 and n + n_corr == 1325 and 2 * (n + n_corr) == 2650
assert 2 * n / 4 == 50.0                                      # central FD 200W vs adjoint <= 4W
assert (n + n_corr + 1, 3 * (n + n_corr), 2 * (n + n_corr) / 4) == (1326, 3975, 662.5)
# Jacobian R^n -> R^m: tangent n*3W vs adjoint m*4W -> adjoint cheaper iff 4m < 3n
assert 100 * 3 == 300 and 3 * 4 == 12                         # n=100, m=3
print("Q2  counts ok")

# ---- Q3  adjoint of Black-Scholes ------------------------------------------------------
S, K, r, sig, T = 100.0, 100.0, 0.03, 0.2, 1.0
sq = math.sqrt(T); w1 = math.log(S / K); w2 = sig * sq; w3 = (r + 0.5 * sig * sig) * T
w4 = (w1 + w3) / w2; w5 = w4 - w2; w6 = N(w4); w7 = N(w5); w8 = math.exp(-r * T)
C = S * w6 - K * w8 * w7
close(w4, 0.25, 1e-15); close(w5, 0.05, 1e-15)
close(w6, 0.598706); close(w7, 0.519939); close(w8, 0.970446); close(C, 9.413403)
# reverse sweep
Sb = w6; b6 = S; Kb = -w8 * w7; b8 = -K * w7; b7 = -K * w8
b5 = b7 * phi(w5); b4 = b6 * phi(w4)
rb = b8 * (-T) * w8; Tb = b8 * (-r) * w8
b4 += b5; b2 = -b5
close(b4, 0.0, 1e-12)                                         # S phi(d1) = K e^{-rT} phi(d2)
b1 = b4 / w2; b3 = b4 / w2; b2 += b4 * (-w4 / w2)
Sb += b1 / S; Kb += b1 * (-1 / K)
sigb = b2 * sq + b3 * sig * T; rb += b3 * T; Tb += b3 * (r + 0.5 * sig * sig) + b2 * sig / (2 * sq)
close(S * phi(w4), 38.666812); close(K * w8 * phi(w5), 38.666812)
close(Sb, 0.598706); close(sigb, 38.666812); close(rb, 50.457229)
close(Kb, -0.504572); close(Tb, 5.380398)
h = 1e-5
for j, g in enumerate([Sb, Kb, rb, sigb, Tb]):
    up = [S, K, r, sig, T]; dn = up.copy(); up[j] += h; dn[j] -= h
    close((bs(*up)[0] - bs(*dn)[0]) / (2 * h), g, 1e-5)
print(f"Q3  C={C:.6f} delta={Sb:.6f} dC/dK={Kb:.6f} rho={rb:.6f} vega={sigb:.6f} dC/dT={Tb:.6f}")

# ---- Q4  tape of y = x2 * log(x1 x2 + x1) at (3, 2); memory counts ------------------------
x1, x2 = 3.0, 2.0
v2_ = x1 * x2; v3_ = v2_ + x1; v4_ = math.log(v3_); v5_ = v4_ * x2
close(v5_, 4.394449)
b5_ = 1.0; b4_ = b5_ * x2; bx2 = b5_ * v4_; b3_ = b4_ / v3_
b2_ = b3_; bx1 = b3_; bx1 += b2_ * x2; bx2 += b2_ * x1
close(b3_, 2 / 9, 1e-15); close(bx1, 2 / 3, 1e-15); close(bx2, math.log(9) + 2 / 3, 1e-15)
close(bx2, 2.863891)
assert 6 * 32 == 192
Nst = 252; setup = 8; per = 3 * Nst + 3
assert per == 759 and per * 32 == 24288 and (setup + per) * 32 == 24544
close(per * 10**5 * 32 / 1e9, 2.4288, 1e-12)
# node count with the Q9 tape class: Euler path, set-up 8 nodes, 3 per step + 3 payoff
V, ex_, pos_ = aad_mc.Var, aad_mc.exp, aad_mc.pos
V.tape.clear(); hh = 1 / Nst
X0, rr, ss = V(100.0), V(0.03), V(0.2)
a = rr * hh + 1.0; bvol = ss * math.sqrt(hh); D = ex_(rr * (-1.0))
assert len(V.tape) == setup
X = X0
for zk in np.random.default_rng(1).standard_normal(Nst):
    X = X * (a + bvol * float(zk))
P = D * pos_(X - 100.0)
assert len(V.tape) - setup == per
print(f"Q4  y={v5_:.6f} grad=({bx1:.6f}, {bx2:.6f}) per-path nodes={per}")

# ---- Q5  Euler GBM path, adjoint recursion ---------------------------------------------
X0, K, r, sig, T, Ns = 100.0, 100.0, 0.03, 0.2, 1.0, 4
h = T / Ns; Z = np.array([0.5, -1.0, 1.2, 0.3])


def euler(X0, r, sig):
    f = 1 + r * h + sig * math.sqrt(h) * Z
    X = X0 * np.concatenate([[1.0], np.cumprod(f)])
    return X, f, math.exp(-r * T) * max(X[-1] - K, 0.0)


Xp, f, P = euler(X0, r, sig)
close(f[0], 1.0575, 1e-15); close(f[1], 0.9075, 1e-15); close(f[2], 1.1275, 1e-15); close(f[3], 1.0375, 1e-15)
close(Xp[-1], 112.261713, 1e-6); close(P, 11.899325, 1e-6)
Xb = np.zeros(Ns + 1); Xb[Ns] = math.exp(-r * T) * (Xp[-1] > K)
sb = 0.0; rbar = -T * P
for k in range(Ns - 1, -1, -1):
    sb += Xb[k + 1] * Xp[k] * math.sqrt(h) * Z[k]
    rbar += Xb[k + 1] * Xp[k] * h
    Xb[k] = Xb[k + 1] * f[k]
close(Xb[0], math.exp(-r * T) * Xp[-1] / X0, 1e-15)
close(Xb[0], 1.089439)
for got, want in zip(Xp, [100.0, 105.75, 95.968125, 108.204061, 112.261713]):
    close(got, want, 1e-6)
for got, want in zip(Xb, [1.089439, 1.030202, 1.135209, 1.006837, 0.970446]):
    close(got, want)
close((0.5 * Z / f).sum(), 0.362172); close((h / f).sum(), 0.974582); close(sb, 0.970446 * Xp[-1] * (0.5 * Z / f).sum(), 1e-4)
close(sb, 39.456370, 1e-6); close(rbar, 94.275424, 1e-6)
for k in range(Ns + 1):
    close(Xb[k], math.exp(-r * T) * Xp[-1] / Xp[k], 1e-14)
e = 1e-6
close((euler(X0 + e, r, sig)[2] - euler(X0 - e, r, sig)[2]) / (2 * e), Xb[0], 1e-7)
close((euler(X0, r, sig + e)[2] - euler(X0, r, sig - e)[2]) / (2 * e), sb, 1e-6)
close((euler(X0, r + e, sig)[2] - euler(X0, r - e, sig)[2]) / (2 * e), rbar, 1e-6)
assert 80 * 40**3 == 5_120_000 and 80 * 40**2 == 128_000
print(f"Q5  X4={Xp[-1]:.6f} P={P:.6f} delta={Xb[0]:.6f} vega={sb:.6f} rho={rbar:.6f}  Xbar={np.round(Xb, 6)}")

# ---- Q6  arithmetic Asian on an exact GBM path ------------------------------------------
t = h * np.arange(1, Ns + 1); W = math.sqrt(h) * np.cumsum(Z)


def asian(S0, r, sig, Z=Z):
    S = S0 * np.exp((r - 0.5 * sig * sig) * t + sig * math.sqrt(h) * np.cumsum(Z))
    A = S.mean()
    return S, A, math.exp(-r * T) * max(A - K, 0.0)


S0 = 100.0
Sk, A, P = asian(S0, r, sig)
close(A, 105.169009, 1e-6); close(P, 5.016241, 1e-6)
Ab = math.exp(-r * T) * (A > K)
Sbar = np.zeros(Ns); Sbar[-1] = Ab / Ns
for k in range(Ns - 2, -1, -1):
    Sbar[k] = Ab / Ns + Sbar[k + 1] * Sk[k + 1] / Sk[k]
d_adj = Sbar[0] * Sk[0] / S0
Sprev = np.concatenate([[S0], Sk[:-1]])
v_adj = (Sbar * Sk * (math.sqrt(h) * Z - sig * h)).sum()
r_adj = (Sbar * Sk * h).sum() - T * P
d_cf = Ab * A / S0; v_cf = Ab * (Sk * (W - sig * t)).mean(); r_cf = Ab * (Sk * t).mean() - T * P
close(d_adj, d_cf, 1e-14); close(v_adj, v_cf, 1e-12); close(r_adj, r_cf, 1e-12)
close(d_cf, 1.020608)
for got, want in zip(Sk, [105.390256, 95.599748, 108.058223, 111.627807]):
    close(got, want, 1e-6)
for got, want in zip(Sbar, [0.968408, 0.800127, 0.493237, 0.242611]):
    close(got, want)
close((Sk * (W - sig * t)).sum(), 42.718126, 1e-6); close(v_cf, 10.363904, 1e-6); close(r_cf, 59.717064, 1e-6)
e = 1e-6
close((asian(S0 + e, r, sig)[2] - asian(S0 - e, r, sig)[2]) / (2 * e), d_cf, 1e-7)
close((asian(S0, r, sig + e)[2] - asian(S0, r, sig - e)[2]) / (2 * e), v_cf, 1e-6)
close((asian(S0, r + e, sig)[2] - asian(S0, r - e, sig)[2]) / (2 * e), r_cf, 1e-6)
_, A2, P2 = asian(S0, r, sig, -Z)
assert A2 < K and P2 == 0.0
close(A2, 96.587383, 1e-6)
print(f"Q6  S={np.round(Sk, 6)} A={A:.6f} P={P:.6f} delta={d_cf:.6f} vega={v_cf:.6f} rho={r_cf:.6f}"
      f"  Sbar={np.round(Sbar, 6)} A(-Z)={A2:.6f}")

# ---- Q7  call-spread smoothing of a digital ----------------------------------------------
S, K, r, sig, T = 100.0, 100.0, 0.03, 0.2, 1.0
s = sig * math.sqrt(T); Dc = math.exp(-r * T)
_, d1, d2 = bs(S, K, r, sig, T)
V0 = Dc * N(d2); close(V0, 0.504572)


def C_of(k):
    return bs(S, k, r, sig, T)[0]


def Ve(eps):
    return (C_of(K - eps) - C_of(K + eps)) / (2 * eps)


b = Dc * phi(d2) * (s - d2) / (6 * K * K * s * s)
close(b, 2.416676e-5, 1e-11)
ratios = [(Ve(eps) - V0) / eps**2 for eps in (0.5, 1.0, 2.0, 5.0)]
for got, want in zip(ratios, [2.416162e-5, 2.414620e-5, 2.408463e-5, 2.365782e-5]):
    close(got, want, 1e-11)
for eps, got in zip((0.5, 1.0, 2.0), ratios):     # remainder O(eps^2): ratio - b ~ -8.2e-8 eps^2
    assert abs(got - b) <= 1e-7 * eps**2
print(f"Q7  V0={V0:.6f} b={b:.6e} bias(eps)/eps^2: " +
      ", ".join(f"{eps}:{(Ve(eps)-V0)/eps**2:.6e}" for eps in (0.5, 1.0, 2.0, 5.0)))


def d1k(k):
    return (math.log(S / k) + (r + 0.5 * sig * sig) * T) / s


def De(eps):          # E[pathwise delta] of the smoothed digital
    return (N(d1k(K - eps)) - N(d1k(K + eps))) / (2 * eps)


Delta0 = phi(d1) / (K * s); close(Delta0, Dc * phi(d2) / (S * s), 1e-15); close(Delta0, 0.019333, 1e-6)
g3 = phi(d1) / (K**3 * s**3) * (1 + (s - d1) * (d1 - 2 * s))
bD = -g3 / 6
close(bD, -8.1160e-6, 1e-10)
for eps in (0.5, 1.0, 2.0):
    assert abs((De(eps) - Delta0) / eps**2 - bD) <= 3e-9 * eps**2


def h2(x):
    return (math.log(S / x) + (r + 1.5 * sig * sig) * T) / s


def var_pw(eps):      # exact variance of e^{-rT} 1{|S_T-K|<eps} S_T / (2 eps S0)
    m2 = S * S * math.exp((2 * r + sig * sig) * T) * (N(h2(K - eps)) - N(h2(K + eps)))
    return Dc**2 * m2 / (4 * eps * eps * S * S) - De(eps)**2


c = Dc**2 * K * phi(d2) / (2 * S * S * s)
close(c, 0.0093810, 1e-7)
for eps, ev in [(0.01, 0.0093773), (0.1, 0.0093436), (1.0, 0.0090037), (2.0, 0.0086205), (5.0, 0.0074552)]:
    close(eps * var_pw(eps), ev, 1e-7)
close(var_pw(1.0), 0.0090037, 1e-7); close(var_pw(0.1), 0.093436, 1e-6)
M = 10**5
eps_star = (c / (4 * bD * bD * M)) ** 0.2
close(eps_star, 3.24, 5e-3)
mse = bD**2 * eps_star**4 + c / (M * eps_star)
close(eps_star, 3.238, 5e-4); close(math.sqrt(mse), 1.903e-4, 5e-8)
print(f"Q7  Delta0={Delta0:.6f} bD={bD:.4e} c={c:.7f} var(1)={var_pw(1.0):.6f} var(0.1)={var_pw(0.1):.6f}"
      f" eps*={eps_star:.3f} rmse={math.sqrt(mse):.3e}")

# ---- Q8  implicit function theorem ------------------------------------------------------
C0, d1, d2 = bs(100, 100, 0.03, 0.2, 1.0)
vega = 100 * phi(d1)
iv = lambda c: brentq(lambda x: bs(100, 100, 0.03, x, 1.0)[0] - c, 1e-4, 2.0, xtol=1e-14)
dsdc = (iv(C0 + 1e-3) - iv(C0 - 1e-3)) / 2e-3
close(1 / vega, 0.025862, 1e-6); close(dsdc, 1 / vega, 1e-8)
x = np.array([-0.1, 0.0, 0.1]); m = np.array([0.22, 0.20, 0.19])
Amat = np.column_stack([np.ones(3), x])
theta = np.linalg.solve(Amat.T @ Amat, Amat.T @ m)
close(theta[0], 0.203333); close(theta[1], -0.15, 1e-12)
xe = 0.05; sig_e = theta[0] + theta[1] * xe
close(sig_e, 0.195833)
V, d1e, _ = bs(100, 105, 0.03, sig_e, 1.0)
vega_e = 100 * phi(d1e)
close(V, 6.961840, 1e-6); close(vega_e, 39.894151, 1e-6)
lam = np.linalg.solve(Amat.T @ Amat, vega_e * np.array([1.0, xe]))
close(lam[0], vega_e / 3, 1e-12); close(lam[1], 2.5 * vega_e, 1e-12)
close(lam[0], 13.298050, 1e-6); close(lam[1], 99.735378, 1e-6)
dVdm = Amat @ lam
w = np.array([1 / 12, 1 / 3, 7 / 12])
for i in range(3):
    close(dVdm[i], vega_e * w[i], 1e-12)
close(dVdm.sum(), vega_e, 1e-12)
close(dVdm[0], 3.324513, 1e-6); close(dVdm[1], 13.298050, 1e-6); close(dVdm[2], 23.271588, 1e-6)


def price_after_recal(mm):
    th = np.linalg.lstsq(Amat, mm, rcond=None)[0]
    return bs(100, 105, 0.03, th[0] + th[1] * xe, 1.0)[0]


for i in range(3):
    up = m.copy(); dn = m.copy(); up[i] += 1e-5; dn[i] -= 1e-5
    close((price_after_recal(up) - price_after_recal(dn)) / 2e-5, dVdm[i], 1e-5)
print(f"Q8  1/vega={1/vega:.6f} FD={dsdc:.6f} theta={theta} sig_e={sig_e:.6f} V={V:.6f} vega={vega_e:.6f}"
      f" dV/dm={dVdm}")

# ---- Q9  program output (seed 2026, M = 200000) -----------------------------------------
aad, cf, se, ex, mark, per_path = aad_mc.run()
assert mark == 11 and per_path == 7
for k_ in aad:
    assert abs(aad[k_] - cf[k_]) <= 1e-13 * max(1.0, abs(cf[k_])), k_
    assert abs(aad[k_] - ex[k_]) <= 3 * se[k_], k_
close(aad["price"], 9.413501, 1e-6); close(aad["delta"], 0.599562, 1e-6)
close(aad["vega"], 38.632165, 1e-6); close(aad["rho"], 50.542744, 1e-6)
print(f"Q9  {aad}")

# ---- Q10 pitfalls ------------------------------------------------------------------------
_, ds, dv, dr = pitfalls.path(pitfalls.digital_if)
assert ds == 0.0 and dv == 0.0; close(dr, -0.970446)
rows, ds, dv, dr = pitfalls.path(pitfalls.call_cast)
assert ds == 0.0 and dv == 0.0 and rows[15][2] == []; close(dr, -11.284153, 1e-6)
_, ds, dv, dr = pitfalls.path(pitfalls.call_ok)
close(ds, 1.083287); close(dv, 32.498612, 1e-6); close(dr, 97.044553, 1e-6)
ST = 100 * math.exp(0.01 + 0.2 * 0.5)
close(ds, Dc * ST / 100, 1e-12); close(dv, Dc * ST * (0.5 - 0.2), 1e-10); close(dr, 100 * Dc, 1e-10)
close(-(Dc * (ST - 100)), -11.284153, 1e-6)
close(Dc * phi(0.05) / (100 * 0.2), 0.019333, 1e-6)
# remaining intermediate numbers quoted in the solutions
close(2 * dy1, 4.718282); close(2 * dy2, 10.873127)
close(phi(0.25), 0.386668); close(phi(0.05), 0.398444); close(100 * math.exp(-0.03), 97.044553)
close(38.666812 * 0.2 / 2, 3.866681); close(0.03 * 97.044553 * 0.519939, 1.513717)
close(math.exp(-0.03) * 112.261713, 108.943878, 1e-6)
close(105.390256 / 100, 1.053903); close(105.169009 / 100, 1.051690)
close(1 + (0.2 - 0.25) * (0.25 - 0.4), 1.0075, 1e-15)
close((x * m).sum(), -0.003, 1e-15)
print("Q10 ok")
print("ALL L08 CHECKS PASSED")
