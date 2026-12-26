#!/usr/bin/env python3
"""Idempotent sync and verification script for Killer & Challenge of Time data.

Checks/copies (when `--server-root` or `JX_SERVER_ROOT` is provided):
- `data/server/maps/特殊用地/杀手的试炼/` (v_099..v_103 `*_region_s.dat`) and `.wor`
- `data/server/maps/WorldSet.ini` registration for maps 464-479 (Sơ cấp) and 480-495 (Cao cấp)
- `data/server/settings/maplist.ini` entries for maps 464-495
- `data/server/settings/task/tollgate/killer/killer.txt` (160 bosses, IDs 1-160)
- `data/server/settings/droprate/boss/bosstask_lev{20..90}.ini` (8 files)
- `data/server/script/task/tollgate/killer/` (5 files)
- `data/server/script/missions/challengeoftime/` (15 files)

Data source note:
- SHXT 2006 `data/client/` contains `maps/特殊用地/杀手的试炼.wor` and `杀手的试炼24.jpg`,
  but lacks `maps/特殊用地/杀手的试炼/` (`*_region_c.dat`), the Lua scripts, and `killer.txt`.
  Server terrain (`*_region_s.dat`), scripts, and tables come from `data/server/`.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

MAP_IDS_BASIC = tuple(range(464, 480))
MAP_IDS_ADVANCED = tuple(range(480, 496))
ALL_MAP_IDS = MAP_IDS_BASIC + MAP_IDS_ADVANCED

MAP_FOLDER_WIN = r"特殊用地\杀手的试炼"
MAP_REL = Path("maps/特殊用地/杀手的试炼")
WOR_REL = Path("maps/特殊用地/杀手的试炼.wor")
WORLDSET_REL = Path("maps/WorldSet.ini")
MAPLIST_REL = Path("settings/maplist.ini")
KILLER_TXT_REL = Path("settings/task/tollgate/killer/killer.txt")

DROPRATE_FILES = tuple(
    Path(f"settings/droprate/boss/bosstask_lev{lv}.ini")
    for lv in range(20, 91, 10)
)

KILLER_SCRIPTS = (
    "script/task/tollgate/killer/kill_level.lua",
    "script/task/tollgate/killer/lib_killlevel.lua",
    "script/task/tollgate/killer/mibao_head.lua",
    "script/task/tollgate/killer/nieshichen.lua",
    "script/task/tollgate/killer/shashou_mibao.lua",
)

COT_SCRIPTS = (
    "script/missions/challengeoftime/chuangguang30.lua",
    "script/missions/challengeoftime/chuangguang30_playerdeath.lua",
    "script/missions/challengeoftime/doubleexp.lua",
    "script/missions/challengeoftime/include.lua",
    "script/missions/challengeoftime/item/chuangguanbaoxiang.lua",
    "script/missions/challengeoftime/mission_match.lua",
    "script/missions/challengeoftime/npc.lua",
    "script/missions/challengeoftime/npc/dragonboat_main.lua",
    "script/missions/challengeoftime/npc/transfer.lua",
    "script/missions/challengeoftime/npc_death.lua",
    "script/missions/challengeoftime/player_death.lua",
    "script/missions/challengeoftime/rank_perday.lua",
    "script/missions/challengeoftime/timer_board.lua",
    "script/missions/challengeoftime/timer_close.lua",
    "script/missions/challengeoftime/timer_match.lua",
)


def find_ci(base: Path, rel: Path | str) -> Path:
    """Resolve `rel` under `base` case-insensitively (handles Linux FS case differences)."""
    cur = base
    for part in str(rel).replace("\\", "/").split("/"):
        if not part:
            continue
        if cur.is_dir():
            hit = next((p for p in cur.iterdir() if p.name.casefold() == part.casefold()), None)
            cur = hit if hit is not None else cur / part
        else:
            cur = cur / part
    return cur


def copy_if_missing(src_root: Path | None, dst_root: Path, rel: Path | str) -> bool:
    dst = dst_root / rel
    if dst.exists():
        return False
    if src_root is None:
        raise FileNotFoundError(f"missing {dst} (provide --server-root or JX_SERVER_ROOT)")
    src = src_root / rel
    if not src.exists():
        raise FileNotFoundError(f"missing source {src}")
    dst.parent.mkdir(parents=True, exist_ok=True)
    if src.is_dir():
        shutil.copytree(src, dst)
    else:
        shutil.copy2(src, dst)
    return True


def ensure_worldset_maps(worldset_path: Path, map_ids: tuple[int, ...] = ALL_MAP_IDS) -> list[int]:
    """Ensure every map id is registered in WorldSet.ini and Init.Count covers it."""
    raw = worldset_path.read_text(encoding="utf-8")
    sep = "\r\n" if "\r\n" in raw else "\n"
    added: list[int] = []

    indices = [int(m.group(1)) for m in re.finditer(r"^World(\d+)=", raw, re.MULTILINE)]
    next_idx = (max(indices) + 1) if indices else 0

    lines_to_add: list[str] = []
    for map_id in map_ids:
        if not re.search(rf"^World\d+={map_id}\s*$", raw, re.MULTILINE):
            lines_to_add.append(f"World{next_idx}={map_id}")
            next_idx += 1
            added.append(map_id)

    if not added:
        return []

    updated = raw.rstrip("\r\n") + sep + sep.join(lines_to_add) + sep
    count_match = re.search(r"^Count=(\d+)\s*$", updated, re.MULTILINE)
    if count_match and int(count_match.group(1)) < next_idx:
        updated = re.sub(
            r"^Count=\d+(\s*)$",
            f"Count={next_idx}\\1",
            updated,
            count=1,
            flags=re.MULTILINE,
        )
    worldset_path.write_text(updated, encoding="utf-8")
    return added


def validate_maplist(maplist_path: Path, map_ids: tuple[int, ...] = ALL_MAP_IDS) -> list[str]:
    """Validate that maps 464-495 all point to `特殊用地\\杀手的试炼`."""
    text = maplist_path.read_text(encoding="utf-8")
    errors: list[str] = []
    for map_id in map_ids:
        m = re.search(rf"^{map_id}=(.+?)\s*$", text, re.MULTILINE)
        if m is None:
            errors.append(f"maplist.ini missing entry for map {map_id}")
        elif m.group(1).strip() != MAP_FOLDER_WIN:
            errors.append(f"maplist.ini map {map_id} points to {m.group(1)!r}, expected {MAP_FOLDER_WIN!r}")
    return errors


def validate_killer_txt(killer_txt_path: Path) -> list[str]:
    """Validate that killer.txt contains header + 160 boss rows (IDs 1..160)."""
    lines = [
        line.strip()
        for line in killer_txt_path.read_text(encoding="utf-8-sig").splitlines()
        if line.strip()
    ]
    if len(lines) != 161:
        return [f"killer.txt expected 161 non-empty lines (header + 160 bosses), got {len(lines)}"]
    ids: list[int] = []
    for line in lines[1:]:
        first_col = line.split("\t", 1)[0].strip()
        try:
            ids.append(int(first_col))
        except ValueError:
            return [f"killer.txt invalid boss id: {first_col!r}"]
    expected = list(range(1, 161))
    if ids != expected:
        return [f"killer.txt boss IDs mismatch (expected 1..160 contiguous, got {len(ids)} entries)"]
    return []


def sync(repo_root: Path, server_root: Path | None, check_only: bool = False) -> tuple[list[str], list[str]]:
    data_server = repo_root / "data/server"
    data_client = repo_root / "data/client"
    changed: list[str] = []
    warnings: list[str] = []

    required_rels = (MAP_REL, WOR_REL, KILLER_TXT_REL, *DROPRATE_FILES, *KILLER_SCRIPTS, *COT_SCRIPTS)
    for rel in required_rels:
        if check_only:
            if not (data_server / rel).exists():
                raise FileNotFoundError(f"missing {data_server / rel}")
        elif copy_if_missing(server_root, data_server, rel):
            changed.append(f"copied data/server/{rel}")

    region_files = list((data_server / MAP_REL).rglob("*_region_s.dat"))
    if not region_files:
        raise FileNotFoundError(f"no *_region_s.dat found under {data_server / MAP_REL}")

    if not (data_client / WOR_REL).exists():
        warnings.append(f"missing client .wor: data/client/{WOR_REL}")
    if not (data_client / MAP_REL).exists():
        warnings.append(
            f"data/client/{MAP_REL} is absent in SHXT 2006 client (using server terrain in data/server/{MAP_REL})"
        )

    worldset_path = find_ci(data_server, WORLDSET_REL)
    maplist_path = find_ci(data_server, MAPLIST_REL)

    if check_only:
        ws_text = worldset_path.read_text(encoding="utf-8")
        missing_ws = [
            mid for mid in ALL_MAP_IDS
            if not re.search(rf"^World\d+={mid}\s*$", ws_text, re.MULTILINE)
        ]
        if missing_ws:
            raise ValueError(f"WorldSet.ini missing maps: {missing_ws}")
    else:
        added_ws = ensure_worldset_maps(worldset_path, ALL_MAP_IDS)
        if added_ws:
            changed.append(f"registered maps in {worldset_path.relative_to(data_server)}: {added_ws}")

    errors = validate_maplist(maplist_path, ALL_MAP_IDS)
    errors.extend(validate_killer_txt(data_server / KILLER_TXT_REL))
    if errors:
        raise ValueError("; ".join(errors))

    return changed, warnings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
    )
    parser.add_argument(
        "--server-root",
        type=Path,
        default=Path(os.environ["JX_SERVER_ROOT"]) if os.environ.get("JX_SERVER_ROOT") else None,
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify data without copying or editing any files.",
    )
    args = parser.parse_args()
    changed, warnings = sync(args.repo_root, args.server_root, check_only=args.check)
    for w in warnings:
        print(f"warning: {w}")
    if changed:
        for item in changed:
            print(item)
    else:
        print("OK: maps 464-495, killer.txt (160 bosses), 8 droprates, and 20 scripts verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
