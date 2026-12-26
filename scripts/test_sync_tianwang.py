"""Unit test (không cần data/) cho manifest và đồng bộ nền Thiên Vương (#561)."""
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_quest_data as sync

MANIFEST_PATH = Path(__file__).with_name("tianwang_data_manifest.json")
OUT_OF_SCOPE_MAPS = {"63", "64", "75"}


class TianwangManifestTests(unittest.TestCase):
    def _run_main(self, client: Path, server: Path, out: Path, *extra: str) -> int:
        args = ["sync_tianwang", str(client), str(server), "--output", str(out), *extra]
        with patch("sys.argv", args):
            return sync.main(MANIFEST_PATH)

    def _put(self, root: Path, rel: str, content: bytes) -> Path:
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(content)
        return p

    def _init_ini(self, out: Path, manifest: dict) -> Path:
        registry = self._put(out, "server/maps/worldset.ini", b"[Init]\nCount=1\n[World]\nWorld00=9\n")
        rows = "[List]\n" + "\n".join(f"{mid}={folder}" for mid, folder in manifest["maps"].items())
        self._put(out, "server/settings/maplist.ini", rows.encode())
        return registry

    def test_manifest_scope_excludes_rooms_63_64_and_map_75(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        maps = manifest["maps"]
        scripts = manifest["scripts"]

        self.assertEqual(len(scripts), len(set(scripts)))
        self.assertTrue(set(maps).isdisjoint(OUT_OF_SCOPE_MAPS))
        for required in (
            "53", "59", "60", "61", "62", "65", "66", "67", "68", "69",
            "70", "71", "73", "74", "77", "131", "155", "176",
        ):
            self.assertIn(required, maps)
        for name in (
            "天王接引弟子.lua",
            "twnpc01.lua",
            "twnpc02.lua",
            "twnpc03.lua",
            "twnpc10.lua",
            "twnpc11.lua",
            "twenemy01.lua",
            "twenemy02_1.lua",
            "twenemy02_2.lua",
            "twenemy02_3.lua",
            "twenemy03.lua",
            "twenemy04.lua",
            "twenemy05.lua",
            "twenemy06_1.lua",
            "twenemy06_2.lua",
            "twobj01.lua",
            "twobj02.lua",
            "twobj03.lua",
            "twobj04.lua",
            "天王帮_码头帮众对话.lua",
            "巴陵县_洞庭湖码头船夫1对话.lua",
            "巴陵县_洞庭湖码头船夫2对话.lua",
            "巴陵县_酒店老板对话.lua",
            "tw_ontime.lua",
            "巴陵县_杂货店老板对话.lua",
            "巴陵县_药店老板对话.lua",
            "路人_张小泉.lua",
            "路人_何暮雪.lua",
            "路人_丘英.lua",
        ):
            self.assertTrue(any(p.endswith("/" + name) for p in scripts), name)
        self.assertFalse(any("帮众家" in p for p in scripts))
        self.assertFalse(any(p.startswith("script/task/150skilltask/") for p in scripts))

    def test_sync_idempotent_and_preserves_long_wu_and_other_schools(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            client, server, out = (Path(tmp) / p for p in ("client", "server", "out"))

            for rel in manifest["scripts"]:
                self._put(server, rel, b"function main() end\n")
            for folder in manifest["maps"].values():
                self._put(client, f"maps/{folder}.wor", b"[MAIN]\nrect=1,2,3,4\n")
                self._put(client, f"maps/{folder}/v_001/002_region_c.dat", struct.pack("<III", 1, 0, 0))
                self._put(server, f"maps/{folder}/v_001/002_region_s.dat", struct.pack("<III", 1, 0, 0))
            registry = self._init_ini(out, manifest)
            other = self._put(out, "server/script/other_school.lua", b"keep me")
            shared = self._put(out, "server/script/global/skills_table.lua", b"function add_tw() end\n")
            longwu = self._put(
                out,
                "server/script/两湖区/巴陵县/npc/巴陵县_杂货店老板对话.lua",
                b"-- keep jiaoyutasknpc.lua\nfunction main() end\n",
            )

            self.assertEqual(self._run_main(client, server, out), 0)
            self.assertEqual(other.read_bytes(), b"keep me")
            self.assertEqual(shared.read_bytes(), b"function add_tw() end\n")
            self.assertIn(b"jiaoyutasknpc.lua", longwu.read_bytes())
            self.assertEqual(
                sync.check_worldset(registry.read_bytes(), [9] + [int(m) for m in manifest["maps"]]),
                [],
            )
            snapshot = {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()}
            self.assertEqual(self._run_main(client, server, out), 0)
            self.assertEqual(snapshot, {p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()})

    def test_missing_source_fails_without_partial_write(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            client, server, out = (Path(tmp) / p for p in ("client", "server", "out"))
            registry = self._init_ini(out, manifest)
            before = registry.read_bytes()
            self.assertEqual(self._run_main(client, server, out), 1)
            self.assertEqual(registry.read_bytes(), before)
            self.assertFalse((out / "server/script").exists())


if __name__ == "__main__":
    unittest.main()
