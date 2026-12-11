// Checks: put-call parity to 1e-12 and every analytic Greek against a central finite difference
// (tolerance 1e-6, relative to max(1, |Greek|)). Exit code 0 = pass; CTest reads it.
#include <qlib/black_scholes.hpp>

#include <algorithm>
#include <cmath>
#include <cstdio>
#include <functional>

using qlib::BSInputs;
using qlib::OptionType;

static int failures = 0;

static void check(const char* what, double got, double want, double tol) {
    const double err = std::abs(got - want) / std::max(1.0, std::abs(want));
    if (err > tol) {
        std::printf("FAIL %-28s got %.12g want %.12g (rel err %.3g)\n", what, got, want, err);
        ++failures;
    }
}

// Central difference of the price in one input; h is the absolute bump.
static double fd(OptionType t, BSInputs in, double BSInputs::*field, double h) {
    BSInputs up = in, dn = in;
    up.*field += h;
    dn.*field -= h;
    return (qlib::black_scholes(t, up).price - qlib::black_scholes(t, dn).price) / (2.0 * h);
}

int main() {
    const BSInputs cases[] = {
        {100.0, 100.0, 0.05, 0.00, 0.20, 1.00},  // ATM, no dividend
        {100.0, 80.0, 0.03, 0.02, 0.35, 0.50},   // ITM call
        {100.0, 130.0, 0.01, 0.04, 0.15, 2.00},  // OTM call, q > r
        {1.10, 1.12, 0.04, 0.03, 0.08, 0.25},    // FX-like (Garman-Kohlhagen: q = foreign rate)
    };

    for (const auto& in : cases) {
        const auto c = qlib::black_scholes(OptionType::Call, in);
        const auto p = qlib::black_scholes(OptionType::Put, in);
        const double fwd_pv = in.S * std::exp(-in.q * in.T) - in.K * std::exp(-in.r * in.T);
        check("put-call parity", c.price - p.price, fwd_pv, 1e-12);

        for (OptionType t : {OptionType::Call, OptionType::Put}) {
            const auto g = qlib::black_scholes(t, in);
            // Bump scaled to the spot's one-sd move; a fixed 0.1% of S is too coarse at low vol.
            const double hS = 1e-3 * in.S * in.sigma * std::sqrt(in.T);
            check("delta vs FD", g.delta, fd(t, in, &BSInputs::S, hS), 1e-6);

            BSInputs up = in, dn = in;
            up.S += hS;
            dn.S -= hS;
            const double gamma_fd =
                (qlib::black_scholes(t, up).delta - qlib::black_scholes(t, dn).delta) / (2.0 * hS);
            check("gamma vs FD of delta", g.gamma, gamma_fd, 1e-6);

            check("vega vs FD", g.vega, fd(t, in, &BSInputs::sigma, 1e-5), 1e-6);
            check("rho vs FD", g.rho, fd(t, in, &BSInputs::r, 1e-5), 1e-6);
            check("theta vs -dV/dT", g.theta, -fd(t, in, &BSInputs::T, 1e-5), 1e-6);
        }
    }

    std::printf(failures == 0 ? "all Black-Scholes checks passed\n" : "%d check(s) failed\n", failures);
    return failures == 0 ? 0 : 1;
}
