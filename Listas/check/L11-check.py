"""L11 (FX smile and FX Greeks): reproduces and asserts every number in the answer key.

Run: python Listas/check/L11-check.py   (deterministic; no randomness)
"""
from math import exp, log, sqrt, pi
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq, fsolve

N, n, Ni = norm.cdf, norm.pdf, norm.ppf


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


def d12(x, K, rd, rf, s, t):
    dp = (log(x / K) + (rd - rf + s * s / 2) * t) / (s * sqrt(t))
    return dp, dp - s * sqrt(t)


def v(phi, x, K, rd, rf, s, t):
    dp, dm = d12(x, K, rd, rf, s, t)
    return phi * (x * exp(-rf * t) * N(phi * dp) - K * exp(-rd * t) * N(phi * dm))


# ---- Q1  vega / gamma maximised at K+ = f e^{s^2 t/2} ----------------------------------------------
x, rd, rf, s, t = 1.10, 0.04, 0.025, 0.10, 2.0
f = x * exp((rd - rf) * t)
Kp = f * exp(s * s * t / 2)
vega = lambda K: x * exp(-rf * t) * sqrt(t) * n(d12(x, K, rd, rf, s, t)[0])
gam = lambda K: exp(-rf * t) * n(d12(x, K, rd, rf, s, t)[0]) / (x * s * sqrt(t))
Ks = np.linspace(0.8, 1.6, 80001)
close(Ks[np.argmax([vega(K) for K in Ks])], Kp, 2e-5)
close(Ks[np.argmax([gam(K) for K in Ks])], Kp, 2e-5)
print(f"Q1  K+={Kp:.6f} (grid argmax of vega and gamma agree)")

# ---- Q2  forward-delta hedge: zero foreign rho, domestic rho = tau * v --------------------------------
K, phi, h = 1.05, 1, 1e-6
dp0 = d12(x, K, rd, rf, s, t)[0]
H = phi * N(phi * dp0)
f0 = x * exp((rd - rf) * t)
P = lambda X, RD, RF: -v(phi, X, K, RD, RF, s, t) + H * (X * exp(-RF * t) - f0 * exp(-RD * t))
close((P(x + h, rd, rf) - P(x - h, rd, rf)) / (2 * h), 0, 1e-7)
close((P(x, rd, rf + h) - P(x, rd, rf - h)) / (2 * h), 0, 1e-6)
rhoP = (P(x, rd + h, rf) - P(x, rd - h, rf)) / (2 * h)
close(rhoP, t * v(phi, x, K, rd, rf, s, t), 1e-6)
rho_van = (v(phi, x, K, rd + h, rf, s, t) - v(phi, x, K, rd - h, rf, s, t)) / (2 * h)
print(f"Q2  rho_d(P)={rhoP:.6f} = tau*v={t*v(phi, x, K, rd, rf, s, t):.6f};  vanilla rho_d={rho_van:.6f}")

# ---- Q4  premium-adjusted delta ------------------------------------------------------------------------
dpa = lambda K, s=s, t=t: (K / f) * N(d12(x, K, rd, rf, s, t)[1])          # call, forward pa
for K in (0.9, 1.1, 1.3):
    num = (v(1, x * (1 + 1e-7), K, rd, rf, s, t) / (x * (1 + 1e-7)) - v(1, x * (1 - 1e-7), K, rd, rf, s, t) / (x * (1 - 1e-7))) / (2e-7 * x) * x
    close(num / exp(-rf * t), dpa(K), 1e-6)
Km = f * exp(-s * s * t / 2)
close(dpa(Km) - (Km / f) * N(-d12(x, Km, rd, rf, s, t)[1]), 0, 1e-12)   # straddle: call pa - |put pa| = 0
# slope at K_- : sign of N(0)-n(0)/(s sqrt t) -> positive iff s sqrt(t) > sqrt(2/pi)
thr = sqrt(2 / (pi * 30))
close(thr, 0.145673, 1e-6)
g30 = lambda K, sig, fw: (K / fw) * N((log(fw / K) - sig * sig * 30 / 2) / (sig * sqrt(30)))
fw30 = x * exp((rd - rf) * 30)
for sig, expect_left in ((0.10, False), (0.14, False), (0.15, True), (0.20, True)):
    Km_ = fw30 * exp(-sig * sig * 30 / 2)
    slope = (g30(Km_ * 1.0001, sig, fw30) - g30(Km_ * 0.9999, sig, fw30))
    assert (slope > 0) == expect_left
print(f"Q4  K-={Km:.6f}; 30y threshold sigma={thr:.4%}")

# ---- Q5/Q6  Malz parabola and its slope in strike ---------------------------------------------------
ATM, RR, BF = 0.10, 0.015, 0.003
A, B, C = ATM, -2 * RR, 16 * BF
sig_d = lambda D: A + B * (D - 0.5) + C * (D - 0.5) ** 2
close(sig_d(0.25) - sig_d(0.75), RR, 1e-15)
close((sig_d(0.25) + sig_d(0.75)) / 2 - ATM, BF, 1e-15)
for tau in (1.0, 0.1, 0.001, 1e-5):
    fwd = x * exp((rd - rf) * tau)
    def sig_K(K):
        g = lambda sg: sg - sig_d(N((log(fwd / K) + sg * sg * tau / 2) / (sg * sqrt(tau))))
        return brentq(g, 0.001, 1.0)
    K0 = fwd * exp(ATM ** 2 * tau / 2)           # DNS: d+ = 0 under sigma = ATM
    close(sig_K(K0), ATM, 1e-12)
    hK = K0 * 1e-6
    slope = (sig_K(K0 + hK) - sig_K(K0 - hK)) / (2 * hK)
    formula = 2 * RR / sqrt(2 * pi) / (K0 * sqrt(tau) * ATM * (1 + 2 * RR * sqrt(tau) / sqrt(2 * pi)))
    close(slope / formula, 1, 1e-5)
    windmill = x * exp(-rf * tau) * sqrt(tau) * n(0) * slope
    print(f"Q6  tau={tau:g}: sigma'(K)={slope:.6f} windmill={windmill:.6f}")
close(windmill, RR / (pi * ATM), 1e-4)
print(f"    limit RR/(pi*ATM)={RR/(pi*ATM):.6f}")

# ---- Q7  ATM-forward delta of a 15y USD-JPY call ----------------------------------------------------
rd, rf, s, t = 0.01, 0.05, 0.11, 15.0
dp = s * sqrt(t) / 2
close(dp, 0.213014, 1e-6)
DF, DS, DSpa = N(dp), exp(-rf * t) * N(dp), exp(-rf * t) * N(-dp)
close(DF, 0.584342, 1e-6); close(DS, 0.276024, 1e-6); close(DSpa, 0.196343, 1e-6)
print(f"Q7  d+={dp:.6f} fwd delta={DF:.4%} spot delta={DS:.4%} spot pa delta={DSpa:.4%}")

# ---- Q8  straddle volga -----------------------------------------------------------------------------
x, rd, rf, s, t = 1.10, 0.04, 0.025, 0.10, 1.0
f = x * exp((rd - rf) * t)
def volga_straddle(K, hs=1e-4):
    st = lambda sg: v(1, x, K, rd, rf, sg, t) + v(-1, x, K, rd, rf, sg, t)
    return (st(s + hs) - 2 * st(s) + st(s - hs)) / hs ** 2
close(volga_straddle(f * exp(s * s * t / 2)), 0, 2e-5)
dp, dm = d12(x, f, rd, rf, s, t)
vg = x * exp(-rf * t) * sqrt(t) * n(dp)
close(volga_straddle(f), 2 * vg * dp * dm / s, 2e-5)
close(volga_straddle(f), -vg * s * t / 2, 2e-5)
print(f"Q8  volga(DNS)=0, volga(K=f)={volga_straddle(f):.6f} = -vega*sigma*t/2 = {-vg*s*t/2:.6f}")

# ---- Q9  which forward and EUR rate does the smile use? --------------------------------------------
tau = 182 / 365
K1, s1, K2, s2 = 1.0273, 0.12191, 0.9591, 0.14147
def eqs(p):
    fwd, rff = p
    dp1 = (log(fwd / K1) + s1 * s1 * tau / 2) / (s1 * sqrt(tau))
    dp2 = (log(fwd / K2) + s2 * s2 * tau / 2) / (s2 * sqrt(tau))
    return [exp(-rff * tau) * N(-dp1) - 0.25, exp(-rff * tau) * N(-dp2) - 0.10]
fwd, rff = fsolve(eqs, [1.08, 0.03], xtol=1e-12)
assert max(abs(e) for e in eqs([fwd, rff])) < 1e-12
mm = (exp(rff * tau) - 1) * 360 / 182
print(f"Q9  forward={fwd:.6f} r_EUR(cont)={rff:.6%} money-market ACT/360={mm:.6%}")
close(fwd, 1.084563, 1e-6); close(rff, 0.00341749, 1e-8)
# eliminate r_f: N(-d1(f))/N(-d2(f)) = 2.5 has a single root on a wide bracket
ratio = lambda fw: N(-(log(fw / K1) + s1 * s1 * tau / 2) / (s1 * sqrt(tau))) / N(-(log(fw / K2) + s2 * s2 * tau / 2) / (s2 * sqrt(tau))) - 2.5
grid = np.linspace(0.9, 1.3, 4001)
vals = np.array([ratio(g) for g in grid])
assert np.sum(np.sign(vals[1:]) != np.sign(vals[:-1])) == 1
close(brentq(ratio, 0.9, 1.3, xtol=1e-14), fwd, 1e-9)

# ---- Q10  Hull 20.15 ---------------------------------------------------------------------------------
m, sd = log(0.8) - 0.12 ** 2 * 0.25 / 2, 0.12 * sqrt(0.25)
close(m, -0.2249, 1e-4); close(sd, 0.06, 1e-12)
edges = [0.70, 0.75, 0.80, 0.85, 0.90]
cdf = [N((log(e) - m) / sd) for e in edges]
probs = [cdf[0]] + [cdf[i + 1] - cdf[i] for i in range(4)] + [1 - cdf[-1]]
print("Q10 probabilities:", [round(float(p), 4) for p in probs])
close(sum(probs), 1, 1e-12)
for got, exp_ in zip(probs, [0.0141, 0.1338, 0.3641, 0.3390, 0.1259, 0.0231]):
    close(got, exp_, 1e-4)

# ---- Q11  RR/BF -> vols, strikes, vanna-volga -------------------------------------------------------
x, rd, rf, T = 1.10, 0.04, 0.025, 0.5
ATM, RR, BF = 0.08, -0.008, 0.003
sC, sP = ATM + BF + RR / 2, ATM + BF - RR / 2
close(sC, 0.079, 1e-15); close(sP, 0.087, 1e-15)
F = x * exp((rd - rf) * T)
K_atm = F * exp(ATM ** 2 * T / 2)
def K_from_spot_delta(D, sg, phi):
    return F * exp(-phi * Ni(phi * D * exp(rf * T)) * sg * sqrt(T) + sg * sg * T / 2)
K_c = K_from_spot_delta(0.25, sC, 1)
K_p = K_from_spot_delta(-0.25, sP, -1)
for K, sg, phi, D in ((K_c, sC, 1, 0.25), (K_p, sP, -1, -0.25)):
    dp = d12(x, K, rd, rf, sg, T)[0]
    close(phi * exp(-rf * T) * N(phi * dp), D, 1e-12)
print(f"Q11 F={F:.6f} K_ATM={K_atm:.6f} K_25C={K_c:.6f} K_25P={K_p:.6f}")
Kp = [K_p, K_atm, K_c]; sv = [sP, ATM, sC]
def y(K):
    L = np.log
    y1 = L(Kp[1] / K) * L(Kp[2] / K) / (L(Kp[1] / Kp[0]) * L(Kp[2] / Kp[0]))
    y2 = L(K / Kp[0]) * L(Kp[2] / K) / (L(Kp[1] / Kp[0]) * L(Kp[2] / Kp[1]))
    y3 = L(K / Kp[0]) * L(K / Kp[1]) / (L(Kp[2] / Kp[0]) * L(Kp[2] / Kp[1]))
    return np.array([y1, y2, y3])
for i in range(3):
    assert np.allclose(y(Kp[i]), np.eye(3)[i])
for K in (1.05, 1.15):
    yy = y(K)
    print(f"    K={K}: y={np.round(yy, 6)} sum={yy.sum():.6f} sigma_VV={yy @ sv:.6%}")
close(y(1.05) @ sv, 0.091156, 1e-6)
close(y(1.15) @ sv, 0.078932, 1e-6)
for K in (1.0, 1.05, 1.2):
    close(y(K).sum(), 1, 1e-12)               # Lagrange basis in ln K
print("L11: all assertions passed")
