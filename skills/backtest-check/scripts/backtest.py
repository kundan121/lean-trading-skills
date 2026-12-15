"""Test a simple long-or-flat rule on one price file, with costs and three honesty checks.
Usage: python backtest.py FILE.csv [--rule sma-cross|breakout] [--fast 20] [--slow 50] [--cost-bps 5]
"""
import argparse
import json
import math
import statistics

import tradelib as t


def signals(c, rule, fast, slow):
    """1 = want to be long after this day's close, 0 = want to be flat."""
    if rule == "sma-cross":
        f, s = t.sma_series(c, fast), t.sma_series(c, slow)
        return [1 if f[i] is not None and s[i] is not None and f[i] > s[i] else 0 for i in range(len(c))]
    out, held = [], 0
    for i in range(len(c)):
        if i >= slow:
            if not held and c[i] > max(c[i - slow:i]):
                held = 1
            elif held and c[i] < min(c[i - fast:i]):
                held = 0
        out.append(held)
    return out


def run(c, sig, cost_bps):
    """Trade at the next close: the position on day i is the signal of day i - 1."""
    pos = [0] + sig[:-1]
    equity, trades = [1.0], 0
    for i in range(1, len(c)):
        change = abs(pos[i] - pos[i - 1])
        if pos[i] > pos[i - 1]:
            trades += 1
        equity.append(equity[-1] * (1.0 + pos[i] * (c[i] / c[i - 1] - 1.0)) * (1.0 - change * cost_bps / 10000.0))
    return equity, trades, sum(pos) / len(pos)


def metrics(equity):
    rets = t.daily_returns(equity)
    years = len(rets) / 252.0
    spread = statistics.stdev(rets)
    return {"total_return": t.r4(equity[-1] - 1.0), "cagr": t.r4(equity[-1] ** (1.0 / years) - 1.0),
            "max_drawdown": t.r4(t.max_drawdown(equity)),
            "sharpe": t.r4(statistics.mean(rets) / spread * math.sqrt(252)) if spread > 0 else None}


def backtest(rows, rule, fast, slow, cost_bps):
    c = t.closes(rows)
    if len(c) < slow + 60:
        raise t.DataError(f"at least {slow + 60} rows are needed")
    sig = signals(c, rule, fast, slow)
    equity, trades, exposure = run(c, sig, cost_bps)
    hold = [v / c[0] for v in c]
    free, _, _ = run(c, sig, 0.0)
    double, _, _ = run(c, sig, cost_bps * 2.0)
    mid = len(c) // 2
    first, second = equity[mid] - 1.0, equity[-1] / equity[mid] - 1.0
    strategy = metrics(equity)
    strategy.update({"trades": trades, "exposure": t.r4(exposure)})
    return {
        "as_of": rows[-1]["date"], "rows": len(c), "rule": rule, "fast": fast, "slow": slow, "cost_bps": cost_bps,
        "strategy": strategy, "buy_hold": metrics(hold),
        "cost_check": {"no_cost": t.r4(free[-1] - 1.0), "with_cost": t.r4(equity[-1] - 1.0), "double_cost": t.r4(double[-1] - 1.0)},
        "halves": {"first": t.r4(first), "second": t.r4(second)},
        "flags": {"beats_buy_hold": equity[-1] > hold[-1], "survives_double_cost": double[-1] > 1.0,
                  "both_halves_positive": first > 0 and second > 0},
        "notes": ["signals use the close of day t and trade at the close of day t+1",
                  "one price file and one rule: this is a sanity check, not proof of an edge"],
    }


def main(argv=None):
    parser = argparse.ArgumentParser(prog="backtest")
    parser.add_argument("file")
    parser.add_argument("--rule", choices=["sma-cross", "breakout"], default="sma-cross")
    parser.add_argument("--fast", type=int, default=20)
    parser.add_argument("--slow", type=int, default=50)
    parser.add_argument("--cost-bps", type=float, default=5.0)
    args = parser.parse_args(argv)
    if not 1 <= args.fast < args.slow:
        print("ERROR: fast must be 1 or more and smaller than slow")
        return 1
    try:
        result = backtest(t.load_csv(args.file), args.rule, args.fast, args.slow, args.cost_bps)
    except (OSError, t.DataError) as exc:
        print(f"ERROR: {exc}")
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
