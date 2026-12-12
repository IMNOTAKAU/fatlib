"""Descriptive statistics for finite real observations."""

import math
from statistics import fmean, median, stdev


def summarize(values):
    values = list(values)
    if not values or any(
        type(v) not in (float, int) or not math.isfinite(v) for v in values
    ):
        raise ValueError("expected nonempty finite observations")
    return {
        "n": len(values),
        "mean": fmean(values),
        "median": median(values),
        "sample_sd": stdev(values) if len(values) > 1 else None,
        "min": min(values),
        "max": max(values),
    }
