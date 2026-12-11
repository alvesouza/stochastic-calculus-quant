"""L12 (yield curve, OIS, DI1, DV01 and key-rate deltas): reproduces and asserts every number in the answer key.

Run: python Listas/check/L12-check.py   (deterministic; no randomness)
"""
from math import exp, log, sqrt
import numpy as np
from scipy.optimize import brentq


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


# ---- Q1  Hull 4.23: bootstrap from bills and coupon bonds -------------------------------------------
z05 = 2 * log(100 / 94)
z1 = log(100 / 89)
z15 = brentq(lambda z: 4 * exp(-z05 * .5) + 4 * exp(-z1) + 104 * exp(-1.5 * z) - 94.84, 0, 1)
z2 = brentq(lambda z: 5 * exp(-z05 * .5) + 5 * exp(-z1) + 5 * exp(-1.5 * z15) + 105 * exp(-2 * z) - 97.12, 0, 1)
close(z05, 0.12375, 1e-5); close(z1, 0.11653, 1e-5); close(z15, 0.115016, 1e-6); close(z2, 0.112989, 1e-6)
print(f"Q1  zeros: {z05:.6f} {z1:.6f} {z15:.6f} {z2:.6f}")

# ---- Q2  Hull 4.14: forward rates -------------------------------------------------------------------
z = {1: .020, 2: .030, 3: .037, 4: .042, 5: .045}
fw = {n: (n * z[n] - (n - 1) * z[n - 1]) for n in range(2, 6)}
for n, e in zip(range(2, 6), (.040, .051, .057, .057)):
    close(fw[n], e, 1e-12)
print("Q2  forwards:", {n: round(v, 4) for n, v in fw.items()})

# ---- Q3  Hull 4.16 ----------------------------------------------------------------------------------
R = log(100 / 70) / 10
close(R, 0.035667, 1e-6)
print(f"Q3  10y zero = {R:.6f}")

# ---- Q4  Hull 4.22: price, duration ----------------------------------------------------------------
cf = [(t, 8.0) for t in range(1, 5)] + [(5, 108.0)]
B = lambda y: sum(c * exp(-y * t) for t, c in cf)
P0 = B(0.11)
D = sum(t * c * exp(-0.11 * t) for t, c in cf) / P0
dB = -P0 * D * (-0.002)
close(P0, 86.80, 5e-3); close(D, 4.256, 5e-4); close(dB, 0.74, 5e-3); close(B(0.108), 87.54, 5e-3)
conv = sum(t * t * c * exp(-0.11 * t) for t, c in cf) / P0
close(B(0.108) - P0, dB + 0.5 * P0 * conv * 0.002 ** 2, 1e-4)
print(f"Q4  B={P0:.4f} D={D:.4f} dB={dB:.4f} B(10.8%)={B(0.108):.4f} diff={B(0.108)-P0:.4f} conv={conv:.4f}")

# ---- Q5  Hull 9.10 ----------------------------------------------------------------------------------
d1, d2 = 1 / 1.0085, 1 / 1.0085 ** 2
F = brentq(lambda F: (9 - 8.75) * d1 + (9 - 1000 * F / 4) * d2, 0, 1)
close(F, 0.03701, 1e-5)
print(f"Q5  F = {F:.6f}")

# ---- Q6  Hull 9.12 ----------------------------------------------------------------------------------
S = {1: .040, 2: .042, 3: .044, 4: .045}
P = {1: 1 / 1.04}
for n in (2, 3, 4):
    P[n] = (1 - S[n] * sum(P[i] for i in range(1, n))) / (1 + S[n])
zero = {n: P[n] ** (-1 / n) - 1 for n in P}
fwdL = {n: P[n - 1] / P[n] - 1 for n in (2, 3, 4)}
Do = {n: 1 / (1 + r) ** n for n, r in zip((1, 2, 3, 4), (.036, .038, .040, .041))}
Fo = {1: .04}
for n in (2, 3, 4):
    Fo[n] = (S[n] * sum(Do[i] for i in range(1, n + 1)) - sum(Do[i] * Fo[i] for i in range(1, n))) / Do[n]
print("Q6  zeros:", {n: round(v, 6) for n, v in zero.items()}, " LIBOR-disc fwds:", {n: round(v, 6) for n, v in fwdL.items()},
      " OIS-disc fwds:", {n: round(v, 6) for n, v in Fo.items()})
close(zero[2], 0.042042, 1e-6); close(zero[3], 0.044119, 1e-6); close(zero[4], 0.045161, 1e-6)
close(fwdL[2], 0.044088, 1e-6); close(fwdL[3], 0.048286, 1e-6); close(fwdL[4], 0.048295, 1e-6)
close(Fo[2], 0.044080, 1e-6); close(Fo[3], 0.048260, 1e-6); close(Fo[4], 0.048268, 1e-6)

# ---- Q7  OIS: compounded SOFR and the par rate -----------------------------------------------------
fix = [0.0530, 0.0531, 0.0529, 0.0532, 0.0530]      # Mon..Fri; Friday's fixing applies for 3 days
days = [1, 1, 1, 1, 3]
fac = np.prod([1 + r * d / 360 for r, d in zip(fix, days)])
Rc = (fac - 1) * 360 / 7
simple_avg = sum(r * d for r, d in zip(fix, days)) / 7
close(Rc, 0.053049, 1e-6); close(simple_avg, 0.053029, 1e-6)
DF = [exp(-0.045 * t) for t in (1, 2, 3)]
par = (1 - DF[-1]) / sum(DF)
close(par, 0.046028, 1e-6)
print(f"Q7  factor={fac:.10f} R={Rc:.6%} simple avg={simple_avg:.6%} OIS par 3y={par:.6%}")

# ---- Q8  DI1 ---------------------------------------------------------------------------------------
du1, r1, du2, r2 = 126, 0.1425, 378, 0.1380
PU1, PU2 = 1e5 / (1 + r1) ** (du1 / 252), 1e5 / (1 + r2) ** (du2 / 252)
P1, P2 = PU1 / 1e5, PU2 / 1e5
du = 252
Pi = P1 * (P2 / P1) ** ((du - du1) / (du2 - du1))
ri = Pi ** (-252 / du) - 1
fwd = (P1 / P2) ** (252 / (du2 - du1)) - 1
dv01 = -(1e5 / (1 + r2 + 1e-4) ** (du2 / 252) - PU2)
dv01_an = PU2 * (du2 / 252) / (1 + r2) * 1e-4
cdi = 1.1415 ** (3 / 252)
print(f"Q8  PU1={PU1:.2f} PU2={PU2:.2f} P(252)={Pi:.6f} r(252)={ri:.6%} fwd={fwd:.6%} DV01={dv01:.4f} (an {dv01_an:.4f}) CDI3d={cdi:.8f}")
close(PU1, 93556.05, 0.01); close(PU2, 82373.33, 0.01); close(Pi, 0.877868, 1e-6)
close(ri, 0.139123, 1e-6); close(fwd, 0.135757, 1e-6); close(dv01, 10.8565, 1e-4); close(dv01, dv01_an, 0.01)
# flat-forward rate on each sub-interval equals fwd (log-linear in du)
close((P1 / Pi) ** (252 / (du - du1)) - 1, fwd, 1e-12)

# ---- Q9  log-linear DF <=> flat forwards; linear zeros -> kinked forwards -------------------------------
t = np.array([1.0, 2.0, 3.0]); zz = np.array([0.03, 0.035, 0.038])
lnP = -t * zz
f12 = -(lnP[1] - lnP[0]); f23 = -(lnP[2] - lnP[1])
close(f12, 0.040, 1e-12); close(f23, 0.044, 1e-12)
# linear zero interpolation: f(s) = z(s) + s z'(s)
fl_left = zz[1] + 2 * (zz[1] - zz[0]); fl_right = zz[1] + 2 * (zz[2] - zz[1])
close(fl_left, 0.045, 1e-12); close(fl_right, 0.041, 1e-12)
print(f"Q9  flat fwds {f12:.4f}, {f23:.4f}; linear-zero inst. fwd at t=2: left {fl_left:.4f} right {fl_right:.4f}")

# ---- Q10  bootstrap, Jacobian, key-rate deltas, hedges ---------------------------------------------
q0 = np.array([0.030, 0.035, 0.040])
T = np.array([1, 2, 3])


def boot(q):
    Pk = []
    for n in range(3):
        Pk.append((1 - q[n] * sum(Pk)) / (1 + q[n]))
    Pk = np.array(Pk)
    return -np.log(Pk) / T            # continuous zero rates


def par(zv):
    Pk = np.exp(-zv * T)
    return np.array([(1 - Pk[n]) / Pk[:n + 1].sum() for n in range(3)])


def value(zv):
    Pk = np.exp(-zv * T)
    return 100 * sqrt(Pk[1] * Pk[2])   # log-linear DF at t = 2.5


z0 = boot(q0)
assert np.allclose(par(z0), q0, atol=1e-15)
P0 = np.exp(-z0 * T)
V0 = value(z0)
gz = np.array([0.0, -V0, -1.5 * V0])                       # dV/dz
h = 1e-7
J = np.column_stack([(par(z0 + h * e) - par(z0 - h * e)) / (2 * h) for e in np.eye(3)])
# analytic Jacobian: dS_n/dz_k = [-dP_n/dz_k * A_n - (1-P_n) dA_n/dz_k] / A_n^2, dP_k/dz_k = -T_k P_k
A = np.cumsum(P0)
Ja = np.zeros((3, 3))
for n in range(3):
    for k in range(n + 1):
        dPk = -T[k] * P0[k]
        Ja[n, k] = (-(dPk if k == n else 0) * A[n] - (1 - P0[n]) * dPk) / A[n] ** 2
assert np.allclose(J, Ja, atol=1e-7)
gq = np.linalg.solve(J.T, gz)
kr_bump = np.array([(value(boot(q0 + 1e-4 * e)) - V0) for e in np.eye(3)])
close_v = lambda a, b, tol: np.allclose(a, b, atol=tol)
assert close_v(gq * 1e-4, kr_bump, 2e-5)
par_dv = value(boot(q0 + 1e-4)) - V0
close(gq.sum() * 1e-4, par_dv, 2e-5)
zero_dv = (value(z0 + 1e-4) - V0)
hedge = gq / A                                               # receive-fixed notionals per swap
PVsw = lambda q: np.array([A_n * (q0[n] - qn) for n, (A_n, qn) in enumerate(zip(np.cumsum(np.exp(-boot(q) * T)), q))])
for e in np.eye(3):
    tot = value(boot(q0 + 1e-4 * e)) - V0 + hedge @ PVsw(q0 + 1e-4 * e)
    close(tot, 0, 2e-6)                                     # residual is second order in the 1 bp bump
print(f"Q10 z0={np.round(z0, 8)} P0={np.round(P0, 8)} V0={V0:.6f}")
print("    J=\n", np.round(J, 6))
print(f"    dV/dz={np.round(gz, 4)} dV/dq={np.round(gq, 4)} keyrate DV01 (bump)={np.round(kr_bump, 6)} (IFT)={np.round(gq*1e-4, 6)}")
print(f"    parallel par DV01={par_dv:.6f} parallel zero DV01={zero_dv:.6f} hedge notionals={np.round(hedge, 4)} annuities={np.round(A, 6)}")
print("L12: all assertions passed")
