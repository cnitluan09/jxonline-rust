"""Hồi quy đồng bộ dữ liệu: dùng fixture độc lập, không cần data/."""
from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import patch

import sync_shaolin as sync


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.client, self.server, self.out = (self.base / name for name in ("client", "server", "out"))
        self.manifest = {"scripts": ["script/npc.lua"], "maps": {"4": "cave"}}
        self.put(self.server, "script/npc.lua", "function main() end\r\n".encode())
        self.wor = b"[MAIN]\nrect=1,2,3,4\n"
        self.put(self.client, "maps/cave.wor", self.wor)
        self.put(self.server, "maps/cave.wor", b"server-wor")
        self.put(self.client, "maps/cave/v_001/001_region_c.dat", b"terrain")
        self.put(self.server, "maps/cave/v_001/001_region_s.dat", b"npcs")

    def put(self, root, rel, raw):
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        return path

    def plan(self):
        return sync.plan(self.client, self.server, self.out, self.manifest)

    def test_sync_is_repeatable_prefers_client_and_preserves_patches(self):
        writes, report = self.plan()
        self.assertFalse(self.out.exists(), "planning must not write")
        sync.commit_files(writes)
        self.assertEqual((self.out / "server/maps/cave.wor").read_bytes(), self.wor)
        self.assertEqual((self.out / "server/script/npc.lua").read_bytes(), sync.BOM + b"function main() end\r\n")
        custom = self.put(self.out, "server/script/npc.lua", b"-- ban dich va ban va\nfunction main() end")
        writes, _ = self.plan()
        self.assertEqual(writes, {})
        self.assertIn(b"ban va", custom.read_bytes())
        self.assertTrue(any(f["source"].startswith("server 6.0") for f in report["files"]))

    def test_missing_source_is_detected_before_any_write(self):
        (self.client / "maps/cave.wor").unlink()
        (self.server / "maps/cave.wor").unlink()
        with self.assertRaises(sync.SyncError):
            self.plan()
        self.assertFalse(self.out.exists())

    def test_client_only_geometry_is_not_reported_as_server_npcs(self):
        (self.server / "maps/cave/v_001/001_region_s.dat").unlink()
        writes, report = self.plan()
        self.assertEqual(report["client_only_maps"], ["4"])
        self.assertTrue(any(str(p).endswith("server/maps/cave/v_001/001_region_c.dat") for p in writes))

    def test_invalid_script_and_empty_source_fail_before_writing(self):
        for raw in (b"\0", b"\xff", b""):
            self.put(self.server, "script/npc.lua", raw)
            with self.assertRaises(sync.SyncError):
                self.plan()
            self.assertFalse(self.out.exists())

    def test_gbk_and_utf8_bom(self):
        text = "-- 少林\r\nfunction main() end"
        self.assertEqual(sync.script_bytes(text.encode("gbk")), sync.BOM + text.encode())
        self.assertEqual(sync.script_bytes(sync.BOM + text.encode()), sync.BOM + text.encode())

    def test_bad_wor_never_publishes_scripts(self):
        for raw in (b"not a map", b"[MAIN]\nrect=5,6,1,2\n"):
            self.put(self.client, "maps/cave.wor", raw)
            with self.assertRaises(sync.SyncError):
                self.plan()
            self.assertFalse(self.out.exists())

    def test_external_includes_are_reported_not_imported(self):
        self.put(self.server, "script/npc.lua", b'Include("\\\\script\\\\global\\\\shared.lua")\n')
        writes, report = self.plan()
        self.assertEqual(report["missing_includes"], ["script/global/shared.lua"])
        self.assertFalse(any(p.name == "shared.lua" for p in writes))

    def test_path_traversal_and_symlink_escape_are_rejected(self):
        with self.assertRaises(sync.SyncError):
            sync.safe(self.out, "../outside")
        self.out.mkdir()
        (self.out / "server").symlink_to(self.server, target_is_directory=True)
        with self.assertRaises(sync.SyncError):
            self.plan()

    def test_publish_failure_rolls_back_and_keeps_concurrent_edit(self):
        a, b = self.out / "a", self.out / "b"
        self.put(self.out, "b", b"concurrent")
        with self.assertRaises(FileExistsError):
            sync.commit_files({a: b"new", b: b"stale"})
        self.assertFalse(a.exists())
        self.assertEqual(b.read_bytes(), b"concurrent")
        self.assertEqual(list(self.out.glob(".shaolin-*")), [])

    def test_worldset_rejects_wrong_count_duplicate_or_missing_world(self):
        raw = b"[Init]\nCount=2\n[World]\nWorld00=4\nWorld01=103\n"
        self.assertEqual(sync.check_worldset(raw, [4, 103]), [])
        updated = sync.register_worlds(raw, [4, 103, 107])
        self.assertEqual(sync.check_worldset(updated, [4, 103, 107]), [])
        self.assertEqual(sync.register_worlds(updated, [4, 103, 107]), updated)
        for raw in (
            b"Count=3\nWorld00=4\nWorld01=103\n",
            b"Count=2\nWorld00=4\nWorld00=103\n",
            b"Count=2\nWorld00=4\nWorld01=4\n",
        ):
            with self.assertRaises(sync.SyncError):
                sync.check_worldset(raw, [4, 103])

    def test_registry_update_rolls_back_and_detects_concurrent_change(self):
        registry = self.put(self.out, "worldset.ini", b"old")
        blocked = self.put(self.out, "existing", b"keep")
        with self.assertRaises(FileExistsError):
            sync.commit_files({registry: b"new", blocked: b"oops"}, {registry: b"old"})
        self.assertEqual(registry.read_bytes(), b"old")
        with self.assertRaises(sync.SyncError):
            sync.commit_files({registry: b"new"}, {registry: b"stale"})
        self.assertEqual(registry.read_bytes(), b"old")

    def test_cli_check_and_missing_dependency_never_write(self):
        manifest = self.put(self.base, "manifest.json", json.dumps(self.manifest).encode())
        self.put(self.out, "server/maps/worldset.ini", b"Count=1\nWorld00=4\n")
        args = ["sync_shaolin", str(self.client), str(self.server), "--output", str(self.out), "--check"]
        with patch.object(sync, "MANIFEST", manifest), patch("sys.argv", args):
            self.assertEqual(sync.main(), 0)
        self.assertFalse((self.out / "server/script/npc.lua").exists())
        self.put(self.server, "script/npc.lua", b'Include("\\\\script\\\\missing.lua")\n')
        with patch.object(sync, "MANIFEST", manifest), patch("sys.argv", args[:-1]):
            self.assertEqual(sync.main(), 1)
        self.assertFalse((self.out / "server/script/npc.lua").exists())


if __name__ == "__main__":
    unittest.main()
