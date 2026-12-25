"""Unit test (không cần data/) cho scripts/sync_huanghe_yaowang_maps.py (#365)."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_huanghe_yaowang_maps as hh


class HuangheYaowangSyncTests(unittest.TestCase):
    def test_sync_registers_worlds_converts_lua_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            shxt = Path(tmp) / "shxt"
            srv = Path(tmp) / "srv"
            (data / "server/maps").mkdir(parents=True)
            (data / "server/settings").mkdir(parents=True)
            (data / "client/maps").mkdir(parents=True)

            (data / "server/maps/worldset.ini").write_text(
                "[Init]\nCount=1\n[World]\nWorld00=122\n",
                encoding="utf-8",
            )
            ml = ["[List]"]
            for mid, lvl in hh.EXPECTED_LEVELS.items():
                ml.append(f"{mid}={hh.MAP_PATHS[mid].replace('/', chr(92))}")
                ml.append(f"{mid}_NpcAutoLevelFlag=1")
                ml.append(f"{mid}_NpcAutoLevelMin={lvl}")
                ml.append(f"{mid}_NpcAutoLevelMax={lvl}")
            (data / "server/settings/maplist.ini").write_text("\n".join(ml) + "\n", encoding="utf-8")

            for rel in hh.MAP_PATHS.values():
                cw = shxt / f"maps/{rel}.wor"
                cw.parent.mkdir(parents=True, exist_ok=True)
                cw.write_text("[MAIN]\nrect=1,1,2,2\n", encoding="utf-8")
                cr = shxt / f"maps/{rel}/v_001/001_region_c.dat"
                cr.parent.mkdir(parents=True, exist_ok=True)
                cr.write_bytes(b"regc")

                sw = srv / f"maps/{rel}.wor"
                sw.parent.mkdir(parents=True, exist_ok=True)
                sw.write_text("[MAIN]\nrect=1,1,2,2\n", encoding="utf-8")
                sr = srv / f"maps/{rel}/v_001/001_region_s.dat"
                sr.parent.mkdir(parents=True, exist_ok=True)
                sr.write_bytes(b"regs")

            lua_src = srv / "script/西北北区/黄河源头/test.lua"
            lua_src.parent.mkdir(parents=True, exist_ok=True)
            lua_src.write_bytes("-- 黄河测试\nfunction main() end\n".encode("gbk"))

            first = hh.sync(data, shxt_dir=shxt, server_dir=srv)
            self.assertEqual(first["registered"], hh.MAPS)
            self.assertEqual(first["copied_lua"], 1)
            self.assertEqual(first["missing_ws"], [])
            self.assertEqual(first["post_shxt"], [])
            lua_dst = data / "server/script/西北北区/黄河源头/test.lua"
            self.assertTrue(lua_dst.read_bytes().startswith(hh.BOM))
            self.assertIn("黄河测试", lua_dst.read_bytes().decode("utf-8-sig"))

            second = hh.sync(data, shxt_dir=shxt, server_dir=srv)
            self.assertEqual(second["registered"], [])
            self.assertEqual(second["copied_map_c"], 0)
            self.assertEqual(second["copied_map_s"], 0)
            self.assertEqual(second["copied_lua"], 0)
            self.assertEqual(second["kept_lua"], 1)

            count, entries = hh.parse_worldset((data / "server/maps/worldset.ini").read_bytes())
            self.assertEqual(count, 1 + len(hh.MAPS))
            self.assertEqual(len(entries), 1 + len(hh.MAPS))


if __name__ == "__main__":
    unittest.main()
