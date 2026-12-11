---
id: quant-research
title: Quantitative research
tier: 2
applyTo: "**/{research,strategies,backtest,features,alpha,signals}/**, **/*.ipynb"
skills: [quant]
owner: quant-team
---

The failure mode of quantitative research is not a crash. It is a backtest that looks
excellent and is wrong. Every rule here exists because a specific class of silent
error produces beautiful, unprofitable equity curves.

## Non-negotiable

1. **Point-in-time correctness.** Every feature at timestamp `t` uses only data that
   was *observable* at `t`, including revisions. Fundamentals use the filing/restatement
   date, not the period-end date. Index membership uses as-of membership.
   *Why:* lookahead is the most common and most flattering bug in the field, and it is
   invisible in the output — the curve just looks good.
   *Check:* every join to a slow-moving table is an as-of join on `available_at`, never
   an equality join on `date`.

2. **No survivorship bias.** The universe includes delisted, merged, and bankrupt
   instruments over the whole backtest window, with their terminal returns.
   *Why:* a universe of today's survivors has already conditioned on success.

3. **Corporate actions applied consistently.** One adjustment convention for splits,
   dividends, and spinoffs, applied identically in research and production. Document
   whether prices are total-return adjusted, and never mix conventions in one series.

4. **Timestamps are UTC, timezone-aware, and distinguish event time from arrival time.**
   Store both. Signals key on arrival time; analysis may use event time.
   *Why:* the gap between the two *is* the tradable latency, and collapsing them
   silently assumes zero-latency execution.

5. **Costs are modelled before a strategy is evaluated**, not added afterwards:
   commissions, exchange fees, bid-ask spread (half-spread on each side), borrow cost
   for shorts, financing, and market impact. Use a square-root impact model
   (`impact ≈ σ · (Q/ADV)^0.5`) unless you have calibrated better.
   *Why:* gross-of-cost Sharpe is not a number about the world; high-turnover strategies
   routinely invert sign once costs land.

6. **Reproducibility is bit-level.** Explicit seeds (`np.random.default_rng(seed)` —
   never legacy global `np.random`), pinned library versions, content-hashed input
   datasets, and the git SHA recorded in every result artifact.
   *Check:* rerunning a stored result reproduces its metrics hash exactly.

7. **Out-of-sample means never-touched.** A holdout looked at once is in-sample. Track
   how many configurations were evaluated and deflate accordingly.
   *Why:* testing 200 variants and reporting the best is a search over noise; the
   reported Sharpe is a maximum of a distribution, not an estimate of the mean.

8. **Report a multiple-testing-adjusted metric**: Deflated Sharpe Ratio, or
   Probability of Backtest Overfitting via combinatorially symmetric cross-validation.
   Raw Sharpe from a selected strategy is not evidence.

9. **Research and production share the feature code path.** One implementation, called
   by both. A reimplemented feature is a divergence waiting to happen.
   *Why:* train/serve skew is the second-largest source of live underperformance after
   costs, and it is undetectable in backtest by construction.

## Prefer

10. Walk-forward or purged, embargoed k-fold cross-validation over a single split.
    Purge samples whose label horizon overlaps the test window; embargo a gap after it.
    *Why:* overlapping labels leak the test period into training through the label,
    even when features are clean.

11. Log returns for aggregation across time, simple returns for aggregation across
    assets. Do not mix, and do not `cumprod` a long series in float32 — accumulate in
    float64 or in log space.

12. An event-driven backtester over a vectorized one once the strategy has fills,
    partial fills, queue position, or capacity constraints. Vectorized backtests are
    for fast screening and quietly assume infinite liquidity at the touch.

13. Volatility targeting and explicit position-sizing rules stated in the strategy
    definition, so that risk is a parameter rather than an accident of signal scale.

14. Report the full distribution, not a point: Sharpe, Sortino, max drawdown, drawdown
    duration, turnover, capacity, hit rate, average win/loss, tail ratio, and
    performance by regime and by year. A single Sharpe hides everything that matters.

15. Feature store with versioned, timestamped definitions. A feature is `(name,
    version, as-of logic)`, and changing the logic creates a new version rather than
    mutating history.

16. Immutable, append-only raw data. Corrections arrive as new rows with a new
    `available_at`, never as updates. Vendor restatements are data, not errors.

17. Numerical hygiene: Kahan or pairwise summation for long PnL accumulations, `float64`
    for prices and quantities, `Decimal` or integer minor units for cash ledgers.
    *Why:* float accumulation error in a per-tick PnL series is not academic at scale.

18. Escalate for speed only as far as needed: vectorized NumPy/Polars → Numba → Rust
    or C++ extension. Keep a slow, obviously-correct reference implementation and
    property-test the fast one against it.

## Avoid

19. Normalizing, scaling, or imputing using statistics computed over the full sample.
    Fit on the training window only; apply forward.

20. Dropping NaNs without understanding them. A missing price is information (halt,
    delisting, no trade) and dropping it silently changes the universe.

21. Filtering the universe by an attribute known only later — market cap today,
    liquidity today, "sufficient history".

22. Optimizing a hyperparameter on the same data used to report performance.

23. Fitting on a period, being disappointed, adjusting the strategy, and refitting on
    the same period. That loop is a fitting procedure with the researcher in it.

24. Treating a notebook as the artifact. Notebooks are for exploration; anything that
    produces a result someone acts on lives in a module, under test, invoked by a
    pipeline.

## Promotion gates

A strategy advances only by clearing the previous gate.

| Gate | Requires |
|---|---|
| Research | Point-in-time clean; costs modelled; purged CV; DSR/PBO reported |
| Walk-forward | Positive on rolling out-of-sample windows; parameter stability shown |
| Paper | Live data, simulated fills, ≥1 month; slippage within modelled bounds |
| Live (limited) | Small capital; daily reconciliation; kill switch; drawdown limit armed |
| Live (full) | Sustained performance within paper confidence interval |
