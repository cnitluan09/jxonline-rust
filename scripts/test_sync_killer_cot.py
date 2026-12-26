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
    COT_SCRIPTS,
    DROPRATE_FILES,
    KILLER_SCRIPTS,
    KILLER_TXT_REL,
    MAP_FOLDER_WIN,
    MAP_REL,
    WOR_REL,
    ensure_worldset_maps,
    find_ci,
    sync,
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

    def test_find_ci_and_sync_lowercase_worldset_maplist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            data_server = repo / "data/server"

            # Create lowercase worldset.ini and maplist.ini
            ws = data_server / "maps/worldset.ini"
            ws.parent.mkdir(parents=True, exist_ok=True)
            ws.write_text("[Init]\nCount=0\n\n[World]\n", encoding="utf-8")

            ml = data_server / "settings/maplist.ini"
            ml.parent.mkdir(parents=True, exist_ok=True)
            ml_lines = ["[List]"] + [f"{mid}={MAP_FOLDER_WIN}" for mid in ALL_MAP_IDS]
            ml.write_text("\n".join(ml_lines) + "\n", encoding="utf-8")

            self.assertEqual(find_ci(data_server, "maps/WorldSet.ini"), ws)
            self.assertEqual(find_ci(data_server, "settings/MapList.ini"), ml)

            # Create minimal required files
            region_dir = data_server / MAP_REL / "v_099"
            region_dir.mkdir(parents=True, exist_ok=True)
            (region_dir / "100_region_s.dat").write_bytes(b"")
            (data_server / WOR_REL).write_text("", encoding="utf-8")
            kt = data_server / KILLER_TXT_REL
            kt.parent.mkdir(parents=True, exist_ok=True)
            rows = ["Id\tBossName\tBossInfo"] + [f"{i}\tBoss{i}\tInfo" for i in range(1, 161)]
            kt.write_text("\n".join(rows) + "\n", encoding="utf-8-sig")
            for rel in (*DROPRATE_FILES, *KILLER_SCRIPTS, *COT_SCRIPTS):
                p = data_server / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text("", encoding="utf-8")

            changed, _warnings = sync(repo, None, check_only=False)
            self.assertTrue(any("worldset.ini" in c.casefold() for c in changed))

            # check_only succeeds with lowercase filenames
            changed_check, _ = sync(repo, None, check_only=True)
            self.assertEqual(changed_check, [])


if __name__ == "__main__":
    unittest.main()
