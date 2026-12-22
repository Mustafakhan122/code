"""Publish exactly one prepared exercise on its assigned calendar day."""
import argparse
import datetime as dt
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
START = dt.date(2026, 12, 23)


def plan_for(day):
    n = (day - START).days + 1
    if not 1 <= n <= 60:
        return None
    directory = ROOT / "plan" / f"{n:02}"
    meta = json.loads((directory / "info.json").read_text(encoding="utf-8"))
    if meta["day"] != n or meta["scheduled_date"] != day.isoformat():
        raise ValueError("Plan date mismatch.")
    source = (directory / "solution.py").read_text(encoding="utf-8")
    return meta, source


def publish(day, dry_run=False):
    result = plan_for(day)
    if result is None:
        return "No task scheduled for this date."
    meta, source = result
    category = "leetcode-style" if meta["kind"] == "leetcode-style" else "general"
    folder = ROOT / "daily" / f"day-{meta['day']:02}-{category}-{meta['slug']}"
    if folder.exists():
        return "Already published for this day."
    if dry_run:
        return f"Preview: day {meta['day']}, {meta['title']} to {folder.relative_to(ROOT)}."
    folder.mkdir(parents=True)
    (folder / "solution.py").write_text(source, encoding="utf-8")
    readme = (f"# Day {meta['day']:02}: {meta['title']}\n\n"
              f"Scheduled date: {meta['scheduled_date']} (India time)\n\n"
              f"Category: {meta['kind']}\n\n"
              f"## Task\n\n{meta['statement']}\n\n"
              "This is an AI-prepared practice solution. Review it before relying on it. "
              "LeetCode-style exercises are not submitted to LeetCode.\n")
    (folder / "README.md").write_text(readme, encoding="utf-8")
    return f"Published day {meta['day']}: {meta['title']}."


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--preview",action="store_true")
    args=parser.parse_args()
    print(publish(dt.datetime.now(IST).date(), args.preview))

if __name__ == "__main__":
    try:
        main()
    except (ValueError,OSError,KeyError) as error:
        sys.exit(str(error))
