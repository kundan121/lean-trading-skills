"""skillbench: measure what a skill pack costs an agent, before use and during use.

Usage:
  python skillbench.py measure PACK_DIR [--budget-chars N] [--cap 1536]
  python skillbench.py compare PACK_A PACK_B [--budget-chars N] [--cap 1536] [--tasks tasks.json] [--md out.md]

Needs PyYAML. Token counts are estimates: characters divided by 4.
"""
import argparse
import json
import pathlib

import yaml

SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__"}


def find_skill_files(root):
    root = pathlib.Path(root)
    return sorted(p for p in root.rglob("SKILL.md") if not (set(p.relative_to(root).parts[:-1]) & SKIP_DIRS))


def read_skill(path, cap):
    """Return a dict of measurements for one SKILL.md file."""
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="replace")
    info = {"path": str(path), "name": pathlib.Path(path).parent.name, "error": None,
            "description_chars": 0, "listing_chars": 0, "over_cap": False}
    body = text
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            body = parts[2]
            try:
                front = yaml.safe_load(parts[1]) or {}
            except yaml.YAMLError as exc:
                front = {}
                info["error"] = f"front matter is not valid YAML: {str(exc).splitlines()[0]}"
            if isinstance(front, dict):
                info["name"] = str(front.get("name") or info["name"])
                shown = " ".join(str(front[k]) for k in ("description", "when_to_use") if front.get(k))
                info["description_chars"] = len(shown)
                info["over_cap"] = len(shown) > cap
                info["listing_chars"] = len(info["name"]) + min(len(shown), cap)
    else:
        info["error"] = "no front matter"
    info["body_chars"] = len(body)
    info["body_lines"] = len(body.splitlines())
    info["body_tokens"] = round(len(body) / 4)
    return info


def measure(root, cap=1536, budget=None):
    skills = [read_skill(p, cap) for p in find_skill_files(root)]
    listing = sum(s["listing_chars"] for s in skills)
    result = {
        "pack": str(root), "skills": len(skills), "listing_chars": listing,
        "descriptions_over_cap": sum(1 for s in skills if s["over_cap"]),
        "body_tokens": sum(s["body_tokens"] for s in skills),
        "largest_bodies": [(s["name"], s["body_tokens"]) for s in sorted(skills, key=lambda s: -s["body_tokens"])[:3]],
        "errors": [(s["name"], s["error"]) for s in skills if s["error"]],
        "by_name": {s["name"]: s for s in skills},
    }
    if budget:
        result["budget_chars"] = budget
        result["budget_used"] = round(listing / budget, 3)
        result["fits_budget"] = listing <= budget
    return result


def task_tokens(pack, names):
    missing = [n for n in names if n not in pack["by_name"]]
    if missing:
        raise KeyError(f"skills not found in {pack['pack']}: {missing}")
    return sum(pack["by_name"][n]["body_tokens"] for n in names)


def compare(a, b, tasks=None):
    """Return markdown that sets pack A beside pack B."""
    def ratio(x, y):
        return f"{y / x:.1f}x" if x else "n/a"

    lines = ["| Measure | A | B | B compared with A |", "| --- | --- | --- | --- |",
             f"| Pack | {a['pack']} | {b['pack']} | |",
             f"| Skills | {a['skills']} | {b['skills']} | {ratio(a['skills'], b['skills'])} |",
             f"| Listing characters (name + description, capped) | {a['listing_chars']} | {b['listing_chars']} "
             f"| {ratio(a['listing_chars'], b['listing_chars'])} |"]
    if "budget_chars" in a:
        lines.append(f"| Share of a {a['budget_chars']}-character listing budget | {a['budget_used']:.0%} | {b['budget_used']:.0%} | |")
        lines.append(f"| Fits that budget | {'yes' if a['fits_budget'] else 'no'} | {'yes' if b['fits_budget'] else 'no'} | |")
    lines.append(f"| Descriptions over the per-skill cap | {a['descriptions_over_cap']} | {b['descriptions_over_cap']} | |")
    lines.append(f"| Body tokens, all skills (estimate) | {a['body_tokens']} | {b['body_tokens']} "
                 f"| {ratio(a['body_tokens'], b['body_tokens'])} |")
    for task in tasks or []:
        ta, tb = task_tokens(a, task["a"]), task_tokens(b, task["b"])
        lines.append(f"| Task: {task['task']} (body tokens loaded) | {ta} | {tb} | {ratio(ta, tb)} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(prog="skillbench")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("measure", "compare"):
        p = sub.add_parser(name)
        p.add_argument("pack_a")
        if name == "compare":
            p.add_argument("pack_b")
            p.add_argument("--tasks")
            p.add_argument("--md")
        p.add_argument("--budget-chars", type=int)
        p.add_argument("--cap", type=int, default=1536)
    args = parser.parse_args(argv)
    a = measure(args.pack_a, args.cap, args.budget_chars)
    if args.command == "measure":
        print(json.dumps({k: v for k, v in a.items() if k != "by_name"}, indent=2))
        return 0
    b = measure(args.pack_b, args.cap, args.budget_chars)
    tasks = json.loads(pathlib.Path(args.tasks).read_text(encoding="utf-8"))["tasks"] if args.tasks else None
    try:
        table = compare(a, b, tasks)
    except KeyError as exc:
        print(f"ERROR: {exc.args[0]}")
        return 1
    print(table)
    if args.md:
        pathlib.Path(args.md).write_text(table, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
