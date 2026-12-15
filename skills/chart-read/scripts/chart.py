"""Summarise a price chart and optionally draw it. Usage: python chart.py FILE.csv [--svg out.svg] [--bars 120]"""
import argparse
import json

import tradelib as t

UP, DOWN, INK, GRID = "#1a9c5b", "#d03b3b", "#222222", "#dddddd"


def summary(rows):
    c = t.closes(rows)
    last = c[-1]
    s20, s50, s200, atr14 = t.sma(c, 20), t.sma(c, 50), t.sma(c, 200), t.atr(rows, 14)
    if s200 is None or atr14 is None:
        raise t.DataError("at least 200 rows are needed")
    stack = "up" if last > s20 > s50 > s200 else "down" if last < s20 < s50 < s200 else "mixed"
    highs, lows = t.pivots(rows, 5)
    above = [p for _, p in highs[-10:] if p > last]
    below = [p for _, p in lows[-10:] if p < last]
    avg_volume = sum(r["volume"] for r in rows[-20:]) / 20
    return {"as_of": rows[-1]["date"], "close": t.r4(last), "sma20": t.r4(s20), "sma50": t.r4(s50), "sma200": t.r4(s200),
            "trend_stack": stack, "atr14": t.r4(atr14), "atr_pct": t.r4(atr14 / last),
            "resistance": t.r4(min(above)) if above else None, "support": t.r4(max(below)) if below else None,
            "volume_ratio": t.r4(rows[-1]["volume"] / avg_volume), "gap_pct": t.r4(rows[-1]["open"] / rows[-2]["close"] - 1.0)}


def svg(rows, bars, title):
    width, height, left, right, top, bottom = 960, 480, 12, 64, 36, 28
    view = rows[-bars:]
    offset = len(rows) - len(view)
    lo, hi = min(r["low"] for r in view), max(r["high"] for r in view)
    pad = (hi - lo) * 0.05 or 1.0
    lo, hi = lo - pad, hi + pad
    step = (width - left - right) / len(view)

    def y(price):
        return top + (hi - price) / (hi - lo) * (height - top - bottom)

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" font-family="sans-serif" font-size="12">',
           f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
           f'<text x="{left}" y="22" font-size="15" fill="{INK}">{title}</text>']
    for i in range(5):
        price = lo + (hi - lo) * i / 4
        out.append(f'<line x1="{left}" x2="{width - right}" y1="{y(price):.1f}" y2="{y(price):.1f}" stroke="{GRID}"/>')
        out.append(f'<text x="{width - right + 6}" y="{y(price) + 4:.1f}" fill="{INK}">{price:.2f}</text>')
    for i, r in enumerate(view):
        x = left + step * (i + 0.5)
        color = UP if r["close"] >= r["open"] else DOWN
        body_top, body_bottom = y(max(r["open"], r["close"])), y(min(r["open"], r["close"]))
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y(r["high"]):.1f}" y2="{y(r["low"]):.1f}" stroke="{color}"/>')
        out.append(f'<rect x="{x - step * 0.35:.1f}" y="{body_top:.1f}" width="{step * 0.7:.1f}" '
                   f'height="{max(body_bottom - body_top, 1):.1f}" fill="{color}"/>')
    for n, color in ((20, "#2a6fdb"), (50, "#e08a00")):
        series = t.sma_series(t.closes(rows), n)[offset:]
        points = " ".join(f"{left + step * (i + 0.5):.1f},{y(v):.1f}" for i, v in enumerate(series) if v is not None)
        out.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="1.5"/>')
    out.append(f'<text x="{left}" y="{height - 8}" fill="{INK}">{view[0]["date"]} to {view[-1]["date"]} · '
               'blue: 20-day average · orange: 50-day average</text>')
    out.append("</svg>")
    return "\n".join(out)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="chart")
    parser.add_argument("file")
    parser.add_argument("--svg")
    parser.add_argument("--bars", type=int, default=120)
    args = parser.parse_args(argv)
    try:
        rows = t.load_csv(args.file)
        result = summary(rows)
    except (OSError, t.DataError) as exc:
        print(f"ERROR: {exc}")
        return 1
    if args.svg:
        name = args.file.replace("\\", "/").split("/")[-1].rsplit(".", 1)[0]
        with open(args.svg, "w", encoding="utf-8") as f:
            f.write(svg(rows, max(20, args.bars), name))
        result["svg"] = args.svg
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
