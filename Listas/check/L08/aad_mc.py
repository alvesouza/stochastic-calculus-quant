"""L08 Q9: minimal reverse-mode tape (operator overloading) and a pathwise-adjoint MC pricer
for a Black-Scholes call. Per-path taping: record, sweep back to a mark, rewind.

Run: python aad_mc.py        (fixed seed, deterministic)
"""
import math
import numpy as np


class Var:
    """Active number: value, (parent, local partial) pairs, adjoint. Every Var is taped."""
    tape = []
    __slots__ = ("v", "parents", "adj")

    def __init__(self, v, parents=()):
        self.v, self.parents, self.adj = v, parents, 0.0
        Var.tape.append(self)

    def __add__(a, b):
        if isinstance(b, Var):
            return Var(a.v + b.v, ((a, 1.0), (b, 1.0)))
        return Var(a.v + b, ((a, 1.0),))

    def __sub__(a, b):
        if isinstance(b, Var):
            return Var(a.v - b.v, ((a, 1.0), (b, -1.0)))
        return Var(a.v - b, ((a, 1.0),))

    def __mul__(a, b):
        if isinstance(b, Var):
            return Var(a.v * b.v, ((a, b.v), (b, a.v)))
        return Var(a.v * b, ((a, b),))

    def __neg__(a):
        return Var(-a.v, ((a, -1.0),))

    __radd__, __rmul__ = __add__, __mul__


def exp(a):
    e = math.exp(a.v)
    return Var(e, ((a, e),))


def pos(a):
    """max(a, 0); local partial 1 on the branch a > 0, else 0."""
    return Var(a.v, ((a, 1.0),)) if a.v > 0 else Var(0.0, ((a, 0.0),))


def sweep(lo, hi):
    """Propagate adjoints from tape[hi-1] down to tape[lo] (adjoints accumulate with +=)."""
    for node in reversed(Var.tape[lo:hi]):
        for p, d in node.parents:
            p.adj += d * node.adj


def run(M=200_000, seed=2026, S0=100.0, K=100.0, r=0.03, sigma=0.2, T=1.0):
    Var.tape.clear()
    s0, sg, rr = Var(S0), Var(sigma), Var(r)               # inputs (leaves)
    drift = (rr - 0.5 * sg * sg) * T                        # set-up: recorded once
    vol = sg * math.sqrt(T)
    disc = exp(-rr * T)
    mark = len(Var.tape)
    z = np.random.default_rng(seed).standard_normal(M)
    pay = np.empty(M)
    per_path = None
    for i, zi in enumerate(z):
        ST = s0 * exp(drift + vol * float(zi))
        P = disc * pos(ST - K)
        pay[i] = P.v
        P.adj = 1.0
        sweep(mark, len(Var.tape))                          # path nodes -> set-up nodes
        per_path = len(Var.tape) - mark
        del Var.tape[mark:]                                 # rewind
    sweep(0, mark)                                          # set-up adjoints, summed over paths
    aad = {"price": pay.mean(), "delta": s0.adj / M, "vega": sg.adj / M, "rho": rr.adj / M}

    # closed-form pathwise estimators on the same normals
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * math.sqrt(T) * z)
    itm = ST > K
    D = math.exp(-r * T)
    est = {"price": D * np.maximum(ST - K, 0.0),
           "delta": D * itm * ST / S0,
           "vega": D * itm * ST * (math.sqrt(T) * z - sigma * T),
           "rho": D * itm * K * T}
    cf = {k: v.mean() for k, v in est.items()}
    se = {k: v.std(ddof=1) / math.sqrt(M) for k, v in est.items()}

    N = lambda x: 0.5 * math.erfc(-x / math.sqrt(2))
    d1 = (math.log(S0 / K) + (r + 0.5 * sigma**2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    ex = {"price": S0 * N(d1) - K * D * N(d2), "delta": N(d1),
          "vega": S0 * math.exp(-0.5 * d1 * d1) / math.sqrt(2 * math.pi) * math.sqrt(T),
          "rho": K * T * D * N(d2)}
    return aad, cf, se, ex, mark, per_path


if __name__ == "__main__":
    aad, cf, se, ex, mark, per_path = run()
    print(f"set-up nodes = {mark}, nodes per path = {per_path}")
    print(f"{'':6s}{'AAD':>12s}{'closed-form':>13s}{'|diff|':>10s}{'s.e.':>9s}{'exact':>10s}{'z':>7s}")
    for k in aad:
        print(f"{k:6s}{aad[k]:12.6f}{cf[k]:13.6f}{abs(aad[k]-cf[k]):10.1e}{se[k]:9.4f}"
              f"{ex[k]:10.4f}{(aad[k]-ex[k])/se[k]:7.2f}")
