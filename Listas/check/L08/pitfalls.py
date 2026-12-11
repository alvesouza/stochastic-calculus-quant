"""L08 Q10: two AAD pitfalls on one path, shown with the tape of aad_mc.Var.

Run: python pitfalls.py      (deterministic: one fixed normal z = 0.5)
"""
import math
from aad_mc import Var, exp, pos, sweep

S0, K, r, sigma, T, z = 100.0, 100.0, 0.03, 0.2, 1.0, 0.5


def path(payoff):
    """Tape one path, sweep back from the payoff; return (tape listing, S0bar, sigmabar, rbar)."""
    Var.tape.clear()
    s0, sg, rr = Var(S0), Var(sigma), Var(r)
    ST = s0 * exp((rr - 0.5 * sg * sg) * T + sg * math.sqrt(T) * z)
    P = exp(-rr * T) * payoff(ST)
    P.adj = 1.0
    sweep(0, len(Var.tape))
    idx = {id(n): i for i, n in enumerate(Var.tape)}
    rows = [(i, n.v, [(idx[id(p)], d) for p, d in n.parents]) for i, n in enumerate(Var.tape)]
    return rows, s0.adj, sg.adj, rr.adj


def digital_if(ST):          # if (ST > K) return 1.0: a double constant enters the graph
    return 1.0 if ST.v > K else 0.0


def call_cast(ST):           # float(ST) cuts the graph: a new leaf with no parents
    return pos(Var(float(ST.v)) - K)


def call_ok(ST):
    return pos(ST - K)


if __name__ == "__main__":
    for name, f in [("digital via if", digital_if), ("call, cast to double", call_cast),
                    ("call, active", call_ok)]:
        rows, ds, dv, dr = path(f)
        print(f"--- {name}: S0bar={ds:.6f} sigmabar={dv:.6f} rbar={dr:.6f}")
        for i, v, par in rows:
            print(f"  {i:2d} v={v:10.5f} parents={[(j, round(d, 5)) for j, d in par]}")
