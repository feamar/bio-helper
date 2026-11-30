#!/usr/bin/env python3
"""Structure check for .pdd/plan.json (mlmd, process.md: The plan).

Fails (exit 1) when: an item depends on a missing item; the dependencies have a cycle; there is
not exactly one final item; a behavior in docs/behaviors.md is delivered by no item once build
items exist; a `Done:` trailer on main's first-parent line names an item not in the plan.
"""
import json, re, subprocess, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
plan = json.loads((root / ".pdd/plan.json").read_text())
items = {i["id"]: i for i in plan["items"]}
errors = []

ids = [i["id"] for i in plan["items"]]
for dup in {x for x in ids if ids.count(x) > 1}:
    errors.append(f"item id {dup} used more than once")
batches = {b["id"] for b in plan["batches"]}
for i in plan["items"]:
    if i.get("batch") not in batches:
        errors.append(f"{i['id']}: batch {i.get('batch')!r} does not exist")
    for d in i.get("depends_on", []):
        if d not in items:
            errors.append(f"{i['id']}: depends on missing item {d}")

# cycles
state = {}
def visit(n, path):
    if state.get(n) == 1:
        errors.append("dependency cycle: " + " -> ".join(path + [n]))
        return
    if state.get(n) == 2 or n not in items:
        return
    state[n] = 1
    for d in items[n].get("depends_on", []):
        visit(d, path + [n])
    state[n] = 2
for n in items:
    visit(n, [])

depended = {d for i in items.values() for d in i.get("depends_on", [])}
finals = [n for n in items if n not in depended]
if len(finals) != 1:
    errors.append(f"expected exactly one final item, found {len(finals)}: {', '.join(finals)}")

behaviors_md = root / "docs/behaviors.md"
behaviors = set(re.findall(r"^#+\s*(B\d+)\b", behaviors_md.read_text(), re.M)) if behaviors_md.exists() else set()
delivered = {b for i in items.values() for b in i.get("delivers", [])}
has_build = any(not i["batch"].endswith("-0") for i in items.values())
if has_build:
    for b in sorted(behaviors - delivered):
        errors.append(f"behavior {b} is delivered by no item")
for b in sorted(delivered - behaviors):
    errors.append(f"an item delivers {b}, which is not in docs/behaviors.md")

try:
    log = subprocess.run(["git", "log", "--first-parent", "--format=%B%x00", "main"],
                         cwd=root, capture_output=True, text=True, check=True).stdout
    for msg in log.split("\0"):
        for m in re.finditer(r"^Done:\s*(.+)$", msg, re.M):
            for d in re.split(r"[,\s]+", m.group(1).strip()):
                if d and d not in items:
                    errors.append(f"Done: trailer names {d}, which is not in the plan")
except subprocess.CalledProcessError:
    pass  # no main yet

if errors:
    print("plan check failed:\n  " + "\n  ".join(errors))
    sys.exit(1)
print(f"plan check passed: {len(items)} items, final item {finals[0]}")
