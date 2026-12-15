"""Rank the price files in a folder by 6-month momentum.
Usage: python screen.py DATA_DIR [--top 5] [--min-dollar-volume 1000000]
"""
import argparse
import json
import pathlib

import tradelib as t


def screen(folder, top, min_dollar_volume):
    ranked, skipped, as_of = [], [], ""
    files = sorted(pathlib.Path(folder).glob("*.csv"))
    for path in files:
        try:
            rows = t.load_csv(path)
        except t.DataError as exc:
            skipped.append({"symbol": path.stem, "reason": str(exc)})
            continue
        c = t.closes(rows)
        mom126 = t.pct_change(c, 126)
        if mom126 is None:
            skipped.append({"symbol": path.stem, "reason": "fewer than 127 rows"})
            continue
        adv20 = sum(r["close"] * r["volume"] for r in rows[-20:]) / 20
        if adv20 < min_dollar_volume:
            skipped.append({"symbol": path.stem, "reason": "average daily traded value is below the minimum"})
            continue
        as_of = max(as_of, rows[-1]["date"])
        ranked.append({"symbol": path.stem, "close": t.r4(c[-1]), "mom126": t.r4(mom126), "mom21": t.r4(t.pct_change(c, 21)),
                       "dist_high252": t.r4(t.drawdown_from_high(c, 252)), "vol20": t.r4(t.realized_vol(c, 20)),
                       "adv20": round(adv20)})
    ranked.sort(key=lambda row: -row["mom126"])
    return {"as_of": as_of, "universe": len(files), "passed": len(ranked), "ranked": ranked[:top], "skipped": skipped}


def main(argv=None):
    parser = argparse.ArgumentParser(prog="screen")
    parser.add_argument("folder")
    parser.add_argument("--top", type=int, default=5)
    parser.add_argument("--min-dollar-volume", type=float, default=1_000_000)
    args = parser.parse_args(argv)
    if not pathlib.Path(args.folder).is_dir():
        print(f"ERROR: not a folder: {args.folder}")
        return 1
    print(json.dumps(screen(args.folder, args.top, args.min_dollar_volume), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
