"""Label the market regime from an index price file. Usage: python regime.py INDEX.csv"""
import json
import sys

import tradelib as t


def regime(rows):
    c = t.closes(rows)
    sma50, sma200, vol20 = t.sma(c, 50), t.sma(c, 200), t.realized_vol(c, 20)
    if sma50 is None or sma200 is None or vol20 is None:
        raise t.DataError("at least 200 rows are needed")
    last, dd = c[-1], t.drawdown_from_high(c, 252)
    trend = "up" if last > sma50 > sma200 else "down" if last < sma50 < sma200 else "mixed"
    reasons = []
    if trend == "down":
        reasons.append("close is below the 50-day average, which is below the 200-day average")
    if dd <= -0.15:
        reasons.append("the index is 15% or more below its one-year high")
    if vol20 >= 0.35:
        reasons.append("20-day volatility is 35% a year or more")
    if reasons:
        label = "risk-off"
    elif trend == "up" and dd > -0.07 and vol20 < 0.25:
        label = "risk-on"
        reasons.append("uptrend, within 7% of the one-year high, volatility under 25%")
    else:
        label = "neutral"
        reasons.append("no risk-off rule fired and the risk-on rule is not met")
    return {"as_of": rows[-1]["date"], "close": t.r4(last), "sma50": t.r4(sma50), "sma200": t.r4(sma200),
            "trend": trend, "vol20": t.r4(vol20), "drawdown252": t.r4(dd), "regime": label, "reasons": reasons}


def main(argv):
    if len(argv) != 2:
        print("usage: python regime.py INDEX.csv")
        return 2
    try:
        print(json.dumps(regime(t.load_csv(argv[1])), indent=2, sort_keys=True))
    except (OSError, t.DataError) as exc:
        print(f"ERROR: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
