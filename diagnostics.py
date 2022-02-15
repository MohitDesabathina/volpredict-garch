"""Audit each 25-forecast block between parameter refits."""
import numpy as np
import pandas as pd


def refits(frame, model):
    forecasts = frame[["Naive", model]].to_numpy(float)
    rv = frame["RV"].to_numpy(float)
    excess = (frame[model+" 1% quantile"] - frame["Return"]).to_numpy(float)
    if (len(frame) != 100 or not np.isfinite(forecasts).all()
            or not np.isfinite(rv).all() or not np.isfinite(excess).all()
            or (forecasts <= 0).any() or (rv <= 0).any()):
        raise ValueError("Expected 100 valid forecast days")
    ratio = rv[:, None] / forecasts
    loss = ratio - np.log(ratio) - 1
    gains = loss[:, 0] - loss[:, 1]
    blocks = gains.reshape(4, 25)
    tail = np.maximum(0, excess.reshape(4, 25))
    table = pd.DataFrame({
        "Days": [f"{start}–{start+24}" for start in range(1,101,25)],
        "Mean reduction": blocks.mean(axis=1),
        "Days ahead": (blocks > 0).sum(axis=1),
        "Worst daily reduction": blocks.min(axis=1),
        "Breaches": (tail > 0).sum(axis=1),
        "Max overshoot (pp)": tail.max(axis=1)
    })
    return table, pd.Series(gains.cumsum(), index=range(1,101),name="Cumulative reduction")
