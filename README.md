# VolPredict · Volatility Forecasts

Compare GARCH, GJR, EGARCH and HAR-RV volatility forecasts with a simple benchmark. Inspect the loss difference in each refit window to see whether a model’s advantage persists across periods.

[Implementation](engine.py) · [Tests](tests/test_diagnostics.py) · [Specification](SPEC.md) · [Screenshot](docs/light.png) · [CI runs](https://github.com/MohitDesabathina/volpredict-garch/actions/workflows/ci.yml)

[Regression test](https://github.com/MohitDesabathina/volpredict-garch/blob/fe69c11c6f258db9b96ea685f65e4e19b5e1b19d/tests/test_diagnostics.py#L7) · Place a breach at the end of one forecast window and check which window records the loss.

> **Project history.** Published on GitHub in December 2026. The commit history includes reconstructed milestones. [Development notes](STATUS.md) explain the dates and the scope of the tests.

Inspect a challenger by refit window. A rising line means lower QLIKE than the trailing mean. Day numbers run from the first held-out forecast. Overshoot is zero without breaches. The CSV reports all four windows. This retrospective comparison uses one session-local fit per unchanged input. Treat selection on the scoring sample as exploratory.

## Local installation

On Windows x64 run setup.bat online then run.bat. Open http://127.0.0.1:8817/ and stop with Ctrl+C. Run verify.bat fast or verify.bat full. For macOS use sh setup.sh online, sh run.sh and sh verify.sh full. Both macOS targets are unverified and depend on compatible wheels. Full checks require Chrome and Node 24.22.3 on PATH for the DevTools pipe. No Node package installation is needed.

For offline setup copy .tools/cache/runtime and .tools/cache/wheels from a verified installation on the same platform into matching paths in a fresh extraction and pass offline to setup. Setup verifies the archive before extraction, builds a virtual environment and installs from a hash-locked wheel cache. Run the PowerShell 7 release script from the project directory with -Online for clean source checks. It retains fresh installations, stage logs and hashes under .runtime.

Only save synthetic settings. Settings live in .runtime/scenario.db. Keep the loopback server private. Anyone with local access can modify settings. If a save conflicts, reload before retrying. Preserve a damaged settings file and use a fresh directory for recovery.

## Experiment

Change the seed and realized variance noise. Seed 17 at 35% log noise gave HAR-RV a QLIKE reduction of 0.0130 against Naive, with four models in the 90% set. Results depend on the sample. Read the loss and tail table together. The download includes signed lower return thresholds. Diebold–Mariano uses a Bartlett covariance estimate with five lags and a two-sided normal approximation. The confidence set uses 499 bootstrap replications and block size six.

For session-only UTF-8 CSV, header return,rv followed by 500–2000 daily rows in chronological order under 100 KB. Units are percentage points (absolute return at most 30) and squared points (RV from 0.0001 to 1000). Order is assumed. Use variable data. Forecasts condition on the preceding 400 observations at each refit and update between refits.
