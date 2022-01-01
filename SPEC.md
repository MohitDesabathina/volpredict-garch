# VolPredict

Local NumPy Gaussian quasi-likelihoods and Streamlit dashboard with arch reference. Compare one-step conditional variance forecasts on simulated daily percentage returns with optional session-only CSV. No portfolio advice.

## Acceptance and design self-review

* Simulate a stationary GARCH with a noisy realized variance proxy. Validate return,rv CSV in percentage points and squared percentage points. Reject extreme or constant series, invalid columns and malformed rows. Store numeric simulation controls only in revisioned SQLite. Protect against lock, corruption, interrupted writes and stale settings.
* Estimate own GARCH, GJR and EGARCH recursions with zero conditional mean and bounded persistence. Compare fixed-parameter paths and Gaussian losses to arch. HAR-RV uses prior 1/5/22 day averages. Fit rolling windows every 25 days, update daily with observed shocks and hold out the last 100 days. Perturb future data to prove earlier forecast invariance. Fail visibly on fit failure.
* Display QLIKE against realized variance, a trailing 22-day naive forecast, HAC Diebold–Mariano comparisons, a seeded 90% [arch model confidence set](https://arch.readthedocs.io/en/stable/multiple-comparison/generated/arch.bootstrap.MCS.html) and lower 1% normal VaR violations. State directly when challengers fail to improve. QLIKE ranking does not establish statistical superiority. Short samples, noisy proxies and model search can distort inference.
* Check browser restart, keyboard interaction, offline use, two themes and mobile layout. Preserve raw timed samples and hardware, audit dependencies and test isolated online and cached builds and repeatable ZIP. Fast gate 60 seconds. Windows execution with macOS scripts pending native checks.
