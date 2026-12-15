import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SAMPLE = ROOT / "data" / "sample"
sys.path.insert(0, str(ROOT / "lib"))
sys.path.insert(0, str(ROOT / "bench"))


def run_skill(skill, script, *args):
    """Run a skill script. Return (exit_code, parsed JSON or None, raw output)."""
    cmd = [sys.executable, str(ROOT / "skills" / skill / "scripts" / script), *map(str, args)]
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError:
        data = None
    return result.returncode, data, result.stdout
