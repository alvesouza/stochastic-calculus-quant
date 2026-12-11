// Black-Scholes-Merton price and first-order Greeks (plus gamma) for European calls and puts.
// Header-only; grows in Unit 6 (vanna, volga, charm, speed, implied vol) and is reused by the
// Garman-Kohlhagen pricer in Unit 10 (q = foreign rate).
#pragma once

#include <cmath>
#include <numbers>

namespace qlib {

enum class OptionType { Call, Put };

/// Market and contract inputs. S spot, K strike, r and q continuously compounded domestic rate and
/// dividend (or foreign) yield, sigma volatility, T time to expiry in years.
/// Preconditions: S, K, sigma, T > 0 (the formulas divide by sigma*sqrt(T) and take log(S/K)).
struct BSInputs {
    double S, K, r, q, sigma, T;
};

/// Units: vega per unit of volatility (not per 1%), theta per year in calendar time (dV/dt = -dV/dT),
/// rho per unit of r.
struct BSResult {
    double price, delta, gamma, vega, theta, rho;
};

inline double norm_pdf(double x) {
    return std::exp(-0.5 * x * x) * std::numbers::inv_sqrtpi / std::numbers::sqrt2;
}

inline double norm_cdf(double x) { return 0.5 * std::erfc(-x / std::numbers::sqrt2); }

/// Closed-form BSM price and Greeks. Called by the tests, by the hedging experiment (Lab 06) and as
/// the control variate in the Monte Carlo labs. No input validation: callers own the preconditions.
inline BSResult black_scholes(OptionType type, const BSInputs& in) {
    const auto [S, K, r, q, sigma, T] = in;
    const double sqT = std::sqrt(T);
    const double vsT = sigma * sqT;
    const double d1 = (std::log(S / K) + (r - q + 0.5 * sigma * sigma) * T) / vsT;
    const double d2 = d1 - vsT;
    const double dq = std::exp(-q * T);
    const double dr = std::exp(-r * T);
    const double pdf = norm_pdf(d1);

    BSResult out{};
    out.gamma = dq * pdf / (S * vsT);
    out.vega = S * dq * pdf * sqT;
    const double decay = -S * dq * pdf * sigma / (2.0 * sqT);

    if (type == OptionType::Call) {
        const double Nd1 = norm_cdf(d1), Nd2 = norm_cdf(d2);
        out.price = S * dq * Nd1 - K * dr * Nd2;
        out.delta = dq * Nd1;
        out.theta = decay - r * K * dr * Nd2 + q * S * dq * Nd1;
        out.rho = K * T * dr * Nd2;
    } else {
        const double Nmd1 = norm_cdf(-d1), Nmd2 = norm_cdf(-d2);
        out.price = K * dr * Nmd2 - S * dq * Nmd1;
        out.delta = -dq * Nmd1;
        out.theta = decay + r * K * dr * Nmd2 - q * S * dq * Nmd1;
        out.rho = -K * T * dr * Nmd2;
    }
    return out;
}

}  // namespace qlib
