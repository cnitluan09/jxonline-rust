"""Unit test (không cần data/) cho scripts/sync_fengling_ferry.py (#551)."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sync_fengling_ferry as fld


class FenglingFerrySyncTests(unittest.TestCase):
    def test_sync_cleans_scripts_maps_and_schedule_idempotently(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            for rel in fld.CLEAN_FILES:
                p = data / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text("-- dirty pgaming jiefang_jieri 1692 signet_head\n", encoding="utf-8")
            for extra in ("fld_landingtimer.lua", "fldmap_boat2.lua", "fldmap_boat3.lua"):
                (data / fld.FLD_DIR_REL / extra).write_text('Include("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_head.lua")\n', encoding="utf-8")

            ml = data / fld.MAPLIST_REL
            ml.parent.mkdir(parents=True, exist_ok=True)
            ml.write_text(
                "337=中原北区\\渡船\n337_NewWorldParam=PARTNER_OFF\n338_NewWorldParam=PARTNER_OFF\n339_NewWorldParam=PARTNER_OFF\n",
                encoding="utf-8",
            )
            stt = data / fld.SYSTIME_REL
            stt.write_text(
                "HOUR\tMIN\tSCRIPT\t\t\n11\t1\t\\script\\missions\\fengling_ferry\\fldmap_boat1.lua\n21\t2\t\\script\\missions\\fengling_ferry\\fldmap_boat1.lua\n23\t7\t\\script\\missions\\fengling_ferry\\fldmap_boat1.lua\n",
                encoding="utf-8",
            )
            spawn_src = Path(tmp) / "src_spawn.txt"
            spawn_src.write_text("XPOS\tYPOS\n50400\t102240\n50560\t102048\n", encoding="utf-8")

            changes1 = fld.sync(data, spawn_source=spawn_src)
            self.assertGreater(len(changes1), 0)
            self.assertEqual(fld.scan_forbidden(data), [])
            self.assertNotIn("PARTNER_OFF", ml.read_text(encoding="utf-8"))
            self.assertIn("11\t0\t", stt.read_text(encoding="utf-8"))
            self.assertIn("21\t0\t", stt.read_text(encoding="utf-8"))
            self.assertIn("23\t0\t", stt.read_text(encoding="utf-8"))
            self.assertIn("Msg2MSAll(MISSIONID,", (data / fld.FLD_DIR_REL / "fld_death.lua").read_text(encoding="utf-8-sig"))
            self.assertIn("posation <= 0 or posation > 3", (data / fld.FLD_DIR_REL / "fld_head.lua").read_text(encoding="utf-8-sig"))

            # Lần 2 không còn thay đổi nào.
            changes2 = fld.sync(data, spawn_source=spawn_src)
            self.assertEqual(changes2, [])


if __name__ == "__main__":
    unittest.main()
