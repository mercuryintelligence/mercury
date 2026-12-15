#!/usr/bin/env python3
"""Sync the guide into README without modifying repository-only sections."""
import argparse
from pathlib import Path

root = Path(__file__).resolve().parents[1]
readme = root / "README.md"
guide = (root / "docs/connect-a-client.md").read_text(encoding="utf-8").rstrip("\n")
start = "<!-- BEGIN: OUTEREDGE-CONNECTION-GUIDE -->\n"
end = "<!-- END: OUTEREDGE-CONNECTION-GUIDE -->"

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
before = readme.read_text(encoding="utf-8")
if before.count(start) != 1 or before.count(end) != 1:
    raise SystemExit("Expected one pair of connection-guide markers")
intro, after = before.split(start, 1)
if end not in after:
    raise SystemExit("Connection-guide markers out of order")
_, tail = after.split(end, 1)
result = f"{intro}{start}\n{guide}\n\n{end}{tail}"
if args.check:
    if before != result:
        raise SystemExit("README is stale: run scripts/sync-connection-guide.py")
else:
    readme.write_text(result, encoding="utf-8")
