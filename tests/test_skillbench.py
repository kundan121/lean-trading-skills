import pytest

import skillbench
from conftest import ROOT


def make_pack(root, skills):
    for name, description, body in skills:
        folder = root / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {description}\n---\n{body}", encoding="utf-8")
    return root


def test_measure_counts(tmp_path):
    pack = make_pack(tmp_path / "small", [("alpha", "a" * 100, "x" * 400), ("beta", "b" * 50, "y" * 800)])
    result = skillbench.measure(pack, cap=1536, budget=1000)
    assert result["skills"] == 2
    assert result["listing_chars"] == (5 + 100) + (4 + 50)
    assert result["body_tokens"] == 100 + 200
    assert result["budget_used"] == 0.159 and result["fits_budget"] is True


def test_cap_and_over_cap(tmp_path):
    pack = make_pack(tmp_path / "long", [("gamma", "g" * 2000, "z" * 40)])
    result = skillbench.measure(pack, cap=1536)
    assert result["descriptions_over_cap"] == 1
    assert result["listing_chars"] == 5 + 1536


def test_bad_front_matter_is_reported(tmp_path):
    pack = make_pack(tmp_path / "bad", [("delta", "one: two: three", "body")])
    result = skillbench.measure(pack)
    assert result["errors"] and result["errors"][0][0] == "delta"


def test_skips_vendored_folders(tmp_path):
    pack = make_pack(tmp_path / "pack", [("alpha", "d", "b")])
    make_pack(tmp_path / "pack" / "node_modules", [("hidden", "d", "b")])
    assert skillbench.measure(pack)["skills"] == 1


def test_compare_table_and_tasks(tmp_path):
    a = skillbench.measure(make_pack(tmp_path / "a", [("alpha", "a" * 100, "x" * 400)]), budget=1000)
    b = skillbench.measure(make_pack(tmp_path / "b", [("one", "o" * 300, "x" * 4000), ("two", "t" * 300, "x" * 4000),
                                                      ("three", "t" * 300, "x" * 4000)]), budget=1000)
    table = skillbench.compare(a, b, [{"task": "demo", "a": ["alpha"], "b": ["one", "two"]}])
    assert "| Skills | 1 | 3 | 3.0x |" in table
    assert "| Task: demo (body tokens loaded) | 100 | 2000 | 20.0x |" in table
    assert "| Fits that budget | yes | yes | |" in table
    with pytest.raises(KeyError):
        skillbench.compare(a, b, [{"task": "bad", "a": ["missing"], "b": ["one"]}])


def test_the_lean_pack_itself():
    result = skillbench.measure(ROOT / "skills")
    assert result["skills"] == 6
    assert result["errors"] == []
    assert result["descriptions_over_cap"] == 0
    assert result["listing_chars"] < 2000
