"""L05 (SDEs, PDEs, Feynman-Kac) answer-key check: reproduces and asserts every number in
Listas/lista-L05-sdes-pdes-feynman-kac.tex. Deterministic (fixed seeds). Run: python L05-check.py"""
import math
import numpy as np
from scipy.stats import norm

def close(a, b, tol, what):
    assert abs(a - b) <= tol, f"{what}: {a} vs {b}"
    print(f"ok  {what}: {a:.6g}")

# ---------------- Q1 Oksendal 5.7: OU mean/variance, numeric illustration + MC
m, sig, X0, t = 1.0, 0.5, 3.0, 2.0
mean = m + (X0 - m) * math.exp(-t); var = sig**2 / 2 * (1 - math.exp(-2 * t))
rng = np.random.default_rng(5); n, P = 400, 200_000; h = t / n; x = np.full(P, X0)
a = math.exp(-h); s = sig * math.sqrt((1 - a * a) / 2)          # exact OU transition
for _ in range(n): x = m + (x - m) * a + s * rng.standard_normal(P)
close(mean, 1.270671, 1e-6, "Q1 E[X_2]"); close(var, 0.122711, 1e-6, "Q1 Var[X_2]")
close(x.mean(), mean, 4e-3, "Q1 MC mean"); close(x.var(), var, 3e-3, "Q1 MC var")

# ---------------- Q7 Hull 21.18: explicit FD American put
def hull_explicit(S0=20, K=21, r=0.10, sig=0.30, T=4/12, dS=4, M=10, N=4, american=True):
    dt = T / N; S = np.arange(M + 1) * dS
    f = np.maximum(K - S, 0.0)
    j = np.arange(1, M)
    a = (-0.5 * r * j * dt + 0.5 * sig**2 * j**2 * dt) / (1 + r * dt)
    b = (1 - sig**2 * j**2 * dt) / (1 + r * dt)
    c = (0.5 * r * j * dt + 0.5 * sig**2 * j**2 * dt) / (1 + r * dt)
    cols = [f.copy()]
    for _ in range(N):
        g = np.empty_like(f); g[0] = K; g[M] = 0.0
        g[1:M] = a * f[0:M-1] + b * f[1:M] + c * f[2:M+1]
        if american: g = np.maximum(g, K - S)
        f = g; cols.append(f.copy())
    return S, cols, b
S, cols, b = hull_explicit()
close(cols[-1][5], 1.56, 0.005, "Q7 American put at S=20 (Hull SSM: 1.56)")
print("   grid (rows S, cols 4..0 months):")
for i in range(10, -1, -1):
    print("   ", S[i], " ".join(f"{cols[k][i]:6.2f}" for k in range(4, -1, -1)))
close(b.min(), (1 - 0.09 * 81 / 12) / (1 + 0.1 / 12), 1e-12, "Q7 smallest b* (j=9)")
assert b.min() > 0
_, ceu, _ = hull_explicit(american=False)
close(ceu[-1][5], 1.4999, 5e-4, "Q7 European put on the same grid")
d1 = (math.log(20/21) + (0.1 + 0.045) / 3) / (0.3 * math.sqrt(1/3)); d2 = d1 - 0.3 * math.sqrt(1/3)
bs_put = 21 * math.exp(-0.1/3) * norm.cdf(-d2) - 20 * norm.cdf(-d1)
close(bs_put, 1.5523, 5e-4, "Q7 BSM European put")
close(cols[-1][5] + bs_put - ceu[-1][5], 1.6114, 5e-4, "Q7 control-variate American estimate")

# ---------------- Q8 Vasicek zero-coupon bond via Feynman-Kac
kap, th, sv, r0, T = 0.5, 0.04, 0.01, 0.03, 5.0
B = (1 - math.exp(-kap * T)) / kap
A = (th - sv**2 / (2 * kap**2)) * (B - T) - sv**2 * B**2 / (4 * kap)
P_fk = math.exp(A - B * r0)
mI = th * T + (r0 - th) * B
vI = sv**2 / kap**2 * (T - 2 * B + (1 - math.exp(-2 * kap * T)) / (2 * kap))
P_gauss = math.exp(-mI + vI / 2)
close(B, 1.835830, 1e-6, "Q8 B(5)"); close(A, -0.126102, 1e-6, "Q8 A(5)")
close(P_fk, 0.834287, 1e-6, "Q8 P(0,5)"); close(P_gauss, P_fk, 1e-12, "Q8 Gaussian-integral cross-check")
close(-math.log(P_fk) / T, 0.036235, 1e-6, "Q8 5y yield")

# ---------------- Q9 Euler vs Milstein for GBM: exact mean-square strong errors
mu, sg, X0, T = 0.05, 0.5, 1.0, 1.0
def exact_err(N, scheme):
    h = T / N
    EX2 = X0**2 * math.exp((2 * mu + sg**2) * T)
    if scheme == "euler":
        m2 = (1 + mu * h)**2 + sg**2 * h;           cr = math.exp(mu * h) * (1 + mu * h + sg**2 * h)
    else:
        m2 = (1 + mu * h)**2 + sg**2 * h + sg**4 * h**2 / 2
        cr = math.exp(mu * h) * (1 + mu * h + sg**2 * h + sg**4 * h**2 / 2)
    return EX2 - 2 * X0**2 * cr**N + X0**2 * m2**N
weak = lambda N: X0 * (math.exp(mu * T) - (1 + mu * T / N)**N)
for N in (4, 16, 64):
    e, mi = math.sqrt(exact_err(N, "euler")), math.sqrt(exact_err(N, "mil"))
    lead = sg**2 * X0 * math.exp((mu + sg**2 / 2) * T) * math.sqrt(T * (T / N) / 2)
    print(f"   N={N:3d}  Euler RMS={e:.5f}  leading={lead:.5f}  Milstein RMS={mi:.6f}  weak={weak(N):.3e}")
close(math.sqrt(exact_err(16, "euler")), 0.052391, 1e-6, "Q9 Euler RMS N=16")
close(math.sqrt(exact_err(16, "mil")), 0.0043187, 1e-7, "Q9 Milstein RMS N=16")
close(weak(16), 8.1957e-5, 1e-8, "Q9 Euler weak error N=16")
# slopes between N=16 and N=64 (h ratio 4)
sE = math.log(math.sqrt(exact_err(16, "euler")) / math.sqrt(exact_err(64, "euler"))) / math.log(4)
sM = math.log(math.sqrt(exact_err(16, "mil")) / math.sqrt(exact_err(64, "mil"))) / math.log(4)
close(sE, 0.5, 0.02, "Q9 Euler strong slope"); close(sM, 1.0, 0.03, "Q9 Milstein strong slope")
# MC confirmation with the same Brownian increments, N=16
rng = np.random.default_rng(9); P = 400_000; N = 16; h = T / N
dW = rng.standard_normal((P, N)) * math.sqrt(h)
XT = X0 * np.exp((mu - sg**2 / 2) * T + sg * dW.sum(1))
e = m_ = np.full(P, X0)
for k in range(N):
    e = e * (1 + mu * h + sg * dW[:, k])
    m_ = m_ * (1 + mu * h + sg * dW[:, k] + 0.5 * sg**2 * (dW[:, k]**2 - h))
close(math.sqrt(np.mean((XT - e)**2)), math.sqrt(exact_err(16, "euler")), 1.5e-3, "Q9 MC Euler RMS")
close(math.sqrt(np.mean((XT - m_)**2)), math.sqrt(exact_err(16, "mil")), 2e-4, "Q9 MC Milstein RMS")

# ---------------- Q10 theta-scheme amplification factors
sig, dx = 0.2, 0.02
close(dx**2 / sig**2, 0.01, 1e-15, "Q10 explicit max dtau")
mu_ = sig**2 * 0.1 / dx**2
g = lambda th, s2: (1 - (1 - th) * 2 * mu_ * s2) / (1 + th * 2 * mu_ * s2)   # s2 = sin^2(xi dx / 2) in [0, 1]
close(mu_, 10.0, 1e-12, "Q10 mu at dtau=0.1")
close(g(0.5, 1), -9 / 11, 1e-15, "Q10 CN g(pi)")
close(g(1.0, 1), 1 / 21, 1e-15, "Q10 implicit g(pi)")
close(g(0.0, 1), -19.0, 1e-12, "Q10 explicit g(pi)")
close((9 / 11)**10, 0.134431, 1e-6, "Q10 CN damping after 10 steps")
close(math.exp(-0.5 * sig**2 * (math.pi / dx)**2 * 0.1), 3.70e-22, 1e-24, "Q10 exact PDE damping of the pi-mode over one step")
print("all L05 checks passed")
