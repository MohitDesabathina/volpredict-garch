> **Historical development log.** Checkpoints, pending tasks and artifact paths refer to the local builds described below. Files mentioned here may be absent from this checkout. See the [README](README.md) for usage instructions and notes on reconstructed dates.

# 17 · Building

Read the portfolio and approval row, verified the app was planned and completed the initial design self-review. Using an isolated environment with pinned runtime manifests.

## Integrated verification

verify.bat full exited 0 with 10 tests, including tests/test_engine.py for the numerical model, tests/test_settings.py for SQLite failure handling and tests/test_ui.py for settings reload. scripts/browser.py launched run.bat twice, saved by keyboard and reopened the stored revision. Visually inspected light, dark and mobile screenshots from browser-ozf0lwdg. Initial nine tests and 30-run sweep passed. Registry check returned 1 for Pillow.

## Next action

Run scripts/release.ps1 -Online -StageBase ../../.. and verify all source hashes. Queue an independent review after clean checks.
