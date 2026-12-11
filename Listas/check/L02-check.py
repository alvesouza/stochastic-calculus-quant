"""L02 check: reproduces and asserts every number in lista-L02-probability-martingales-implied-rate.tex.

Run: python Listas/check/L02-check.py   (deterministic; exact fractions where the answer is exact)
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, exp, log, sqrt, isclose
import numpy as np
from scipy.integrate import quad

# ---------------- Q1: S-II Exercise 2.6 ----------------
P = {'a': Fr(1, 6), 'b': Fr(1, 3), 'c': Fr(1, 4), 'd': Fr(1, 4)}
X = {'a': 1, 'b': 1, 'c': -1, 'd': -1}
Y = {'a': 1, 'b': -1, 'c': 1, 'd': -1}
Z = {w: X[w] + Y[w] for w in P}
def cond_on_X(V):
    out = {}
    for x in (1, -1):
        A = [w for w in P if X[w] == x]
        m = sum(V[w] * P[w] for w in A) / sum(P[w] for w in A)
        out.update({w: m for w in A})
    return out
EYX, EZX = cond_on_X(Y), cond_on_X(Z)
assert EYX == {'a': Fr(-1, 3), 'b': Fr(-1, 3), 'c': 0, 'd': 0}
assert EZX == {'a': Fr(2, 3), 'b': Fr(2, 3), 'c': -1, 'd': -1}
for x in (1, -1):  # partial averaging on {X=1}, {X=-1}
    A = [w for w in P if X[w] == x]
    assert sum(EYX[w] * P[w] for w in A) == sum(Y[w] * P[w] for w in A)
    assert sum(EZX[w] * P[w] for w in A) == sum(Z[w] * P[w] for w in A)
assert sum(Y[w] * P[w] for w in 'ab') == Fr(-1, 6) and sum(Z[w] * P[w] for w in 'ab') == Fr(1, 3)
assert sum(Z[w] * P[w] for w in 'cd') == Fr(-1, 2)
assert all(EZX[w] - EYX[w] == X[w] for w in P)

# ---------------- Q2: S-II Exercise 2.2 ----------------
Pt = {'HH': Fr(1, 4), 'HT': Fr(1, 4), 'TH': Fr(1, 4), 'TT': Fr(1, 4)}
Pr = {'HH': Fr(4, 9), 'HT': Fr(2, 9), 'TH': Fr(2, 9), 'TT': Fr(1, 9)}
sX = [set(), {'HT', 'TH'}, {'HH', 'TT'}, set(Pt)]
sS1 = [set(), {'HH', 'HT'}, {'TH', 'TT'}, set(Pt)]
pr = lambda Q, A: sum(Q[w] for w in A)
assert all(pr(Pt, A & B) == pr(Pt, A) * pr(Pt, B) for A in sX for B in sS1)
A, B = {'HT', 'TH'}, {'HH', 'HT'}
assert pr(Pr, A & B) == Fr(2, 9) and pr(Pr, A) * pr(Pr, B) == Fr(8, 27)
assert pr(Pr, A & B) / pr(Pr, A) == Fr(1, 2)            # P{S1=8 | X=1}
assert pr(Pr, B) == Fr(2, 3)
assert pr(Pr, {'HH'}) / pr(Pr, {'HH', 'TT'}) == Fr(4, 5)  # P{S1=8 | X=0}
# Radon-Nikodym derivative dPt/dP and E[Z]=1
Zrn = {w: Pt[w] / Pr[w] for w in Pt}
assert Zrn == {'HH': Fr(9, 16), 'HT': Fr(9, 8), 'TH': Fr(9, 8), 'TT': Fr(9, 4)}
assert sum(Zrn[w] * Pr[w] for w in Pt) == 1

# ---------------- Q4: S-II Exercise 1.14 ----------------
lam, lamt = 2.0, 0.7
dens = lambda x: lamt / lam * exp(-(lamt - lam) * x - lam * x) * lam   # Z(x) times the P-density
assert isclose(quad(dens, 0, np.inf)[0], 1.0, rel_tol=1e-10)
for a in (0.3, 1.0, 4.0):
    assert isclose(quad(dens, 0, a)[0], 1 - exp(-lamt * a), rel_tol=1e-10)

# ---------------- Q5: S-I Exercises 2.4 and 2.5 ----------------
N = 10
for path in product((1, -1), repeat=N):
    M = np.concatenate([[0], np.cumsum(path)])
    I = np.concatenate([[0], np.cumsum(M[:-1] * np.diff(M))])
    assert all(I[n] == (M[n] ** 2 - n) / 2 for n in range(N + 1))
sig = 0.37
for m in range(-5, 6):  # one-step martingale check of S_n at every state value M_n=m
    Sn = lambda mm, n: exp(sig * mm) * (2 / (exp(sig) + exp(-sig))) ** n
    assert isclose(0.5 * Sn(m + 1, 4) + 0.5 * Sn(m - 1, 4), Sn(m, 3), rel_tol=1e-14)
assert 2 / (exp(sig) + exp(-sig)) < 1
# Markov property of I: E_n f(I_{n+1}) = g(I_n), g(x) = [f(x+sqrt(2x+n)) + f(x-sqrt(2x+n))]/2
f = lambda i: i ** 3 - 2 * i
for n in range(1, 8):
    for m in range(-n, n + 1, 2):
        In = (m * m - n) / 2
        lhs = 0.5 * (f(In + m) + f(In - m))
        s = sqrt(2 * In + n)
        assert isclose(lhs, 0.5 * (f(In + s) + f(In - s)), rel_tol=1e-12, abs_tol=1e-12)

# ---------------- Q6: S-I Exercise 3.4 (with Exercise 1.8) ----------------
S0, u, d, r = 4.0, 2.0, 0.5, 0.25
p, q, pt, qt = Fr(2, 3), Fr(1, 3), Fr(1, 2), Fr(1, 2)
paths = [''.join(w) for w in product('HT', repeat=3)]
def S_path(w):
    s, out = S0, [S0]
    for c in w:
        s *= u if c == 'H' else d
        out.append(s)
    return out
Zf = lambda w: (pt / p) ** w.count('H') * (qt / q) ** w.count('T')
zeta3 = {w: Zf(w) / Fr(5, 4) ** 3 for w in paths}
assert zeta3['HHH'] == Fr(27, 125) and float(zeta3['HHH']) == 0.216
assert float(zeta3['HHT']) == 0.432 and float(zeta3['HTT']) == 0.864 and float(zeta3['TTT']) == 1.728
Pp = {w: p ** w.count('H') * q ** w.count('T') for w in paths}
V3 = {w: max(Fr(sum(S_path(w))).limit_denominator() / 4 - 4, 0) for w in paths}
V0 = sum(zeta3[w] * V3[w] * Pp[w] for w in paths)
assert V0 == Fr(152, 125) and float(V0) == 1.216
# backward induction under the risk-neutral measure gives the same v0(4,4)
def v(w):
    if len(w) == 3:
        return V3[w]
    return Fr(4, 5) * (pt * v(w + 'H') + qt * v(w + 'T'))
assert v('') == V0 and v('H') == Fr(74, 25) and v('T') == Fr(2, 25)
zeta2 = lambda w2: Fr(5, 4) * (p * zeta3[w2 + 'H'] + q * zeta3[w2 + 'T'])  # zeta_2 = Z_2/(1+r)^2
assert zeta2('HT') == zeta2('TH') == Fr(18, 25)
assert zeta2('HT') == Zf('HT') / Fr(5, 4) ** 2
V2 = lambda w2: (p * zeta3[w2 + 'H'] * V3[w2 + 'H'] + q * zeta3[w2 + 'T'] * V3[w2 + 'T']) / zeta2(w2)
assert V2('HT') == 1 and V2('TH') == Fr(1, 5) and v('HT') == 1 and v('TH') == Fr(1, 5)
assert sum(zeta3[w] * Pp[w] for w in paths) == Fr(64, 125)   # price of 1 at time 3

# ---------------- Q7: S-I Exercise 5.2 ----------------
def gen_fn(p, alpha, K=20000):
    q = 1 - p   # P(tau1 = 2k+1) = Catalan_k p^{k+1} q^k, built by the term ratio (no overflow)
    tot, mean, pk = 0.0, 0.0, p
    for k in range(K):
        tot += alpha ** (2 * k + 1) * pk
        mean += (2 * k + 1) * pk
        pk *= 2 * (2 * k + 1) / (k + 2) * p * q
    return tot, mean
for p_, a_ in ((0.6, 0.9), (0.75, 0.5), (0.55, 0.99)):
    q_ = 1 - p_
    closed = (1 - sqrt(1 - 4 * p_ * q_ * a_ ** 2)) / (2 * q_ * a_)
    num, mean = gen_fn(p_, a_)
    assert isclose(num, closed, rel_tol=1e-10)
    assert isclose(mean, 1 / (2 * p_ - 1), rel_tol=1e-6)
assert isclose(gen_fn(0.6, 1.0)[0], 1.0, rel_tol=1e-9)        # P(tau1 < inf) = 1
p_, s_ = 0.6, 0.8   # e^{-sigma} = E[1{tau<inf} f(sigma)^{-tau}]
fs = p_ * exp(s_) + (1 - p_) * exp(-s_)
assert isclose(gen_fn(p_, 1 / fs)[0], exp(-s_), rel_tol=1e-10)

# ---------------- Q8: Hull 11.23 ----------------
r23 = -log(115 / 120)
assert round(r23, 4) == 0.0426 and round(100 * r23, 2) == 4.26

# ---------------- Q9: Hull 11.14 / 11.15 ----------------
D_div = 0.5 * exp(-0.10 * 2 / 12) + 0.5 * exp(-0.10 * 5 / 12)
pv_K = 30 * exp(-0.10 * 0.5)
put = 2 + pv_K + D_div - 29
assert round(D_div, 4) == 0.9713 and round(pv_K, 4) == 28.5369
assert round(put, 2) == 2.51 and round(put, 4) == 2.5082
assert round(3 - put, 2) == 0.49
assert round(30 - pv_K - D_div, 2) == 0.49           # same PV profit, read from the cash leg
assert round((2 - 3 + 29) * exp(0.05), 4) == 29.4356 # 28 invested at 10% for 6 months

assert round((3 - put) * exp(0.05), 3) == 0.517         # FV of the locked-in profit
# Q10: Hull Business Snapshot 12.1 box value
assert round(5 * exp(-0.08 * 2 / 12), 2) == 4.93

# ---------------- Q11: original, parity regression and box rate ----------------
T = 91 / 365
K = np.array([4800, 4900, 5000, 5100, 5200.])
C = np.array([273.50, 208.70, 154.00, 109.75, 75.75])
Pm = np.array([63.15, 97.50, 142.25, 196.50, 261.20])
h = np.array([1.4, 1.0, 0.8, 1.0, 1.4])
y, w = C - Pm, 1 / h ** 2
assert np.allclose(y, [210.35, 111.20, 11.75, -86.75, -185.45])
Kb = np.sum(w * K) / w.sum(); yb = np.sum(w * y) / w.sum()
Sxx = np.sum(w * (K - Kb) ** 2); Sxy = np.sum(w * (K - Kb) * (y - yb))
b = -Sxy / Sxx; a = yb + b * Kb
# same as statsmodels-free normal equations
Xd = np.column_stack([np.ones(5), -K]); W = np.diag(w)
ab = np.linalg.solve(Xd.T @ W @ Xd, Xd.T @ W @ y)
assert np.allclose(ab, [a, b])
e = y - (a - b * K); s2 = np.sum(w * e ** 2) / 3; se_b = sqrt(s2 / Sxx)
rhat = -log(b) / T; se_r = se_b / (b * T); Fhat = a / b
print(f"Kbar={Kb:.4f} ybar={yb:.5f} Sxx={Sxx:.2f} Sxy={Sxy:.3f} a={a:.4f} b={b:.6f} F={Fhat:.3f}")
print(f"r={rhat:.6f} s2={s2:.6f} se_b={se_b:.6f} se_r={se_r:.6f} wsum={w.sum():.6f}")
assert round(Kb, 4) == 5000.0 and round(w.sum(), 4) == 4.5829
assert round(yb, 4) == 12.1132
assert round(Sxx, 2) == 60816.33 and round(Sxy, 3) == -60182.755
assert round(b, 6) == 0.989582 and round(a, 2) == 4960.02
assert round(Fhat, 2) == 5012.24
assert round(rhat, 6) == 0.042005 and round(100 * rhat, 2) == 4.20
assert round(np.sum(w * e ** 2), 4) == 0.3477 and round(s2, 4) == 0.1159
assert round(se_b, 6) == 0.001380 and round(se_r, 5) == 0.00560
from scipy.stats import t as student_t
c975 = student_t.ppf(0.975, 3)
assert round(c975, 3) == 3.182
assert round(100 * (rhat - c975 * se_r), 2) == 2.42 and round(100 * (rhat + c975 * se_r), 2) == 5.98
# box on K1=4900, K2=5100
B = y[1] - y[3]; Dbox = B / 200; rbox = -log(Dbox) / T
assert round(B, 2) == 197.95 and round(Dbox, 5) == 0.98975 and round(rbox, 5) == 0.04132
# convention conversions (91 days)
tb_price = 1 - 0.0440 * 91 / 360; r_tb = -log(tb_price) / T
sofr_D = 1 / (1 + 0.0435 * 91 / 360); r_sofr = -log(sofr_D) / T
assert round(tb_price, 6) == 0.988878 and round(r_tb, 5) == 0.04486
assert round(r_sofr, 5) == 0.04386
assert round(1e4 * (rbox - r_tb)) == -35 and round(1e4 * (rbox - r_sofr)) == -25
assert round(1e4 * (rhat - r_tb)) == -29 and round(1e4 * (rhat - r_sofr)) == -19
assert round(np.sum(w * y), 4) == 55.5135 and round(w[0] * 200, 4) == 102.0408
assert np.allclose(np.round(e, 4), [0.3204, 0.1286, -0.3632, 0.0951, 0.3533])
assert round(-log(b), 6) == 0.010472 and round(T, 6) == 0.249315
assert round(1 + 0.0435 * 91 / 360, 7) == 1.0109958
assert round(1.0 / 200 / T, 3) == 0.020                # +-1 point on B -> +-2% in rate
print("L02 check: all assertions passed")
