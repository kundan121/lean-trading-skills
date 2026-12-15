"""Size a position from the money you accept to lose.
Usage: python size.py --account 100000 --risk-pct 1 --entry 50 --stop 47 [--lot 1]
"""
import argparse
import json
import math


def size(account, risk_pct, entry, stop, lot=1):
    if account <= 0 or entry <= 0 or stop <= 0:
        raise ValueError("account, entry and stop must be above 0")
    if not 0 < risk_pct <= 10:
        raise ValueError("risk-pct must be above 0 and at most 10")
    if entry == stop:
        raise ValueError("entry and stop must differ")
    if lot < 1:
        raise ValueError("lot must be 1 or more")
    per_share = abs(entry - stop)
    budget = account * risk_pct / 100.0
    shares = int(math.floor(budget / per_share / lot)) * lot
    side = "long" if entry > stop else "short"
    sign = 1 if side == "long" else -1
    value = shares * entry
    warnings = []
    if shares == 0:
        warnings.append("the risk budget does not cover one lot")
    if value > 0.25 * account:
        warnings.append("the position is more than 25% of the account")
    if per_share / entry < 0.005:
        warnings.append("the stop is closer than 0.5% of the entry price")
    return {"side": side, "shares": shares, "position_value": round(value, 2), "position_pct": round(value / account, 4),
            "risk_budget": round(budget, 2), "risk_per_share": round(per_share, 4), "max_loss": round(shares * per_share, 2),
            "targets": {f"{k}R": round(entry + sign * k * per_share, 4) for k in (1, 2, 3)}, "warnings": warnings}


def main(argv=None):
    parser = argparse.ArgumentParser(prog="size")
    parser.add_argument("--account", type=float, required=True)
    parser.add_argument("--risk-pct", type=float, required=True)
    parser.add_argument("--entry", type=float, required=True)
    parser.add_argument("--stop", type=float, required=True)
    parser.add_argument("--lot", type=int, default=1)
    args = parser.parse_args(argv)
    try:
        result = size(args.account, args.risk_pct, args.entry, args.stop, args.lot)
    except ValueError as exc:
        print(f"ERROR: {exc}")
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
