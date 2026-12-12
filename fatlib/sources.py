"""Versioned, data-only input formats for optional Fat imports."""

import csv
import io


def analyze(kind, data):
    rows = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""), strict=True)
    header = next(rows, [])
    if kind == "statistics":
        from .statistics import summarize

        if header != ["value"]:
            raise ValueError("expected value column")
        return summarize(float(value) for (value,) in rows)
    if kind == "survival":
        from .survival import compare

        if header != ["group", "time", "event"]:
            raise ValueError("expected group,time,event columns")
        groups = {"treated": [], "control": []}
        for group, time, event in rows:
            if group not in groups or event not in ("0", "1"):
                raise ValueError("invalid group or event")
            groups[group].append((float(time), event == "1"))
        return {"comparison": compare(groups["treated"], groups["control"])}
    raise ValueError("unsupported Fatlib method")
