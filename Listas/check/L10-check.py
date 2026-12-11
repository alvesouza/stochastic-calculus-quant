"""L10 (change of numeraire, FX, quantos, cupom cambial): reproduces and asserts every number in the answer key.

Run: python Listas/check/L10-check.py   (deterministic; fixed seeds)
"""
from math import exp, log, sqrt
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

N = norm.cdf


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


def gk(phi, X, K, rd, rf, s, T):
    d1 = (log(X / K) + (rd - rf + s * s / 2) * T) / (s * sqrt(T))
    d2 = d1 - s * sqrt(T)
    return phi * (X * exp(-rf * T) * N(phi * d1) - K * exp(-rd * T) * N(phi * d2)), d1, d2


# ---- Q1  Hull 5.14: CIP arbitrage ----------------------------------------------------------------
S0, rus, rch, T = 1.05, 0.02, 0.01, 2 / 12
F = S0 * exp((rus - rch) * T)
close(F, 1.0518, 5e-5)
usd = S0 * exp(rus * T)                 # sell 1 CHF borrowed, invest USD
chf_owed = exp(rch * T)                 # CHF to repay
cost = chf_owed * 1.05                  # bought forward at 1.0500
profit = usd - cost
close(usd, 1.053506, 1e-6); close(chf_owed, 1.001668, 1e-6); close(profit, 0.001754, 1e-6)
print(f"Q1  F={F:.6f} usd={usd:.6f} chf_owed={chf_owed:.6f} cost={cost:.6f} profit={profit:.6f}")

# ---- Q2  Hull 17.7: GK put -------------------------------------------------------------------------
p, d1, d2 = gk(-1, 0.52, 0.50, 0.04, 0.08, 0.12, 8 / 12)
close(d1, 0.1771); close(d2, 0.0791); close(p, 0.0162, 5e-5)
c = gk(1, 0.52, 0.50, 0.04, 0.08, 0.12, 8 / 12)[0]
close(c - p, 0.52 * exp(-0.08 * 8 / 12) - 0.50 * exp(-0.04 * 8 / 12), 1e-12)
print(f"Q2  d1={d1:.4f} d2={d2:.4f} put={p:.6f} call={c:.6f}")

# ---- Q3  Hull 17.8: put-call symmetry (numerical illustration) ------------------------------------
X, K, rA, rB, s, T = 1.30, 1.25, 0.03, 0.05, 0.11, 0.75     # X: units of B per unit of A; rB domestic
putB = gk(-1, X, K, rB, rA, s, T)[0]                        # put on A, in B
callA = gk(1, 1 / X, 1 / K, rA, rB, s, T)[0]                # call on B struck at 1/K, in A, per unit of B
close(putB, X * K * callA, 1e-12)
print(f"Q3  put (B) = {putB:.8f} = X*K*call (A) = {X*K*callA:.8f}")

# ---- Q4/Q5  Shreve 9.3, 9.5: MC check of the quanto formula ---------------------------------------
r, rf, s1, s2, rho, Ssh, Q0, K, T = 0.04, 0.02, 0.25, 0.10, 0.3, 100.0, 1.2, 80.0, 1.0
s4 = sqrt(s1 ** 2 - 2 * rho * s1 * s2 + s2 ** 2)
a = r - rf + rho * s1 * s2 - s2 ** 2
x = Ssh / Q0
dp = (log(x / K) + (r - a + s4 ** 2 / 2) * T) / (s4 * sqrt(T)); dm = dp - s4 * sqrt(T)
q = x * exp(-a * T) * N(dp) - exp(-r * T) * K * N(dm)
z = np.random.default_rng(10).standard_normal((2, 2_000_000))
W1, W2 = sqrt(T) * z[0], sqrt(T) * z[1]
ST = Ssh * np.exp(s1 * W1 + (r - s1 ** 2 / 2) * T)
QT = Q0 * np.exp(s2 * rho * W1 + s2 * sqrt(1 - rho ** 2) * W2 + (r - rf - s2 ** 2 / 2) * T)
pay = exp(-r * T) * np.maximum(ST / QT - K, 0)
close(q, pay.mean(), 4 * pay.std() / sqrt(len(pay)))
gamma = sqrt(s1 ** 2 - 2 * rho * s1 * s2 + s2 ** 2)
lr = np.log(ST / QT)
close(lr.std(), gamma * sqrt(T), 2e-3)
print(f"Q5  sigma4={s4:.6f} a={a:.6f} q={q:.6f} MC={pay.mean():.6f}")

# ---- Q7  Hull 30.10: Nikkei quanto ------------------------------------------------------------------
S, Qy, rhoSQ, qd, sS, sQ, rus, rjp, T = 20000.0, 100.0, 0.3, 0.01, 0.20, 0.12, 0.04, 0.02, 2.0
FQ = S * exp((rjp - qd + rhoSQ * sS * sQ) * T)
V = exp(-rus * T) * FQ
close(FQ, 20699.97, 0.01); close(V, 19108.48, 0.01)
dVdS = V / S
close(dVdS, 0.955424, 1e-6)
units = S * Qy / S                                  # S dollars -> S*Q yen -> Q units of index
gain_yen = units * 20050 - S * Qy
gain_usd = gain_yen / 99.7
close(gain_usd, 50.150, 1e-3)
# MC under the dollar measure built from the yen measure
z = np.random.default_rng(11).standard_normal((2, 2_000_000))
WS = z[0]; WQ = rhoSQ * z[0] + sqrt(1 - rhoSQ ** 2) * z[1]
# under Q^yen: dS/S=(rjp-qd)dt+sS dW, X=1/Q (USD per JPY) has vol sQ, dX/X driven by -WQ;
# dQ^$/dQ^yen = (1/X_T) e^{...}/... -> reweight by Q_T / E[Q_T]
STy = S * np.exp((rjp - qd - sS ** 2 / 2) * T + sS * sqrt(T) * WS)
# under Q^yen, X=USD/JPY has drift rjp-rus; Q=1/X drift rus-rjp+sQ^2
QT = Qy * np.exp((rus - rjp + sQ ** 2 - sQ ** 2 / 2) * T + sQ * sqrt(T) * WQ)
wgt = QT / QT.mean()
close((STy * wgt).mean(), FQ, 25)
print(f"Q7  F^Q={FQ:.2f} V={V:.2f} dV/dS={dVdS:.6f} hedge gain=${gain_usd:.3f}")

# ---- Q8  Wystup: foreign digital via change of measure (MC) ---------------------------------------
x, Kd, rd, rf, s, T = 1.10, 1.12, 0.04, 0.025, 0.08, 0.5
dp = (log(x / Kd) + (rd - rf + s * s / 2) * T) / (s * sqrt(T))
w = x * exp(-rf * T) * N(dp)
z = np.random.default_rng(12).standard_normal(2_000_000)
STx = x * np.exp((rd - rf - s * s / 2) * T + s * sqrt(T) * z)
mc = exp(-rd * T) * np.mean(STx * (STx >= Kd))
close(w, mc, 1.5e-3)
print(f"Q8  w={w:.6f} MC={mc:.6f}")

# ---- Q9  Siegel, densities, rho_f -------------------------------------------------------------------
X0, rd, rf, s, T = 1.10, 0.04, 0.025, 0.08, 1.0
F = X0 * exp((rd - rf) * T)
EinvX = exp(s * s * T) / F
close(F, 1.116624, 1e-6); close(1 / F, 0.895556, 1e-6); close(EinvX, 0.901306, 1e-6)
XT = X0 * np.exp((rd - rf - s * s / 2) * T + s * sqrt(T) * np.random.default_rng(13).standard_normal(2_000_000))
close(np.mean(1 / XT), EinvX, 2e-4)
for phi in (1, -1):
    K = 1.12
    h = 1e-6
    v0, d1, _ = gk(phi, X0, K, rd, rf, s, T)
    rho_f = (gk(phi, X0, K, rd, rf + h, s, T)[0] - gk(phi, X0, K, rd, rf - h, s, T)[0]) / (2 * h)
    delta = phi * exp(-rf * T) * N(phi * d1)
    close(rho_f, -T * X0 * delta, 1e-6)
print(f"Q9  F={F:.6f} 1/F={1/F:.6f} E[1/X_T]={EinvX:.6f} ratio={exp(s*s*T):.6f}")

# ---- Q10  cupom cambial ---------------------------------------------------------------------------
ptax, Fdol, rpre, du, dc, sofr = 5.4000, 5.4270, 0.1150, 21, 30, 0.0430
fac_pre = (1 + rpre) ** (du / 252)
c = (ptax * fac_pre / Fdol - 1) * 360 / dc
close(fac_pre, 1.009112, 1e-6)
close(c, 0.049104, 1e-6)
dcdF = -ptax * fac_pre / Fdol ** 2 * 360 / dc * 0.001     # change in c for dF = +0.0010 BRL/USD
close(dcdF, -0.0022202, 1e-6)
Ffair = ptax * fac_pre / (1 + sofr * dc / 360)
close(Ffair, 5.429751, 1e-6)
spread_bp = (c - sofr) * 1e4
print(f"Q10 fac_pre={fac_pre:.6f} c={c:.6%} dc/dF(+0.001)={dcdF*1e4:.2f}bp F_if_c=SOFR={Ffair:.6f} spread={spread_bp:.1f}bp")
print("L10: all assertions passed")
