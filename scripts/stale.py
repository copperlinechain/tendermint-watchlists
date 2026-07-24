#!/usr/bin/env python3
"""Flag peer entries whose last_seen is older than N days."""
import sys, datetime, pathlib, re

LIMIT = 14
TODAY = datetime.date.today()
pat = re.compile(r"last_seen:\s*(\d{4}-\d{2}-\d{2})")

stale = 0
for path in pathlib.Path(sys.argv[1]).rglob("*.yaml"):
    lines = path.read_text().splitlines()
    for i, line in enumerate(lines):
        m = pat.search(line)
        if not m:
            continue
        seen = datetime.date.fromisoformat(m.group(1))
        age = (TODAY - seen).days
        if age > LIMIT:
            begin = max(0, i - 3)
            host = next((l.strip() for l in lines[begin:i] if "host:" in l), "?")
            print(f"{path}: {host} stale {age}d")
            stale += 1
print(f"-- {stale} stale peer(s)")
sys.exit(1 if stale else 0)
