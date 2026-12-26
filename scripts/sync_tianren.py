#!/usr/bin/env python3
"""Đồng bộ nền Thiên Nhẫn theo manifest và phối hợp với sync_tianren_shxt.py.

Không ghi đè trọn script/global/skills_table.lua hay các nhánh dùng chung với phái khác.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_quest_data
import sync_tianren_shxt

MANIFEST = Path(__file__).with_name("tianren_data_manifest.json")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--output", type=Path, default=Path("data"))
    parser.add_argument("--check", action="store_true")
    known, _ = parser.parse_known_args(argv)

    # Kiểm tra trước sync_tianren_shxt nếu skills_table.lua có sẵn ở đích.
    server_root = known.output / "server"
    skills_table = server_root / "script/global/skills_table.lua"
    if skills_table.is_file():
        try:
            # Xác thực định dạng 715 trước khi ghi bất kỳ file nào.
            sync_tianren_shxt.sync(server_root, check=True)
        except (OSError, ValueError) as error:
            print(f"LỖI (sync_tianren_shxt): {error}")
            return 1

    old_argv = sys.argv
    try:
        if argv is not None:
            sys.argv = [old_argv[0], *argv]
        rc = sync_quest_data.main(MANIFEST)
    finally:
        sys.argv = old_argv

    if rc != 0:
        return rc

    if skills_table.is_file():
        try:
            changes = sync_tianren_shxt.sync(server_root, check=known.check)
        except (OSError, ValueError) as error:
            print(f"LỖI (sync_tianren_shxt): {error}")
            return 1
        for rel in changes:
            print(("Cần vá SHXT: " if known.check else "Đã vá SHXT: ") + rel)
        if known.check and changes:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
