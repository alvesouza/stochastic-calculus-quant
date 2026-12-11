"""KPT Exercise 11.18: independence-chain and random-walk M-H for p(theta|y) propto exp(-|theta|/2)."""
import numpy as np

logp = lambda th: -0.5 * abs(th)


def independence(d, R=10_000, burn=100, seed=0):
    rng = np.random.default_rng(seed); th = 0.0; out = np.empty(R); acc = 0
    lq = lambda x: -0.5 * x * x / d**2                    # N(0, d^2) candidate density (kernel)
    for r in range(burn + R):
        c = d * rng.standard_normal()
        if np.log(rng.random()) < logp(c) - logp(th) + lq(th) - lq(c):
            th = c; acc += r >= burn
        if r >= burn:
            out[r - burn] = th
    return out.mean(), out.var(), acc / R


def random_walk(c, R=10_000, burn=100, seed=0):
    rng = np.random.default_rng(seed); th = 0.0; out = np.empty(R); acc = 0
    for r in range(burn + R):
        cand = th + c * rng.standard_normal()
        if np.log(rng.random()) < logp(cand) - logp(th):    # symmetric increment: q cancels
            th = cand; acc += r >= burn
        if r >= burn:
            out[r - burn] = th
    return out.mean(), out.var(), acc / R


if __name__ == "__main__":
    for d in (1.0, 2.0, 3.0, 6.0, 20.0, 100.0):
        print("independence d=%6.1f  mean %6.3f  var %6.3f  acc %5.3f" % ((d,) + independence(d, seed=118)))
    for c in (1.0, 2.0, 4.0, 6.0, 10.0):
        print("random walk  c=%6.1f  mean %6.3f  var %6.3f  acc %5.3f" % ((c,) + random_walk(c, seed=118)))
