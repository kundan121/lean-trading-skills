"""Write the six sample price files into data/sample. Uses only + - * / so every machine gives the same files."""
import csv
import datetime
import pathlib
import random

OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "sample"
# name: (seed, start price, drift per day, volatility per day, base volume, (slump start, slump end, slump drift))
SERIES = {
    "INDEX": (11, 100.0, 0.0006, 0.008, 5_000_000, (520, 600, -0.0040)),
    "ALFA": (21, 40.0, 0.0016, 0.016, 900_000, None),
    "BRAVO": (31, 80.0, -0.0010, 0.018, 700_000, None),
    "CHARLIE": (41, 25.0, 0.0001, 0.030, 1_200_000, None),
    "DELTA": (51, 60.0, 0.0014, 0.015, 800_000, (640, 700, -0.0090)),
    "ECHO": (61, 12.0, 0.0012, 0.020, 20_000, None),
}


def make_rows(seed, start, drift, vol, base_volume, slump, n=750):
    rng = random.Random(seed)
    price, day, rows = start, datetime.date(2024, 1, 1), []
    while len(rows) < n:
        if day.weekday() < 5:
            z = (rng.random() + rng.random() + rng.random() + rng.random() - 2.0) * 1.7320508
            d = slump[2] if slump and slump[0] <= len(rows) < slump[1] else drift
            open_ = price * (1.0 + 0.3 * vol * (rng.random() - 0.5))
            close = max(1.0, price * (1.0 + d + vol * z))
            high = max(open_, close) * (1.0 + 0.5 * vol * rng.random())
            low = min(open_, close) * (1.0 - 0.5 * vol * rng.random())
            volume = int(base_volume * (0.6 + 0.8 * rng.random()))
            o, h, l, c = round(open_, 2), round(high, 2), round(low, 2), round(close, 2)
            rows.append([day.isoformat(), o, max(h, o, c), min(l, o, c), c, volume])
            price = close
        day += datetime.timedelta(days=1)
    return rows


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (seed, start, drift, vol, base_volume, slump) in SERIES.items():
        with open(OUT / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "open", "high", "low", "close", "volume"])
            writer.writerows(make_rows(seed, start, drift, vol, base_volume, slump))
        print(f"wrote {name}.csv")


if __name__ == "__main__":
    main()
