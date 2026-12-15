"""Copy lib/tradelib.py into every skill that uses it. Skills must work when installed alone."""
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
USERS = ["market-regime", "stock-screen", "chart-read", "backtest-check"]


def main():
    for name in USERS:
        target = ROOT / "skills" / name / "scripts" / "tradelib.py"
        shutil.copyfile(ROOT / "lib" / "tradelib.py", target)
        print(f"synced {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
