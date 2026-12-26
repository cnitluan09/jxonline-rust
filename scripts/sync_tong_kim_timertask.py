#!/usr/bin/env python3
"""Idempotent sync script fixing classic Tong Kim timer tasks 4 and 5 in timertask.txt.

In `data/server/settings/timertask.txt`, entries 4 and 5 may point to missing
`\\script\\missions\\tongkimxua\\smalltimer.lua` / `totaltimer.lua` files.
This updates them to the real classic Tong Kim scripts under
`\\script\\missions\\宋金战场pk战\\`:
- Task 4: `\\script\\missions\\宋金战场pk战\\宋金战场消息触发器.lua`
- Task 5: `\\script\\missions\\宋金战场pk战\\赛程总时间触发器.lua`
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

EXPECTED_TASKS: dict[int, str] = {
    4: r"\script\missions\宋金战场pk战\宋金战场消息触发器.lua",
    5: r"\script\missions\宋金战场pk战\赛程总时间触发器.lua",
}


def fix_timertask_text(text: str) -> tuple[str, list[int]]:
    eol = "\r\n" if "\r\n" in text else "\n"
    lines = text.splitlines()
    changed_ids: list[int] = []
    out: list[str] = []
    seen: set[int] = set()

    for line in lines:
        parts = line.split("\t", 1)
        if len(parts) == 2:
            raw_id = parts[0].lstrip("\ufeff").strip()
            if raw_id.isdigit():
                tid = int(raw_id)
                if tid in EXPECTED_TASKS:
                    seen.add(tid)
                    want = f"{tid}\t{EXPECTED_TASKS[tid]}"
                    if line != want:
                        out.append(want)
                        changed_ids.append(tid)
                        continue
        out.append(line)

    for tid in sorted(EXPECTED_TASKS):
        if tid not in seen:
            out.append(f"{tid}\t{EXPECTED_TASKS[tid]}")
            changed_ids.append(tid)

    trailing = eol if text.endswith(("\n", "\r\n")) else ""
    return eol.join(out) + trailing, changed_ids


def sync(repo_root: Path, check_only: bool = False) -> list[int]:
    data_server = repo_root / "data/server"
    timertask = data_server / "settings/timertask.txt"
    if not timertask.exists():
        raise FileNotFoundError(f"missing {timertask}")

    for tid, win_path in EXPECTED_TASKS.items():
        rel = win_path.lstrip("\\").replace("\\", "/")
        if not (data_server / rel).exists():
            raise FileNotFoundError(f"missing timer {tid} target script: {data_server / rel}")

    old = timertask.read_text(encoding="utf-8-sig")
    new, changed_ids = fix_timertask_text(old)
    if changed_ids and not check_only:
        timertask.write_text(new, encoding="utf-8")
    return changed_ids


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify without modifying timertask.txt.",
    )
    args = parser.parse_args()
    changed = sync(args.repo_root, check_only=args.check)
    if args.check:
        if changed:
            print(f"timertask.txt needs update for tasks: {changed}")
            return 1
        print("OK: timertask.txt tasks 4 and 5 point to classic Tong Kim scripts")
        return 0
    if changed:
        print(f"updated timertask.txt tasks: {changed}")
    else:
        print("already up to date (tasks 4 and 5)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
