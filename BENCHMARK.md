# Measurements

Run .venv/Scripts/python.exe scripts/measure.py with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. See docs/raw.json for all sample durations, Python, NumPy and hardware metadata. Linear percentiles exclude startup and browser rendering.

30 simulated histories of 700 days each with 35% RV noise, seeds 0–29. Four refits and 100 one-step forecasts per model with MCS included. p50 178.42 ms, p95 225.10 ms, p99 292.61 ms.

The measurement script overwrites the [committed sample](docs/raw.json). Run it in a separate working copy to preserve the original measurements for comparison.
