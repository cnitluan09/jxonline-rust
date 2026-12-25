#!/usr/bin/env python3
"""Unit tests for scripts/sync_killer_cot.py (no data/ required)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sync_killer_cot import (
    ALL_MAP_IDS,
    MAP_FOLDER_WIN,
    ensure_worldset_maps,
    validate_killer_txt,
    validate_maplist,
)


class SyncKillerCotTests(unittest.TestCase):
    def test_ensure_worldset_maps_adds_missing_and_updates_count(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ws = Path(tmp) / "WorldSet.ini"
            ws.write_text("[Init]\nCount=2\n\n[World]\nWorld0=1\nWorld1=464\n", encoding="utf-8")

            added = ensure_worldset_maps(ws, (464, 465, 466))
            self.assertEqual(added, [465, 466])
            text = ws.read_text(encoding="utf-8")
            self.assertIn("Count=4\n", text)
            self.assertIn("World2=465\n", text)
            self.assertIn("World3=466\n", text)

            # Second run is idempotent
            self.assertEqual(ensure_worldset_maps(ws, (464, 465, 466)), [])

    def test_validate_maplist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            ml = Path(tmp) / "maplist.ini"
            lines = ["[List]"] + [f"{mid}={MAP_FOLDER_WIN}" for mid in ALL_MAP_IDS]
            ml.write_text("\n".join(lines) + "\n", encoding="utf-8")
            self.assertEqual(validate_maplist(ml), [])

            lines[-1] = f"{ALL_MAP_IDS[-1]}=wrong\\folder"
            ml.write_text("\n".join(lines) + "\n", encoding="utf-8")
            errs = validate_maplist(ml)
            self.assertEqual(len(errs), 1)
            self.assertIn(str(ALL_MAP_IDS[-1]), errs[0])

    def test_validate_killer_txt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            kt = Path(tmp) / "killer.txt"
            rows = ["Id\tBossName\tBossInfo\tBilBossPosW\tBilBossPosX\tBilBossPosY"]
            rows.extend(f"{i}\tBoss{i}\tInfo\t73\t100\t100" for i in range(1, 161))
            kt.write_text("\n".join(rows) + "\n", encoding="utf-8-sig")
            self.assertEqual(validate_killer_txt(kt), [])

            rows.pop()
            kt.write_text("\n".join(rows) + "\n", encoding="utf-8-sig")
            self.assertEqual(len(validate_killer_txt(kt)), 1)


if __name__ == "__main__":
    unittest.main()
