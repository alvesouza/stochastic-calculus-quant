"""L01 (binomial model, American exercise): reproduces and asserts every number in the answer key.

Run: python Listas/check/L01-check.py   (deterministic; no randomness)
"""
from itertools import product
from math import exp, log, sqrt, comb, isclose

def close(a, b, tol=5e-4):
    assert abs(a - b) <= tol, (a, b)

# ---- Q2  Hull 13.14: derivative paying S_T^2 ------------------------------------------
S0, Su, Sd, r, T = 25.0, 27.0, 23.0, 0.10, 2/12
fu, fd = Su**2, Sd**2
delta = (fu - fd) / (Su - Sd)                      # 50 shares per derivative
close(delta, 50.0)
riskless = delta * Su - fu                         # 621
close(riskless, 621.0)
f = delta * S0 - riskless * exp(-r*T)
close(f, 639.3, 0.05)
p = (exp(r*T) - Sd/S0) / (Su/S0 - Sd/S0)
close(p, 0.6050)
close(exp(-r*T)*(p*fu + (1-p)*fd), f, 1e-9)
# general formula: f = S0^2 (u+d) e^{rT} - S0^2 u d ... check: E~[S_T^2] = S0^2[(u+d)e^{rT} - ud]
u, d = Su/S0, Sd/S0
close(exp(-r*T)*S0**2*((u+d)*exp(r*T) - u*d), f, 1e-9)
close(riskless*exp(-r*T), 610.74, 5e-3)
close(S0**2*exp(r*T), 635.50, 5e-3)
close(f - S0**2*exp(r*T), 3.76, 5e-3)
var_rn = p*Su**2 + (1-p)*Sd**2 - (S0*exp(r*T))**2
close(exp(-r*T)*var_rn, f - S0**2*exp(r*T), 1e-9)   # convexity value = e^{-rT} Var~(S_T)
print(f"Q2  delta={delta:.0f}  riskless={riskless:.0f}  p={p:.4f}  f={f:.2f}")

# ---- Q3  Hull 13.12-13.13: two-step call/put K=51 -------------------------------------
S0, u, d, r, dt, K = 50.0, 1.06, 0.95, 0.05, 0.25, 51.0
p = (exp(r*dt) - d) / (u - d); disc = exp(-r*dt)
close(p, 0.5689)
ST = [S0*u*u, S0*u*d, S0*d*d]                      # 56.18, 50.35, 45.125
C = disc**2 * (p*p*max(ST[0]-K, 0) + 2*p*(1-p)*max(ST[1]-K, 0) + (1-p)**2*max(ST[2]-K, 0))
P = disc**2 * (p*p*max(K-ST[0], 0) + 2*p*(1-p)*max(K-ST[1], 0) + (1-p)**2*max(K-ST[2], 0))
close(C, 1.635); close(P, 1.376)
close(C + K*exp(-r*2*dt), P + S0, 1e-9)           # parity
close(P + S0, 51.376); close(K*exp(-r*2*dt), 49.7408)
# nodes at step 1
PB = disc*(p*0 + (1-p)*(K-ST[1]))                  # node B (S=53)
PC = disc*(p*(K-ST[1]) + (1-p)*(K-ST[2]))          # node C (S=47.5)
close(PB, 0.2767); close(PC, 2.8664)
assert K - S0*u < PB and K - S0*d > PC             # exercise at C only
CB = disc*(p*(ST[0]-K))
# American put value at A
PA_am = disc*(p*PB + (1-p)*(K - S0*d))
assert PA_am > K - S0
print(f"Q3  p={p:.4f} C={C:.4f} P={P:.4f} P_B={PB:.4f} P_C={PC:.4f} P_Am={PA_am:.4f} CB={CB:.4f}")

# ---- Q4  Hull 13.27: real-world discount rates ----------------------------------------
S0, Su, Sd, K, r, T, mu = 20.0, 22.0, 18.0, 21.0, 0.12, 0.25, 0.16
p = (exp(r*T) - 0.9) / (1.1 - 0.9); close(p, 0.6523)
c = exp(-r*T)*p*1.0; close(c, 0.633)
pstar = (S0*exp(mu*T) - Sd) / (Su - Sd); close(pstar, 0.7041)
Rc = -log(c/(pstar*1.0))/T; close(Rc, 0.4256)
put = exp(-r*T)*(1-p)*(K-Sd); close(put, 1.0124)
close(put, c - S0 + K*exp(-r*T), 1e-12)          # parity
Ep = (1-pstar)*(K-Sd); close(Ep, 0.8878)
Rp = -log(put/Ep)/T; close(Rp, -0.525, 1e-3)
# betas: elasticities (Delta*S/V)
dc = (1-0)/(Su-Sd); dp = (0-3)/(Su-Sd)
close(dc*S0/c, 7.90, 0.01); close(dp*S0/put, -14.82, 0.01)
# elasticity identity e^{RT} = (Delta S0/V0) e^{mu T} + (1 - Delta S0/V0) e^{rT}
for D_, V_, R_ in ((dc, c, Rc), (dp, put, Rp)):
    w = D_*S0/V_
    close(log(w*exp(mu*T) + (1-w)*exp(r*T))/T, R_, 1e-12)
print(f"Q4  p={p:.4f} c={c:.4f} p*={pstar:.4f} Rc={Rc:.4f} put={put:.4f} E*[put]={Ep:.4f} Rp={Rp:.4f}"
      f" elast_c={dc*S0/c:.2f} elast_p={dp*S0/put:.2f}")

# ---- Q5  S-I Ex 1.9: additive +-10 tree, r=0, call K=80, N=5 -------------------------
price = sum(comb(5, k)/32 * max(80 + 10*(2*k-5) - 80, 0) for k in range(6))
close(price, 9.375, 1e-12)
# brute force over paths with state-dependent p_n=(1+r-d_n)/(u_n-d_n)
tot = 0.0
for w in product((1, -1), repeat=5):
    s, pr = 80.0, 1.0
    for x in w:
        un, dn = 1 + 10/s, 1 - 10/s
        pn = (1 - dn)/(un - dn); assert 0 < dn < 1 < un
        pr *= pn if x == 1 else 1 - pn
        s += 10*x
    tot += pr*max(s - 80, 0)
close(tot, 9.375, 1e-12)
# delta at time 0: (V1(H)-V1(T))/20
def v(n, s):
    if n == 5: return max(s-80, 0)
    return 0.5*v(n+1, s+10) + 0.5*v(n+1, s-10)
D0 = (v(1, 90) - v(1, 70))/20
print(f"Q5  call={price}  V1(H)={v(1,90)} V1(T)={v(1,70)} Delta0={D0}")

# ---- Q6  S-I Ex 4.1: American put/call/straddle, S0=4,u=2,d=1/2,r=1/4,K=4, N=3 --------
def amer(g, N=3, S0=4.0, u=2.0, d=0.5, r=0.25, american=True):
    p = (1+r-d)/(u-d)
    V = [g(S0*u**j*d**(N-j)) for j in range(N+1)]   # j = number of ups
    vals = {N: V}
    for n in range(N-1, -1, -1):
        V = [(p*V[j+1] + (1-p)*V[j])/(1+r) for j in range(n+1)]
        if american:
            V = [max(V[j], g(S0*u**j*d**(n-j))) for j in range(n+1)]
        vals[n] = V
    return vals
P = amer(lambda s: max(4-s, 0)); Cc = amer(lambda s: max(s-4, 0)); Ce = amer(lambda s: max(s-4, 0), american=False)
Sd_ = amer(lambda s: abs(4-s))
close(P[0][0], 0.928, 1e-12); close(Cc[0][0], 2.56, 1e-12); close(Ce[0][0], 2.56, 1e-12)
close(Sd_[0][0], 3.296, 1e-12)
assert Sd_[0][0] < P[0][0] + Cc[0][0]
print("Q6  put", P, "\n    call", Cc, "\n    straddle", Sd_)

# ---- Q7  Hull 21.7: CRR negative probability condition -------------------------------
def crr_p(r, q, sig, dt):
    a = exp((r-q)*dt); u = exp(sig*sqrt(dt)); return (a - 1/u)/(u - 1/u)
assert crr_p(0.05, 0.0, 0.01, 1.0) > 1          # sigma < (r-q) sqrt(dt): p>1, 1-p<0
assert crr_p(0.0, 0.05, 0.01, 1.0) < 0          # sigma < (q-r) sqrt(dt): p<0
assert 0 < crr_p(0.05, 0.0, 0.06, 1.0) < 1
# boundary: sigma = |r-q| sqrt(dt) gives p = 1 exactly
close(crr_p(0.05, 0.0, 0.05, 1.0), 1.0, 1e-12)
# Hull Example 21.6 FX numbers: sigma=0.04, r-rf=-0.04 -> threshold dt* = sigma^2/(r-q)^2 = 1 year
close(0.04**2/0.04**2, 1.0, 1e-12)
assert 0 < crr_p(0.06, 0.10, 0.04, 0.25) < 1 and crr_p(0.06, 0.10, 0.04, 1.5) < 0
print(f"Q7  CRR p checks passed; p(dt=0.25)={crr_p(0.06,0.10,0.04,0.25):.4f} p(dt=1.5)={crr_p(0.06,0.10,0.04,1.5):.4f}")

# ---- Q8  Hull 21.12: American call, discrete dividend --------------------------------
S, K, r, sig, T, N, D, tD = 20.0, 20.0, 0.03, 0.25, 0.25, 3, 2.0, 0.125
dt = T/N; u = exp(sig*sqrt(dt)); d = 1/u; a = exp(r*dt); p = (a-d)/(u-d)
close(u, 1.0748); close(p, 0.4993)
Sstar = S - D*exp(-r*tD); close(Sstar, 18.0075)
def node(n, j):  # j ups
    x = Sstar*u**j*d**(n-j)
    return x + (D*exp(-r*(tD - n*dt)) if n*dt < tD else 0.0)
V = [max(node(N, j)-K, 0) for j in range(N+1)]
for n in range(N-1, -1, -1):
    V = [max(exp(-r*dt)*(p*V[j+1]+(1-p)*V[j]), node(n, j)-K) for j in range(n+1)]
    if n == 1:
        close(node(1, 1), 21.3526); cont_up = None
close(V[0], 0.674, 5e-4)
# continuation value at step-1 up node vs exercise
n2 = [max(node(3, j)-K, 0) for j in range(4)]
n2 = [max(exp(-r*dt)*(p*n2[j+1]+(1-p)*n2[j]), node(2, j)-K) for j in range(3)]
cont = exp(-r*dt)*(p*n2[2] + (1-p)*n2[1])
close(n2[2], 1.1756); close(cont, 0.5855); assert node(1, 1) - K > cont
eur = exp(-r*dt)*p*cont
close(eur, 0.2917)
print(f"Q8  eur(no early ex)={eur:.4f}  u={u:.4f} p={p:.4f} S*={Sstar:.4f} up-node={node(1,1):.4f} cont={cont:.4f} V0={V[0]:.4f}")

# ---- Q9  S-I Ex 4.6/4.7: numeric illustration of bounds on the 3-period tree, K=5 ------
for K in (3.0, 4.0, 5.0, 6.0):
    Pam = amer(lambda s: max(K-s, 0))[0][0]
    Ceu = amer(lambda s: max(s-K, 0), american=False)[0][0]
    assert K/1.25**3 - 4 + Ceu - 1e-12 <= Pam <= K - 4 + Ceu + 1e-12, K
    # forced-exercise forward-like claim G_n = K - S_n: value K - S0 ; G_n = S_n - K: S0 - K/(1+r)^N
lo = 4/1.25**3 - 4 + 2.56; hi = 4 - 4 + 2.56
close(lo, 0.608, 1e-12); assert lo <= 0.928 <= hi
print("Q9  bounds (4.8.4)-(4.8.5) hold on the S-I tree for K=3,4,5,6")

# ---- Q10 Hull 21.29: moment matching -------------------------------------------------
import random
for (r, q, sig, dt) in [(0.05, 0.02, 0.2, 0.25), (0.1, 0.0, 0.4, 1/12)]:
    nu = r - q - sig**2/2
    lu, ld = nu*dt + sig*sqrt(dt), nu*dt - sig*sqrt(dt)
    m = 0.5*lu + 0.5*ld; var = 0.5*(lu-m)**2 + 0.5*(ld-m)**2
    close(m, nu*dt, 1e-15); close(var, sig**2*dt, 1e-15)
    # (b) Hull trinomial
    h = sig*sqrt(3*dt); k = sqrt(dt/(12*sig**2))*nu
    pu, pm, pd = k + 1/6, 2/3, -k + 1/6
    mt = (pu - pd)*h; vt = (pu + pd)*h**2 - mt**2
    close(mt, nu*dt, 1e-15); close(vt, sig**2*dt - nu**2*dt**2, 1e-15)
    # (c) 1/6, 2/3, 1/6 tree
    xs = [nu*dt + h, nu*dt, nu*dt - h]; ws = [1/6, 2/3, 1/6]
    mc = sum(w*x for w, x in zip(ws, xs)); vc = sum(w*(x-mc)**2 for w, x in zip(ws, xs))
    close(mc, nu*dt, 1e-15); close(vc, sig**2*dt, 1e-15)
    # risk-neutral drift error of the p=1/2 binomial: E[S_dt/S] = e^{nu dt} cosh(sig sqrt dt)
    err = exp(nu*dt)*0.5*(exp(sig*sqrt(dt)) + exp(-sig*sqrt(dt))) - exp((r-q)*dt)
    x2 = sig**2*dt
    rel = err/exp((r-q)*dt)
    assert abs(rel + x2**2/12) < x2**3         # = -sigma^4 dt^2/12 + O(dt^3)
    errc = exp(nu*dt)*(2/3 + (1/6)*(exp(h) + exp(-h))) - exp((r-q)*dt)
    assert abs(errc/exp((r-q)*dt)) < x2**3     # 1/6-2/3-1/6 tree: O(dt^3)
    k4 = (1/6)*h**4*2; close(k4, 3*sig**4*dt**2, 1e-15)   # 4th central moment = normal's
print("Q10 moment matching verified")
print("ALL L01 CHECKS PASSED")
