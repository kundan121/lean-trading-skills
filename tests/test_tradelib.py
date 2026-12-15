import pytest

import tradelib as t
from conftest import ROOT, SAMPLE


def write(tmp_path, text):
    path = tmp_path / "x.csv"
    path.write_text(text, encoding="utf-8")
    return path


HEADER = "date,open,high,low,close,volume\n"


def test_sma():
    assert t.sma([1, 2, 3, 4], 2) == 3.5
    assert t.sma([1], 2) is None
    assert t.sma_series([1, 2, 3, 4], 2) == [None, 1.5, 2.5, 3.5]


def test_pct_change():
    assert t.pct_change([100, 110, 121], 1) == pytest.approx(0.1)
    assert t.pct_change([100, 110, 121], 2) == pytest.approx(0.21)
    assert t.pct_change([100, 110], 2) is None


def test_drawdowns():
    assert t.max_drawdown([100, 120, 90, 130, 117]) == pytest.approx(-0.25)
    assert t.max_drawdown([1, 2, 3]) == 0.0
    assert t.drawdown_from_high([100, 120, 90], 252) == pytest.approx(-0.25)


def test_true_range_and_atr():
    rows = [{"high": 10, "low": 9, "close": 10}, {"high": 12, "low": 9, "close": 11}, {"high": 11.5, "low": 10.5, "close": 11}]
    assert t.true_ranges(rows) == [3, 1.0]
    assert t.atr(rows, 2) == 2.0
    assert t.atr(rows, 3) is None


def test_pivots():
    highs = [1, 2, 5, 2, 1, 2, 3, 2, 1]
    rows = [{"date": str(i), "high": h, "low": h - 1} for i, h in enumerate(highs)]
    found_highs, found_lows = t.pivots(rows, 2)
    assert found_highs == [("2", 5), ("6", 3)]
    assert found_lows == [("4", 0)]


def test_load_sample():
    rows = t.load_csv(SAMPLE / "INDEX.csv")
    assert len(rows) == 750
    assert rows[0]["date"] == "2024-01-01"
    assert rows[-1]["date"] == "2026-11-13"
    assert rows[-1]["close"] == 102.1


@pytest.mark.parametrize("text, word", [
    ("day,open,high,low,close,volume\n2026-01-01,1,2,1,2,10\n2026-01-02,1,2,1,2,10\n", "header"),
    (HEADER + "2026-01-02,1,2,1,2,10\n2026-01-01,1,2,1,2,10\n", "oldest first"),
    (HEADER + "2026-01-01,1,2,1,x,10\n2026-01-02,1,2,1,2,10\n", "not a number"),
    (HEADER + "2026-01-01,1,2,1,3,10\n2026-01-02,1,2,1,2,10\n", "outside low and high"),
    (HEADER + "2026-01-01,1,2,1,2,10\n", "at least 2 rows"),
])
def test_load_errors(tmp_path, text, word):
    with pytest.raises(t.DataError, match=word):
        t.load_csv(write(tmp_path, text))


def test_skill_copies_match_the_library():
    source = (ROOT / "lib" / "tradelib.py").read_text(encoding="utf-8")
    copies = sorted((ROOT / "skills").glob("*/scripts/tradelib.py"))
    assert len(copies) == 4
    for copy in copies:
        assert copy.read_text(encoding="utf-8") == source, copy
