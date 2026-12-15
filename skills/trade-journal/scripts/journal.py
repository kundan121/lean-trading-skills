"""Keep a trade journal and measure it.
Usage:
  python journal.py add --file journal.csv --date 2026-12-01 --symbol ALFA --side long --entry 50 --stop 47 --exit 56 --shares 100
  python journal.py stats --file journal.csv
"""
import argparse
import csv
import json
import os

FIELDS = ["date", "symbol", "side", "entry", "stop", "exit", "shares"]


def add(path, trade):
    if trade["side"] not in ("long", "short"):
        raise ValueError("side must be long or short")
    if trade["entry"] == trade["stop"]:
        raise ValueError("entry and stop must differ")
    if min(trade["entry"], trade["stop"], trade["exit"], trade["shares"]) <= 0:
        raise ValueError("entry, stop, exit and shares must be above 0")
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            writer.writeheader()
        writer.writerow(trade)


def stats(path):
    with open(path, newline="", encoding="utf-8") as f:
        trades = list(csv.DictReader(f))
    if not trades:
        raise ValueError("the journal has no trades")
    pnls, rs = [], []
    for row in trades:
        entry, stop, exit_, shares = (float(row[k]) for k in ("entry", "stop", "exit", "shares"))
        sign = 1.0 if row["side"] == "long" else -1.0
        pnl = sign * (exit_ - entry) * shares
        pnls.append(pnl)
        rs.append(pnl / (abs(entry - stop) * shares))
    wins = [r for r in rs if r > 0]
    losses = [r for r in rs if r <= 0]
    gain, loss = sum(p for p in pnls if p > 0), -sum(p for p in pnls if p <= 0)
    streak = worst_streak = 0
    total = peak = drawdown = 0.0
    for r, pnl in zip(rs, pnls):
        streak = streak + 1 if r <= 0 else 0
        worst_streak = max(worst_streak, streak)
        total += pnl
        peak = max(peak, total)
        drawdown = min(drawdown, total - peak)
    return {"trades": len(rs), "wins": len(wins), "losses": len(losses), "win_rate": round(len(wins) / len(rs), 4),
            "avg_win_r": round(sum(wins) / len(wins), 4) if wins else None,
            "avg_loss_r": round(sum(losses) / len(losses), 4) if losses else None,
            "expectancy_r": round(sum(rs) / len(rs), 4),
            "profit_factor": round(gain / loss, 4) if loss > 0 else None,
            "max_consecutive_losses": worst_streak, "total_pnl": round(total, 2), "max_drawdown_pnl": round(drawdown, 2)}


def main(argv=None):
    parser = argparse.ArgumentParser(prog="journal")
    sub = parser.add_subparsers(dest="command", required=True)
    a = sub.add_parser("add")
    a.add_argument("--file", required=True)
    a.add_argument("--date", required=True)
    a.add_argument("--symbol", required=True)
    a.add_argument("--side", required=True)
    for name in ("entry", "stop", "exit", "shares"):
        a.add_argument(f"--{name}", type=float, required=True)
    s = sub.add_parser("stats")
    s.add_argument("--file", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "add":
            add(args.file, {k: getattr(args, k) for k in FIELDS})
            print(json.dumps({"added": True, "file": args.file}))
        else:
            print(json.dumps(stats(args.file), indent=2, sort_keys=True))
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
