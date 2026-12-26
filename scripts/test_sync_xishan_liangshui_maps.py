"""Unit test (không cần data/) cho scripts/sync_xishan_liangshui_maps.py (#366)."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_xishan_liangshui_maps as xl


class XishanLiangshuiSyncTests(unittest.TestCase):
    def test_sync_registers_worlds_converts_lua_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            shxt = Path(tmp) / "shxt"
            srv = Path(tmp) / "srv"
            (data / "server/maps").mkdir(parents=True)
            (data / "server/settings").mkdir(parents=True)
            (data / "client/maps").mkdir(parents=True)

            (data / "server/maps/worldset.ini").write_text(
                "[Init]\nCount=1\n[World]\nWorld00=195\n",
                encoding="utf-8",
            )
            (data / "server/settings/maplist.ini").write_text(
                "[List]\n"
                "175=江南区\\西山村\n"
                "181=江南区\\罗霄山\\两水洞迷宫\n"
                "181_NpcAutoLevelFlag=1\n"
                "181_NpcAutoLevelMin=85\n"
                "181_NpcAutoLevelMax=85\n",
                encoding="utf-8",
            )

            for rel in xl.MAP_PATHS.values():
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

            lua_src = srv / "script/江南区/西山村/trap/西山村to雁荡山.lua"
            lua_src.parent.mkdir(parents=True, exist_ok=True)
            lua_src.write_bytes("-- 西山村\nfunction main() end\n".encode("gbk"))

            first = xl.sync(data, shxt_dir=shxt, server_dir=srv)
            self.assertEqual(first["registered"], [175, 181])
            self.assertEqual(first["copied_lua"], 1)
            lua_dst = data / "server/script/江南区/西山村/trap/西山村to雁荡山.lua"
            self.assertTrue(lua_dst.read_bytes().startswith(xl.BOM))

            second = xl.sync(data, shxt_dir=shxt, server_dir=srv)
            self.assertEqual(second["registered"], [])
            self.assertEqual(second["copied_map_c"], 0)
            self.assertEqual(second["copied_map_s"], 0)
            self.assertEqual(second["copied_lua"], 0)
            self.assertEqual(second["kept_lua"], 1)

            count, entries = xl.parse_worldset((data / "server/maps/worldset.ini").read_bytes())
            self.assertEqual(count, 3)
            self.assertEqual(len(entries), 3)


if __name__ == "__main__":
    unittest.main()
