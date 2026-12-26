#!/usr/bin/env python3
"""Đồng bộ nền Thiên Vương theo manifest; không ghi đè Lua đã vá hoặc dữ liệu phái khác."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sync_quest_data import main

if __name__ == "__main__":
    raise SystemExit(main(Path(__file__).with_name("tianwang_data_manifest.json")))
