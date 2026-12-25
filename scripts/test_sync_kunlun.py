"""Unit test (không cần data/) cho manifest và đồng bộ nền Côn Lôn (#560)."""
import json
from pathlib import Path
import struct
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_quest_data as sync

MANIFEST_PATH = Path(__file__).with_name("kunlun_data_manifest.json")
OUT_OF_SCOPE_MAPS = {"123", "124", "133", "134", "142", "143", "144", "146", "147", "148", "149", "150", "151", "152"}


class KunlunManifestTests(unittest.TestCase):
    def test_manifest_scope_excludes_rooms_and_issue_365(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        maps = manifest["maps"]
        scripts = manifest["scripts"]

        self.assertEqual(len(scripts), len(set(scripts)))
        self.assertTrue(set(maps).isdisjoint(OUT_OF_SCOPE_MAPS))
        for required in ("122", "125", "126", "127", "128", "129", "130", "131", "132", "135", "136", "137", "138", "139", "140", "141", "145", "228"):
            self.assertIn(required, maps)
        for name in (
            "昆仑接引弟子.lua",
            "战斗_kll10_动物.lua",
            "战斗_kll20_土匪.lua",
            "战斗_kll30_雪豹.lua",
            "路人_kll60_老者.lua",
            "战斗_kll60_中原山贼首领.lua",
            "战斗_kll60_西南山贼首领.lua",
            "战斗_kll60_江南山贼首领.lua",
            "战斗_kll60_西北山贼首领.lua",
            "战斗_kll60_山贼首领.lua",
            "捡拾_kll60_宝箱.lua",
        ):
            self.assertTrue(any(p.endswith("/" + name) for p in scripts), name)
        self.assertFalse(any(p.startswith("script/task/150skilltask/") for p in scripts))

    def test_sync_idempotent_and_preserves_other_schools(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            client, server, out = (Path(tmp) / p for p in ("client", "server", "out"))

            def put(root: Path, rel: str, content: bytes) -> Path:
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(content)
                return p

            for rel in manifest["scripts"]:
                put(server, rel, b"function main() end\n")
            for folder in manifest["maps"].values():
                put(client, f"maps/{folder}.wor", b"[MAIN]\nrect=1,2,3,4\n")
                put(client, f"maps/{folder}/v_001/002_region_c.dat", struct.pack("<III", 1, 0, 0))
                put(server, f"maps/{folder}/v_001/002_region_s.dat", struct.pack("<III", 1, 0, 0))
            other = put(out, "server/script/other_school.lua", b"keep me")
            shared = put(out, "server/script/global/skills_table.lua", b"function add_kl() end\n")

            writes, report = sync.plan(client, server, out, manifest)
            self.assertEqual(report["missing_includes"], [])
            self.assertNotIn(shared, writes)
            sync.commit_files(writes)
            self.assertEqual(other.read_bytes(), b"keep me")
            self.assertEqual(shared.read_bytes(), b"function add_kl() end\n")
            # Lần 2 không ghi thêm thay đổi.
            self.assertEqual(sync.plan(client, server, out, manifest)[0], {})

    def test_missing_source_fails_without_partial_write(self) -> None:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp:
            client, server, out = (Path(tmp) / p for p in ("client", "server", "out"))
            (out / "server").mkdir(parents=True)
            with self.assertRaises(sync.SyncError):
                sync.plan(client, server, out, manifest)
            self.assertEqual(list((out / "server").iterdir()), [])


if __name__ == "__main__":
    unittest.main()
