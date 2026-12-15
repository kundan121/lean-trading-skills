import importlib.util
import sys
import xml.etree.ElementTree as ET

import pytest

from conftest import ROOT, SAMPLE, run_skill


def test_regime_on_sample_index():
    code, data, _ = run_skill("market-regime", "regime.py", SAMPLE / "INDEX.csv")
    assert code == 0
    assert data["regime"] == "risk-off"
    assert data["trend"] == "mixed"
    assert data["drawdown252"] == pytest.approx(-0.2177, abs=1e-4)
    assert data["sma50"] == pytest.approx(102.4654, abs=1e-4)
    assert data["as_of"] == "2026-11-13"


def test_regime_needs_200_rows(tmp_path):
    short = tmp_path / "short.csv"
    lines = (SAMPLE / "INDEX.csv").read_text(encoding="utf-8").splitlines()[:51]
    short.write_text("\n".join(lines) + "\n", encoding="utf-8")
    code, _, out = run_skill("market-regime", "regime.py", short)
    assert code == 1
    assert out.startswith("ERROR")


def test_screen_ranks_and_skips():
    code, data, _ = run_skill("stock-screen", "screen.py", SAMPLE, "--top", 3)
    assert code == 0
    assert [row["symbol"] for row in data["ranked"]] == ["ALFA", "INDEX", "BRAVO"]
    assert data["universe"] == 6 and data["passed"] == 5
    assert data["skipped"] == [{"reason": "average daily traded value is below the minimum", "symbol": "ECHO"}]


def test_chart_summary_and_svg(tmp_path):
    out = tmp_path / "chart.svg"
    code, data, _ = run_skill("chart-read", "chart.py", SAMPLE / "ALFA.csv", "--svg", out)
    assert code == 0
    assert data["trend_stack"] == "mixed"
    assert data["support"] == 51.57 and data["resistance"] == 55.45
    assert data["atr14"] == pytest.approx(0.9443, abs=1e-4)
    root = ET.parse(out).getroot()
    rects = [el for el in root.iter() if el.tag.endswith("rect")]
    assert len(rects) == 121


def test_size_long_short_and_warnings():
    code, data, _ = run_skill("position-size", "size.py", "--account", 100000, "--risk-pct", 1, "--entry", 50, "--stop", 47)
    assert code == 0
    assert (data["side"], data["shares"], data["max_loss"], data["targets"]["1R"]) == ("long", 333, 999.0, 53.0)
    code, data, _ = run_skill("position-size", "size.py", "--account", 100000, "--risk-pct", 1, "--entry", 47, "--stop", 50)
    assert (data["side"], data["targets"]["1R"]) == ("short", 44.0)
    code, data, _ = run_skill("position-size", "size.py", "--account", 10000, "--risk-pct", 5, "--entry", 100, "--stop", 99)
    assert data["shares"] == 500
    assert "the position is more than 25% of the account" in data["warnings"]


def test_size_rejects_equal_entry_and_stop():
    code, _, out = run_skill("position-size", "size.py", "--account", 1000, "--risk-pct", 1, "--entry", 50, "--stop", 50)
    assert code == 1
    assert out.startswith("ERROR")


def test_backtest_on_sample():
    code, data, _ = run_skill("backtest-check", "backtest.py", SAMPLE / "ALFA.csv")
    assert code == 0
    assert data["strategy"]["trades"] == 7
    assert data["strategy"]["total_return"] == pytest.approx(0.157, abs=1e-4)
    assert data["buy_hold"]["total_return"] == pytest.approx(0.3517, abs=1e-4)
    assert data["flags"] == {"beats_buy_hold": False, "both_halves_positive": False, "survives_double_cost": True}
    costs = data["cost_check"]
    assert costs["no_cost"] >= costs["with_cost"] >= costs["double_cost"]


def test_backtest_breakout_and_bad_parameters():
    code, data, _ = run_skill("backtest-check", "backtest.py", SAMPLE / "DELTA.csv", "--rule", "breakout")
    assert code == 0
    assert 0.0 <= data["strategy"]["exposure"] <= 1.0
    code, _, out = run_skill("backtest-check", "backtest.py", SAMPLE / "ALFA.csv", "--fast", 50, "--slow", 20)
    assert code == 1 and out.startswith("ERROR")


def test_backtest_never_uses_future_prices():
    scripts = ROOT / "skills" / "backtest-check" / "scripts"
    sys.path.insert(0, str(scripts))
    spec = importlib.util.spec_from_file_location("backtest_under_test", scripts / "backtest.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    import tradelib as t

    closes = t.closes(t.load_csv(SAMPLE / "ALFA.csv"))
    for rule in ("sma-cross", "breakout"):
        full, _, _ = module.run(closes, module.signals(closes, rule, 20, 50), 5.0)
        part, _, _ = module.run(closes[:300], module.signals(closes[:300], rule, 20, 50), 5.0)
        assert full[:300] == part


def test_journal_add_and_stats(tmp_path):
    journal = tmp_path / "journal.csv"
    trades = [("2026-12-01", "ALFA", "long", 50, 47, 56, 100), ("2026-12-02", "BRAVO", "long", 80, 78, 78, 50),
              ("2026-12-03", "CHARLIE", "short", 30, 32, 27, 40)]
    for date, symbol, side, entry, stop, exit_, shares in trades:
        code, _, _ = run_skill("trade-journal", "journal.py", "add", "--file", journal, "--date", date, "--symbol", symbol,
                               "--side", side, "--entry", entry, "--stop", stop, "--exit", exit_, "--shares", shares)
        assert code == 0
    code, data, _ = run_skill("trade-journal", "journal.py", "stats", "--file", journal)
    assert code == 0
    assert (data["trades"], data["wins"], data["losses"]) == (3, 2, 1)
    assert (data["avg_win_r"], data["avg_loss_r"], data["expectancy_r"]) == (1.75, -1.0, 0.8333)
    assert (data["profit_factor"], data["total_pnl"], data["max_drawdown_pnl"]) == (7.2, 620.0, -100.0)


def test_journal_rejects_bad_side(tmp_path):
    code, _, out = run_skill("trade-journal", "journal.py", "add", "--file", tmp_path / "j.csv", "--date", "2026-12-01",
                             "--symbol", "X", "--side", "sideways", "--entry", 1, "--stop", 2, "--exit", 3, "--shares", 1)
    assert code == 1 and out.startswith("ERROR")
