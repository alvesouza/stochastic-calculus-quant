"""L03 (Brownian motion and path construction): reproduce and assert every number in the answer key.

Run from anywhere: python Listas/check/L03-check.py  (deterministic: quadrature, sympy, fixed seeds).
"""
import numpy as np
import sympy as sp
from math import erf, exp, gamma, pi, sqrt
from scipy import integrate

Phi = lambda x: 0.5 * (1 + erf(x / sqrt(2)))
close = lambda a, b, tol=1e-9: abs(a - b) <= tol * max(1.0, abs(b))

# Gauss-Hermite (probabilists') nodes: exact for polynomial moments of N(0,1) up to degree 2*K-1.
z, w = np.polynomial.hermite_e.hermegauss(40)
w = w / w.sum()
Zs, Zy = np.meshgrid(z, z, indexing="ij")
W2 = np.outer(w, w)

# ---------------- Q1 (Arguin 3.1): Brownian moments, s = 0.7 < t = 1.9
s, t = 0.7, 1.9
Bs = sqrt(s) * Zs
Bt = Bs + sqrt(t - s) * Zy            # B_t = B_s + independent N(0, t-s)
E = lambda X: float((W2 * X).sum())
assert close(E(Bt**6), 15 * t**3)                                   # (a)
t1, t2, t3 = 0.4, 1.1, 2.5                                           # (b) disjoint increments
assert close(E((sqrt(t2 - t1) * Zs) * (sqrt(t3 - t2) * Zy)), 0.0)
assert close(E(Bs**2 * Bt**2), 2 * s**2 + s * t)                     # (c)
assert close(E(Bs * Bt**3), 3 * s * t)                               # (d)
# (e) odd total degree: E[B_s^10 B_t^11] = 0 by B -> -B symmetry (quadrature exact to degree 79)
assert abs(E(Bs**10 * Bt**11)) < 1e-9 * E(Bs**10 * Bt**12)

# ---------------- Q2 (Shreve II 3.2): E[W_t^2 - t | W_s = x] = x^2 - s
for x in (-1.3, 0.0, 2.2):
    assert close(float((w * ((x + sqrt(t - s) * z) ** 2 - t)).sum()), x**2 - s)

# ---------------- Q3 (Klebaner 3.7): Cholesky factor of min(t_i, t_j)
tt = np.array([0.5, 1.0, 2.0, 4.0])
dt = np.diff(np.concatenate([[0.0], tt]))
A = np.tril(np.ones((4, 4))) * np.sqrt(dt)[None, :]                 # A_ij = sqrt(t_j - t_{j-1}), j <= i
C = np.minimum.outer(tt, tt)
assert np.allclose(A @ A.T, C) and np.allclose(A, np.linalg.cholesky(C))

# ---------------- Q4 (Shreve II 3.4): first and cubic variation on a uniform grid
EabsZ = integrate.quad(lambda u: abs(u) * exp(-u * u / 2) / sqrt(2 * pi), -np.inf, np.inf)[0]
Eabs3 = integrate.quad(lambda u: abs(u) ** 3 * exp(-u * u / 2) / sqrt(2 * pi), -np.inf, np.inf)[0]
assert close(EabsZ, sqrt(2 / pi), 1e-8) and close(Eabs3, 2 * sqrt(2 / pi), 1e-8)
T, n = 1.0, 10_000
rng = np.random.default_rng(3)
dW = rng.standard_normal((200, n)) * sqrt(T / n)
fv, cv, qv = np.abs(dW).sum(1), (np.abs(dW) ** 3).sum(1), (dW**2).sum(1)
assert abs(fv.mean() - sqrt(2 * n * T / pi)) < 0.05                 # = 79.79
assert abs(fv.var() - T * (1 - 2 / pi)) < 0.1                       # = 0.3634
assert abs(cv.mean() - 2 * sqrt(2 / pi) * T**1.5 / sqrt(n)) < 1e-3  # = 0.01596
assert abs(qv.mean() - T) < 2e-3
assert close(sqrt(2 * n * T / pi), 79.7885, 1e-5) and close(2 * sqrt(2 / pi) / 100, 0.0159577, 1e-5)

# ---------------- Q5 (Shreve II 3.6): GBM transition density, f(y) = y
nu, sig, tau, x0 = 0.03, 0.4, 0.75, 1.7
p = lambda y: exp(-(np.log(y / x0) - nu * tau) ** 2 / (2 * sig**2 * tau)) / (sig * y * sqrt(2 * pi * tau))
assert close(integrate.quad(p, 0, np.inf)[0], 1.0, 1e-8)
assert close(integrate.quad(lambda y: y * p(y), 0, np.inf)[0], x0 * exp((nu + sig**2 / 2) * tau), 1e-8)

# ---------------- Q6 (Klebaner 3.8): B(s) | B(t) = b ~ N(s b / t, s (t - s) / t)
s6, t6, b6 = 1.0, 4.0, 2.0
Cst = np.array([[s6, s6], [s6, t6]])
mean = Cst[0, 1] / Cst[1, 1] * b6
var = Cst[0, 0] - Cst[0, 1] ** 2 / Cst[1, 1]
assert close(mean, 0.5) and close(var, 0.75)

# ---------------- Q7 (original): PCA vs Brownian bridge, n = 64, T = 1
n7, T7 = 64, 1.0
d7 = T7 / n7
ti = d7 * np.arange(1, n7 + 1)
C7 = np.minimum.outer(ti, ti)
k = np.arange(1, n7 + 1)
lam = d7 / 4 / np.sin((2 * k - 1) * pi / (2 * (2 * n7 + 1))) ** 2
V = 2 / sqrt(2 * n7 + 1) * np.sin(np.outer(np.arange(1, n7 + 1), (2 * k - 1)) * pi / (2 * n7 + 1))
assert np.allclose(C7 @ V, V * lam) and np.allclose(V.T @ V, np.eye(n7))
assert np.allclose(np.sort(lam)[::-1], np.sort(np.linalg.eigvalsh(C7))[::-1])
tr = C7.trace()
assert close(tr, 32.5) and close(lam.sum(), 32.5)
pca = np.cumsum(lam) / tr
print("lambda_1..4:", np.round(lam[:4], 5), " PCA shares k=1..4:", np.round(pca[:4], 5))
assert close(lam[0], 26.34639, 1e-5) and close(pca[0], 0.810658, 1e-5) and close(pca[1], 0.900767, 1e-5) and close(pca[3], 0.949817, 1e-5)


def bridge_matrix(n, T):
    """Columns = contribution of each bridge normal to W(t_1..t_n), bisection order (n = 2^m)."""
    A = np.zeros((n + 1, n))
    def fill(Z):                                 # W as a linear function of the normals
        W = np.zeros((Z.shape[0], n + 1)); W[:, n] = sqrt(T) * Z[:, 0]; kk, h = 1, n
        while h > 1:
            for left in range(0, n, h):
                mid, right = left + h // 2, left + h
                W[:, mid] = 0.5 * (W[:, left] + W[:, right]) + sqrt(T * h / (4 * n)) * Z[:, kk]; kk += 1
            h //= 2
        return W[:, 1:]
    return fill(np.eye(n)).T                     # row i = W(t_i) coefficients on Z_1..Z_n


Ab = bridge_matrix(n7, T7)
assert np.allclose(Ab @ Ab.T, C7)
bshare = np.cumsum((Ab**2).sum(0)) / tr
print("bridge shares k=1..4:", np.round(bshare[:4], 6))
assert close(bshare[0], 129 / 192) and close(bshare[3], 1 - 2.65625 / 32.5)   # 0.671875, 0.918269
assert close(bshare[1], 1 - 5.328125 / 32.5) and close(bshare[2], 1 - 3.9921875 / 32.5)
assert close(1 - 2.65625 / 32.5, 0.9182692, 1e-6) and close(1 - 5.328125 / 32.5, 0.8360577, 1e-6)
assert close(1 - 3.9921875 / 32.5, 0.8771635, 1e-6)
# conditional-variance sums used in the key: sum_{k=1}^{16} k(16-k) = 680, sum_{k=1}^{32} k(32-k) = 5456
assert sum(j * (16 - j) for j in range(1, 17)) == 680 and sum(j * (32 - j) for j in range(1, 33)) == 5456
assert close(4 * 680 / 4096, 0.6640625) and close(2 * 5456 / 4096, 2.6640625)

# ---------------- Q8 (Klebaner 3.13): P(M>=a) = P(|B|>=a) = P(M-B>=a) from density (3.16), t = 1, a = 0.7
t8, a8 = 1.0, 0.7
f = lambda x, y: sqrt(2 / pi) * (2 * y - x) / t8**1.5 * exp(-(2 * y - x) ** 2 / (2 * t8))
target = 2 * (1 - Phi(a8 / sqrt(t8)))
assert close(target, 0.4839273, 1e-6)
PM = integrate.dblquad(lambda x, y: f(x, y), a8, np.inf, lambda y: -np.inf, lambda y: y)[0]
PMB = integrate.dblquad(lambda x, y: f(x, y), 0, np.inf, lambda y: -np.inf, lambda y: y - a8)[0]
assert close(PM, target, 1e-7) and close(PMB, target, 1e-7)

# ---------------- Q9 (Klebaner 3.10): E T_x^r = (x^2/2)^r Gamma(1/2 - r)/sqrt(pi), r < 1/2
fT = lambda u, x: abs(x) / sqrt(2 * pi) * u**-1.5 * exp(-x * x / (2 * u))
for r, x in ((0.25, 1.5), (-1.0, 1.5), (0.4, 0.8)):
    num = integrate.quad(lambda u: u**r * fT(u, x), 0, 1, limit=200)[0] + integrate.quad(lambda u: u**r * fT(u, x), 1, np.inf, limit=200)[0]
    assert close(num, (x * x / 2) ** r * gamma(0.5 - r) / sqrt(pi), 1e-6), (r, x)
assert close((1.5**2 / 2) ** 0.25 * gamma(0.25) / sqrt(pi), 2.106659, 1e-6)
assert close((1.5**2 / 2) ** -1 * gamma(1.5) / sqrt(pi), 1 / 1.5**2)

# ---------------- Q10 (Shreve II 3.7): first passage of mu t + W(t) to m (inverse-Gaussian density)
def fp(u, m, mu):
    return m / sqrt(2 * pi * u**3) * exp(-(m - mu * u) ** 2 / (2 * u))
def I(g, m, mu):
    return integrate.quad(lambda u: g(u) * fp(u, m, mu), 0, np.inf, limit=400)[0]
m10 = 1.0
for mu in (0.5, -0.5):
    for al in (1.0, 0.3):
        assert close(I(lambda u: exp(-al * u), m10, mu), exp(m10 * mu - m10 * sqrt(2 * al + mu**2)), 1e-7)
assert close(I(lambda u: 1.0, m10, 0.5), 1.0, 1e-7)
assert close(I(lambda u: u, m10, 0.5), m10 / 0.5, 1e-6)                     # E tau = m/mu = 2
assert close(I(lambda u: 1.0, m10, -0.5), exp(-2 * m10 * 0.5), 1e-7)       # P(tau<inf) = e^{-1}
assert close(exp(0.5 - sqrt(2.25)), exp(-1)) and close(exp(-0.5 - sqrt(2.25)), exp(-2))

# ---------------- Q11 (Steele 4.6): exit time of (-A, A) and of (-a, b)
lmb, Asym, a_, b_ = sp.symbols("lambda A a b", positive=True)
phi = 1 / sp.cosh(Asym * sp.sqrt(2 * lmb))
ser = sp.series(phi, lmb, 0, 3).removeO()
m1 = -ser.coeff(lmb, 1); m2 = 2 * ser.coeff(lmb, 2)
assert sp.simplify(m1 - Asym**2) == 0 and sp.simplify(m2 - sp.Rational(5, 3) * Asym**4) == 0
th = sp.sqrt(2 * lmb)
U = sp.sinh(th * a_) / sp.sinh(th * (a_ + b_)); D = sp.sinh(th * b_) / sp.sinh(th * (a_ + b_))
for alpha in (th, -th):                           # both exponential martingales are satisfied
    expr = sp.exp(alpha * b_) * U + sp.exp(-alpha * a_) * D - 1
    for vals in ({a_: 0.7, b_: 1.9, lmb: 0.3}, {a_: 2.0, b_: 0.4, lmb: 1.7}):
        assert abs(float(expr.subs(vals))) < 1e-12
psi = sp.cosh(th * (b_ - a_) / 2) / sp.cosh(th * (a_ + b_) / 2)
for vals in ({a_: 0.7, b_: 1.9, lmb: 0.3}, {a_: 2.0, b_: 0.4, lmb: 1.7}):
    assert abs(float((U + D - psi).subs(vals))) < 1e-12
sa = sp.series(psi, lmb, 0, 3).removeO()
assert sp.simplify(-sa.coeff(lmb, 1) - a_ * b_) == 0
assert sp.simplify(2 * sa.coeff(lmb, 2) - a_ * b_ * (a_**2 + b_**2 + 3 * a_ * b_) / 3) == 0
assert sp.Rational(1 * 2 * (1 + 4 + 6), 3) == sp.Rational(22, 3)
# Bound used for analyticity: E exp(alpha^2 tau / 2) <= 1/cos(alpha A) for alpha A < pi/2; check by
# the known exact value 1/cos(A sqrt(2 eps)) = phi(-eps) at A = 1, eps = 0.5.
assert close(float(1 / sp.cos(1)), 1.8508157, 1e-6)

print("L03-check: all assertions passed")
