"""L06 (Girsanov, BSM, Greeks) answer-key check: reproduces and asserts every number in
Listas/lista-L06-girsanov-bsm-greeks.tex. Deterministic (fixed seeds). Run: python L06-check.py"""
import math
import numpy as np
from scipy.stats import norm
from scipy.integrate import quad

N, phi = norm.cdf, norm.pdf

def close(a, b, tol, what):
    assert abs(a - b) <= tol, f"{what}: {a} vs {b}"
    print(f"ok  {what}: {a:.6g}")

def bs(S, K, r, q, s, T, call=True):
    """Black-Scholes-Merton price with continuous yield q."""
    d1 = (math.log(S / K) + (r - q + s * s / 2) * T) / (s * math.sqrt(T)); d2 = d1 - s * math.sqrt(T)
    if call: return S * math.exp(-q * T) * N(d1) - K * math.exp(-r * T) * N(d2)
    return K * math.exp(-r * T) * N(-d2) - S * math.exp(-q * T) * N(-d1)

def d12(S, K, r, q, s, T):
    d1 = (math.log(S / K) + (r - q + s * s / 2) * T) / (s * math.sqrt(T)); return d1, d1 - s * math.sqrt(T)

# ---------------- Q1 S-II 5.3: delta = P-hat(S_T > K) = N(d+); MC under the share measure
S0, K, r, s, T = 100.0, 110.0, 0.03, 0.25, 0.5
d1, d2 = d12(S0, K, r, 0, s, T)
h = 1e-4; fd = (bs(S0 + h, K, r, 0, s, T) - bs(S0 - h, K, r, 0, s, T)) / (2 * h)
close(N(d1), 0.357214, 1e-6, "Q1 N(d+)"); close(fd, N(d1), 1e-8, "Q1 FD delta = N(d+)")
Z = np.random.default_rng(1).standard_normal(1_000_000)
ST_hat = S0 * np.exp((r + s * s / 2) * T + s * math.sqrt(T) * Z)   # dynamics under P-hat: drift r + sigma^2
close(np.mean(ST_hat > K), N(d1), 1.5e-3, "Q1 MC P-hat(S_T>K)"); print("    MC %.6f" % np.mean(ST_hat > K))

# ---------------- Q2 S-II 5.4: time-varying r(t), sigma(t)
rt = lambda t: 0.02 + 0.02 * t; st = lambda t: 0.20 + 0.10 * t
S0, K, T = 100.0, 100.0, 1.0
R = quad(rt, 0, T)[0] / T; Sig = math.sqrt(quad(lambda t: st(t)**2, 0, T)[0] / T)
close(R, 0.03, 1e-14, "Q2 R"); close(Sig, math.sqrt(0.19 / 3), 1e-14, "Q2 Sigma")
c = bs(S0, K, R, 0, Sig, T); close(c, 11.41279, 1e-4, "Q2 price")
# independent check: simulate log S step by step with the time-varying coefficients (midpoint rule)
rng = np.random.default_rng(3); P, n = 400_000, 50; dt = T / n; X = np.zeros(P); disc = 0.0
for k in range(n):
    tm = (k + 0.5) * dt
    X += (rt(tm) - st(tm)**2 / 2) * dt + st(tm) * math.sqrt(dt) * rng.standard_normal(P); disc += rt(tm) * dt
pay = math.exp(-disc) * np.maximum(S0 * np.exp(X) - K, 0)
close(X.var(), Sig**2 * T, 1e-3, "Q2 Var X (simulated)"); close(X.mean(), (R - Sig**2 / 2) * T, 2e-3, "Q2 E X (simulated)")
close(pay.mean(), c, 3 * pay.std() / math.sqrt(P), "Q2 MC price within 3 s.e.")
print("    MC price %.4f  s.e. %.4f" % (pay.mean(), pay.std() / math.sqrt(P)))
close(Sig, 0.251661, 1e-6, "Q2 Sigma value")

# ---------------- Q3 Hull 19.3
d1, _ = d12(1, 1, 0.10, 0, 0.25, 0.5)
close(d1, 0.3712, 1e-4, "Q3 d1"); close(N(d1), 0.6448, 1e-4, "Q3 delta")

# ---------------- Q5 Hull 19.18 at S=49, K=50, r=0.05, sigma=0.2, T=0.3846
S, K, r, s, T = 49, 50, 0.05, 0.2, 0.3846
d1, d2 = d12(S, K, r, 0, s, T)
for call in (True, False):
    V = bs(S, K, r, 0, s, T, call)
    D = N(d1) if call else N(d1) - 1; G = phi(d1) / (S * s * math.sqrt(T))
    Th = -S * phi(d1) * s / (2 * math.sqrt(T)) + (-r * K * math.exp(-r * T) * N(d2) if call else r * K * math.exp(-r * T) * N(-d2))
    close(Th + r * S * D + 0.5 * s * s * S * S * G - r * V, 0.0, 1e-12, f"Q5 (19.4) residual call={call}")
    print("    ", "call" if call else "put", "V=%.4f D=%.4f G=%.4f Th=%.4f" % (V, D, G, Th))
close(bs(S, K, r, 0, s, T), 2.4005, 1e-4, "Q5 call price")
# Q4 (Hull 19.23 (d)): theta_c - theta_p = -r K e^{-rT}
close(-4.30539 - (-1.85300), -r * K * math.exp(-r * T), 1e-4, "Q4 theta difference = -rKe^{-rT}")
close(-r * K * math.exp(-r * T), -2.45238, 1e-5, "Q4 -rKe^{-rT} at Hull's example"); close(G, 0.0655, 1e-4, "Q5 gamma")

# ---------------- Q6 Hull 19.14 (FX: q = r_f)
S, K, r, rf, s, T = 0.80, 0.81, 0.08, 0.05, 0.15, 7 / 12
d1, d2 = d12(S, K, r, rf, s, T)
D = math.exp(-rf * T) * N(d1); G = math.exp(-rf * T) * phi(d1) / (S * s * math.sqrt(T))
V = S * math.sqrt(T) * phi(d1) * math.exp(-rf * T)
Th = -S * phi(d1) * s * math.exp(-rf * T) / (2 * math.sqrt(T)) + rf * S * N(d1) * math.exp(-rf * T) - r * K * math.exp(-r * T) * N(d2)
Rho = K * T * math.exp(-r * T) * N(d2); Rhof = -T * S * math.exp(-rf * T) * N(d1)
close(d1, 0.1016, 1e-4, "Q6 d1"); close(d2, -0.0130, 1e-4, "Q6 d2")
close(D, 0.5250, 1e-4, "Q6 delta"); close(G, 4.206, 1e-3, "Q6 gamma"); close(V, 0.2355, 1e-4, "Q6 vega")
close(Th, -0.0399, 1e-4, "Q6 theta"); close(Rho, 0.2231, 1e-4, "Q6 rho"); close(Rhof, -0.2450, 1e-4, "Q6 rho_f")
e = 1e-6
close((bs(S, K, r, rf, s, T - e) - bs(S, K, r, rf, s, T + e)) / (2 * e), Th, 1e-7, "Q6 theta by FD")
close((bs(S, K, r + e, rf, s, T) - bs(S, K, r - e, rf, s, T)) / (2 * e), Rho, 1e-7, "Q6 rho by FD")
print("    per option: D=%.6f G=%.6f V=%.6f Th=%.6f Rho=%.6f Rhof=%.6f price=%.6f" % (D, G, V, Th, Rho, Rhof, bs(S, K, r, rf, s, T)))
close(-1000 * D, -525.0, 0.1, "Q6 position delta"); close(-1000 * Th / 365, 0.1093, 1e-4, "Q6 position theta per day")

# ---------------- Q7 Hull 19.28 futures options: numeric check of (a)-(d)
F, K, r, s, T = 40.0, 42.0, 0.05, 0.3, 0.75
d1 = (math.log(F / K) + s * s * T / 2) / (s * math.sqrt(T)); d2 = d1 - s * math.sqrt(T)
c = lambda F, r, s: math.exp(-r * T) * (F * N((math.log(F / K) + s * s * T / 2) / (s * math.sqrt(T))) - K * N((math.log(F / K) - s * s * T / 2) / (s * math.sqrt(T))))
close(F * phi(d1) - K * phi(d2), 0.0, 1e-12, "Q7 (a)")
print("    c=%.6f delta=%.6f vega=%.6f rho=%.6f" % (c(F, r, s), math.exp(-r * T) * N(d1), F * math.sqrt(T) * phi(d1) * math.exp(-r * T), -T * c(F, r, s)))
close((c(F + e, r, s) - c(F - e, r, s)) / (2 * e), math.exp(-r * T) * N(d1), 1e-7, "Q7 (b) delta")
close((c(F, r, s + e) - c(F, r, s - e)) / (2 * e), F * math.sqrt(T) * phi(d1) * math.exp(-r * T), 1e-6, "Q7 (c) vega")
close((c(F, r + e, s) - c(F, r - e, s)) / (2 * e), -T * c(F, r, s), 1e-7, "Q7 (d) rho = -cT")

# ---------------- Q8 Derman 3-3/3-4
for move, pnl in ((1.0, 0.0), (-1.0, 0.0), (4.0, 30.0)):
    close(100 * (-7.3 / 365 + 0.5 * 0.04 * move**2), pnl, 1e-12, f"Q8 P&L for dS={move}")

sig_impl = math.sqrt(2 * 7.3 / (100**2 * 0.04)); close(sig_impl, 0.191050, 1e-6, "Q8 vol implied by theta-gamma")
close(sig_impl * 100 / math.sqrt(365), 1.0, 1e-12, "Q8 one-day break-even move")

# ---------------- Q9 Derman 6-1/6-2
S = K = 2000.0; s = 0.20; tau = 0.25; v = s * math.sqrt(tau)
C = S * (N(v / 2) - N(-v / 2)); vega = S * math.sqrt(tau) * phi(v / 2)
close(C, 79.7552, 1e-4, "Q9 call"); close(vega, 398.444, 1e-3, "Q9 vega")
close(math.sqrt(math.pi / 4) * s * vega, 70.623, 1e-3, "Q9 coefficient of 1/sqrt(n)")
for n, sd, pct, pct2 in ((63 / 5, 19.896, 24.95, 24.97), (63, 8.898, 11.16, 11.17), (252, 4.449, 5.58, 5.58)):
    x = math.sqrt(math.pi / 4) * s / math.sqrt(n) * vega
    close(x, sd, 1e-3, f"Q9 sigma_HE n={n}"); close(100 * x / C, pct, 0.01, f"Q9 % of price n={n}")
    close(100 * math.sqrt(math.pi / (4 * n)), pct2, 0.01, f"Q9 (6.18) n={n}")
close(S * v / math.sqrt(2 * math.pi), 79.7885, 1e-4, "Q9 (6.17) approx")

# ---------------- Q10 higher-order Greeks with q != 0, closed forms vs central differences
S, K, r, q, s, T = 100.0, 110.0, 0.03, 0.01, 0.20, 1.0
d1, d2 = d12(S, K, r, q, s, T); eq = math.exp(-q * T); sq = s * math.sqrt(T)
Dc = eq * N(d1); G = eq * phi(d1) / (S * sq); Vg = S * eq * phi(d1) * math.sqrt(T)
vanna = -eq * phi(d1) * d2 / s; volga = Vg * d1 * d2 / s; speed = -G / S * (d1 / sq + 1)
charm_c = q * eq * N(d1) - eq * phi(d1) * (2 * (r - q) * T - d2 * sq) / (2 * T * sq)   # = -dDelta/dT
f = lambda **kw: bs(**{**dict(S=S, K=K, r=r, q=q, s=s, T=T), **kw})
hS, hs, hT = 1e-2, 1e-4, 1e-5
delta_fd = lambda **kw: (f(**{**kw, 'S': kw.get('S', S) + hS}) - f(**{**kw, 'S': kw.get('S', S) - hS})) / (2 * hS)
gamma_fd = lambda Sx: (f(S=Sx + hS) - 2 * f(S=Sx) + f(S=Sx - hS)) / hS**2
close((delta_fd(s=s + hs) - delta_fd(s=s - hs)) / (2 * hs), vanna, 1e-6, "Q10 vanna FD")
close((f(s=s + hs) - 2 * f() + f(s=s - hs)) / hs**2, volga, 1e-3, "Q10 volga FD")
close((gamma_fd(S + 0.1) - gamma_fd(S - 0.1)) / 0.2, speed, 1e-6, "Q10 speed FD")
close(-(delta_fd(T=T + hT) - delta_fd(T=T - hT)) / (2 * hT), charm_c, 1e-5, "Q10 charm FD")
print("    d1=%.6f d2=%.6f price=%.6f delta=%.6f gamma=%.6f vega=%.6f" % (d1, d2, f(), Dc, G, Vg))
print("    vanna=%.6f volga=%.6f speed=%.7f charm=%.6f" % (vanna, volga, speed, charm_c))
close(f(), 4.894675, 1e-6, "Q10 price"); close(Dc, 0.387171, 1e-6, "Q10 delta"); close(G, 0.019008, 1e-6, "Q10 gamma")
close(Vg, 38.015404, 1e-6, "Q10 vega"); close(vanna, 0.905814, 1e-6, "Q10 vanna"); close(volga, 25.050361, 1e-6, "Q10 volga")
close(speed, 7.28e-5, 1e-7, "Q10 speed"); close(charm_c, -0.124725, 1e-6, "Q10 charm (dDelta/dt, per year)")
close(charm_c / 365, -3.4171e-4, 1e-8, "Q10 charm per calendar day")
close(vanna * 0.01, 0.009058, 1e-6, "Q10 delta change for +1 vol point")
close(Vg * 0.01 + 0.5 * volga * 1e-4, f(s=0.21) - f(), 1e-4, "Q10 second-order vega expansion for +1 vol point")
print("all L06 checks passed")
