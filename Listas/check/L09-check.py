"""L09 (quasi-Monte Carlo, path construction): reproduces and asserts every number in the answer key.

Run: python Listas/check/L09-check.py   (deterministic; fixed seeds)
"""
from fractions import Fraction as Fr
from math import sqrt, pi, sin, exp, e
import numpy as np
from scipy.stats import qmc, t as student_t
from scipy.integrate import quad


def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)


def radical_inverse(n, b):
    x, f = Fr(0), Fr(1, b)
    while n:
        n, a = divmod(n, b)
        x += a * f
        f /= b
    return x


def star_disc_1d(pts):
    """Exact 1-D star discrepancy: 1/(2N) + max_i |x_(i) - (2i-1)/(2N)|."""
    x = sorted(pts)
    N = len(x)
    return Fr(1, 2 * N) + max(abs(x[i] - Fr(2 * i + 1, 2 * N)) for i in range(N))


def star_disc_brute(pts, grid=4096):
    """sup_t |#{x<t}/N - t| on a fine grid plus the points themselves (both one-sided limits)."""
    x = np.array(sorted(float(p) for p in pts))
    N = len(x)
    ts = np.unique(np.concatenate([np.linspace(0, 1, grid + 1), x, np.minimum(x + 1e-12, 1)]))
    cnt = np.searchsorted(x, ts, side="left")
    return np.max(np.abs(cnt / N - ts))


# ---- Q1  van der Corput / Halton and 1-D discrepancy -----------------------------------------
phi2 = [radical_inverse(n, 2) for n in range(8)]
phi3 = [radical_inverse(n, 3) for n in range(8)]
assert phi2 == [Fr(k, 8) for k in (0, 4, 2, 6, 1, 5, 3, 7)]
assert phi3 == [Fr(0), Fr(1, 3), Fr(2, 3), Fr(1, 9), Fr(4, 9), Fr(7, 9), Fr(2, 9), Fr(5, 9)]
assert sorted(phi2) == [Fr(k, 8) for k in range(8)]
D = {N: star_disc_1d(phi2[:N]) for N in (1, 2, 3, 4, 5, 8)}
assert D == {1: 1, 2: Fr(1, 2), 3: Fr(1, 2), 4: Fr(1, 4), 5: Fr(7, 20), 8: Fr(1, 8)}, D
for N in D:
    close(star_disc_brute(phi2[:N]), float(D[N]), 1e-6)
print("Q1  phi2:", [str(v) for v in phi2], " phi3:", [str(v) for v in phi3])
print("    D*_N:", {N: str(v) for N, v in D.items()})

# ---- Q2  Koksma inequality in 1-D --------------------------------------------------------------
Q = sum(Fr(k, 8) ** 2 for k in range(8)) / 8
assert Q == Fr(35, 128)
err = Fr(1, 3) - Q
assert err == Fr(23, 384)
Qc = sum(Fr(2 * k + 1, 16) ** 2 for k in range(8)) / 8
assert Qc == Fr(85, 256) and Fr(1, 3) - Qc == Fr(1, 768)
assert star_disc_1d([Fr(2 * k + 1, 16) for k in range(8)]) == Fr(1, 16)
print(f"Q2  Q={Q}={float(Q):.7f} err={err}={float(err):.7f} bound=1/8;  centred Q={Qc} err=1/768={1/768:.7f} bound=1/16")
# Vitali variation of 1{u1+u2<=1} on an m x m grid: m cells on the anti-diagonal give |-1| each
for m in (4, 16, 64):
    f = lambda a, b: 1 if a + b <= m else 0            # grid indices: u = a/m, v = b/m
    V = sum(abs(f(i + 1, j + 1) - f(i + 1, j) - f(i, j + 1) + f(i, j)) for i in range(m) for j in range(m))
    assert V == 2 * m - 1                             # m cells with i+j=m-1, m-1 cells with i+j=m

# ---- Q3  Sobol in 2-D by hand ------------------------------------------------------------------
m = [1]
for k in range(1, 4):
    m.append((2 * m[-1]) ^ m[-1])          # polynomial x+1: m_k = 2 m_{k-1} xor m_{k-1}
assert m == [1, 3, 5, 15]
B = 4                                      # bits used
v1 = [1 << (B - 1 - k) for k in range(B)]               # van der Corput: 1/2,1/4,1/8,1/16
v2 = [m[k] << (B - 1 - k) for k in range(B)]            # m_k/2^k in B-bit integers
x = [0, 0]
pts = [(0.0, 0.0)]
for n in range(7):
    c = (~n & (n + 1)).bit_length() - 1                 # index of lowest zero bit of n (0-based)
    x = [x[0] ^ v1[c], x[1] ^ v2[c]]
    pts.append((x[0] / 2 ** B, x[1] / 2 ** B))
expected = [(0, 0), (.5, .5), (.75, .25), (.25, .75), (.375, .375), (.875, .875), (.625, .125), (.125, .625)]
assert pts == expected, pts
sc = qmc.Sobol(2, scramble=False).random_base2(3)
assert np.allclose(sc, np.array(expected))
for a in range(4):                                       # elementary boxes 2^-a x 2^-(3-a)
    bb = 3 - a
    cnt = {}
    for p in pts:
        key = (int(p[0] * 2 ** a), int(p[1] * 2 ** bb))
        cnt[key] = cnt.get(key, 0) + 1
    assert len(cnt) == 8 and set(cnt.values()) == {1}
print("Q3  m_k =", m, " points:", pts, " (0,3,2)-net OK, matches scipy")

# ---- Q4  Gray code -----------------------------------------------------------------------------
g = lambda n: n ^ (n >> 1)
for mm in range(1, 11):
    assert sorted(g(n) for n in range(2 ** mm)) == list(range(2 ** mm))
for n in range(5000):
    c = (~n & (n + 1)).bit_length() - 1
    assert g(n) ^ g(n + 1) == 1 << c
print("Q4  Gray-code identities verified for n < 5000")

# ---- Q5  RQMC: random shift --------------------------------------------------------------------
rng = np.random.default_rng(2026)
N = 16
deltas = rng.random(200000)
est = ((np.arange(N)[:, None] / N + deltas[None, :]) % 1.0).mean(axis=0)
close(est.mean(), 0.5, 2e-4)
close(est.var(), 1 / (12 * N ** 2), 2e-6)
# replicate data printed in the statement (scrambled Sobol, N=2^6, f=exp(u1+u2), R=8)
reps = []
for r in range(8):
    u = qmc.Sobol(2, scramble=True, seed=100 + r).random_base2(6)
    reps.append(np.exp(u.sum(axis=1)).mean())
reps_printed = [round(float(v), 6) for v in reps]
print("Q5  replicates:", reps_printed)
rp = np.array(reps_printed)
mean, s = rp.mean(), rp.std(ddof=1)
tq = student_t.ppf(0.975, 7)
close(tq, 2.364624, 1e-6)
hw = tq * s / sqrt(8)
true = (e - 1) ** 2
print(f"    mean={mean:.6f} s={s:.6f} hw={hw:.6f} CI=[{mean-hw:.6f},{mean+hw:.6f}] true={true:.6f}")
assert mean - hw <= true <= mean + hw

# ---- Q6  Arguin 2.11 ---------------------------------------------------------------------------
C = np.array([[3, 1, 1], [1, 3, -1], [1, -1, 3]], float)
lam, V = np.linalg.eigh(C)
assert np.allclose(lam, [1, 4, 4]) and np.isclose(np.linalg.det(C), 16)
L = np.linalg.cholesky(C)
Lx = np.array([[sqrt(3), 0, 0], [1 / sqrt(3), sqrt(8 / 3), 0], [1 / sqrt(3), -sqrt(2 / 3), sqrt(2)]])
assert np.allclose(L, Lx)
Linv = np.array([[1 / sqrt(3), 0, 0], [-1 / sqrt(24), 3 / sqrt(24), 0], [-1 / (2 * sqrt(2)), 1 / (2 * sqrt(2)), 2 / (2 * sqrt(2))]])
assert np.allclose(Linv @ L, np.eye(3)) and np.allclose(Linv @ C @ Linv.T, np.eye(3))
A_pca = np.column_stack([2 * np.array([1, 1, 0]) / sqrt(2), 2 * np.array([1, -1, 2]) / sqrt(6), np.array([1, -1, -1]) / sqrt(3)])
assert np.allclose(A_pca @ A_pca.T, C)
print("Q6  eigenvalues", lam, " Cholesky and PCA roots verified")

# ---- Q7  Arguin 2.6 ----------------------------------------------------------------------------
Cb = np.array([[3 / 16, 1 / 16], [1 / 16, 3 / 16]])
assert np.isclose(np.linalg.det(Cb), 1 / 32) and np.allclose(np.linalg.inv(Cb), [[6, -2], [-2, 6]])
integrand = lambda th: (1 - exp(-(3 - sin(2 * th)))) / (2 * (3 - sin(2 * th)))
P = 2 * sqrt(2) / pi * quad(integrand, 0, 2 * pi)[0]
# Monte Carlo cross-check
z = np.random.default_rng(7).multivariate_normal([0, 0], Cb, size=2_000_000)
pm = np.mean((z ** 2).sum(axis=1) <= 1)
close(P, pm, 1.5e-3)
print(f"Q7  P(M1/4^2+M3/4^2<=1) = {P:.6f}   (MC {pm:.4f})")

# ---- Q9  Brownian bridge for d=4 and effective dimension of the average ------------------------
t = np.array([0.25, 0.5, 0.75, 1.0])
Cw = np.minimum.outer(t, t)
r8 = 1 / sqrt(8)
A_br = np.array([[.25, .25, r8, 0], [.5, .5, 0, 0], [.75, .25, 0, r8], [1, 0, 0, 0]])
assert np.allclose(A_br @ A_br.T, Cw)
A_inc = np.tril(np.ones((4, 4))) * 0.5
assert np.allclose(A_inc @ A_inc.T, Cw)
lw, Vw = np.linalg.eigh(Cw)
idx = lw.argsort()[::-1]
A_pc = Vw[:, idx] * np.sqrt(lw[idx])
assert np.allclose(A_pc @ A_pc.T, Cw)
w = np.full(4, 0.25)
var_avg = w @ Cw @ w
assert np.isclose(var_avg, 30 / 64)
for name, A in (("incremental", A_inc), ("bridge", A_br), ("PCA", A_pc)):
    load2 = (w @ A) ** 2
    frac = np.cumsum(load2) / var_avg
    dT = int(np.argmax(frac >= 0.95)) + 1
    print(f"Q9  {name:11s} loadings^2={np.round(load2, 6)} cum.frac={np.round(frac, 4)} d_T(0.95)={dT}")
close(np.cumsum((w @ A_inc) ** 2)[0] / var_avg, 8 / 15, 1e-12)
close(np.cumsum((w @ A_br) ** 2)[0] / var_avg, 5 / 6, 1e-12)
close(np.cumsum((w @ A_br) ** 2)[1] / var_avg, 29 / 30, 1e-12)

# ---- Q10  eigenvalues of min(i,j) ---------------------------------------------------------------
for d in (2, 4, 7, 16, 50):
    M = np.minimum.outer(np.arange(1, d + 1), np.arange(1, d + 1)).astype(float)
    th = (2 * np.arange(1, d + 1) - 1) * pi / (2 * d + 1)
    lam_f = 1 / (4 * np.sin(th / 2) ** 2)
    assert np.allclose(np.sort(np.linalg.eigvalsh(M)), np.sort(lam_f))
    v1 = np.sin(np.arange(1, d + 1) * th[0])
    assert np.allclose(M @ v1, lam_f[0] * v1)
lam1 = 0.25 / (4 * sin(pi / 18) ** 2)
close(lam1, 2.07272, 1e-5)
close(lam1 / 2.5, 0.829086, 1e-6)
close(lw.max(), lam1, 1e-12)
for d in (10, 100, 10000):
    Dl = 1 / d
    close(Dl / (4 * sin(pi / (2 * (2 * d + 1))) ** 2) / (Dl * d * (d + 1) / 2), 8 / pi ** 2, 0.04 * 10 / d + 1e-4)
print(f"Q10 lambda1={lam1:.5f} share={lam1/2.5:.6f} limit 8/pi^2={8/pi**2:.6f}")
print("L09: all assertions passed")
