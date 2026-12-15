"""tradelib: price-series helpers for the lean trading skills. Standard library only."""
import csv
import math
import statistics

COLUMNS = ["date", "open", "high", "low", "close", "volume"]


class DataError(Exception):
    pass


def load_csv(path):
    """Read a price file with the header date,open,high,low,close,volume. Oldest row first."""
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or [n.strip().lower() for n in reader.fieldnames] != COLUMNS:
            raise DataError(f"{path}: the header must be {','.join(COLUMNS)}")
        for line, raw in enumerate(reader, start=2):
            try:
                row = {"date": raw["date"].strip()}
                for key in COLUMNS[1:]:
                    row[key] = float(raw[key])
            except (TypeError, ValueError):
                raise DataError(f"{path}: line {line} has a value that is not a number") from None
            if rows and row["date"] <= rows[-1]["date"]:
                raise DataError(f"{path}: line {line} is not after the line before it; sort by date, oldest first")
            if not (row["low"] <= min(row["open"], row["close"]) and max(row["open"], row["close"]) <= row["high"]):
                raise DataError(f"{path}: line {line} has open or close outside low and high")
            rows.append(row)
    if len(rows) < 2:
        raise DataError(f"{path}: at least 2 rows are needed")
    return rows


def closes(rows):
    return [r["close"] for r in rows]


def sma(values, n):
    """Mean of the last n values, or None when there are fewer than n."""
    if n <= 0 or len(values) < n:
        return None
    return sum(values[-n:]) / n


def sma_series(values, n):
    out, total = [], 0.0
    for i, v in enumerate(values):
        total += v
        if i >= n:
            total -= values[i - n]
        out.append(total / n if i >= n - 1 else None)
    return out


def pct_change(values, n):
    """Return over the last n steps, or None when there is not enough history."""
    if n <= 0 or len(values) <= n or values[-1 - n] == 0:
        return None
    return values[-1] / values[-1 - n] - 1.0


def daily_returns(values):
    return [values[i] / values[i - 1] - 1.0 for i in range(1, len(values))]


def realized_vol(values, n=20, periods=252):
    """Yearly volatility from the last n daily returns, or None."""
    rets = daily_returns(values)
    if len(rets) < n or n < 2:
        return None
    return statistics.stdev(rets[-n:]) * math.sqrt(periods)


def true_ranges(rows):
    out = []
    for i in range(1, len(rows)):
        prev = rows[i - 1]["close"]
        out.append(max(rows[i]["high"] - rows[i]["low"], abs(rows[i]["high"] - prev), abs(rows[i]["low"] - prev)))
    return out


def atr(rows, n=14):
    """Mean true range of the last n bars, or None."""
    return sma(true_ranges(rows), n)


def max_drawdown(values):
    """Largest fall from a peak, as a negative fraction. 0.0 when the series never falls."""
    peak, worst = values[0], 0.0
    for v in values:
        peak = max(peak, v)
        worst = min(worst, v / peak - 1.0)
    return worst


def drawdown_from_high(values, n=252):
    window = values[-n:]
    return values[-1] / max(window) - 1.0


def pivots(rows, window=5):
    """Swing highs and lows: bars whose high (low) is the extreme of `window` bars on each side."""
    highs, lows = [], []
    for i in range(window, len(rows) - window):
        span = rows[i - window:i + window + 1]
        if rows[i]["high"] == max(r["high"] for r in span):
            highs.append((rows[i]["date"], rows[i]["high"]))
        if rows[i]["low"] == min(r["low"] for r in span):
            lows.append((rows[i]["date"], rows[i]["low"]))
    return highs, lows


def r4(value):
    """Round for output. None stays None."""
    return None if value is None else round(value, 4)
