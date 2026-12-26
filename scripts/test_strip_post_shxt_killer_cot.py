#!/usr/bin/env python3
"""Unit tests for scripts/strip_post_shxt_killer_cot.py (no data/ required)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from strip_post_shxt_killer_cot import (
    clean_dragonboat_main,
    clean_include,
    clean_kill_level,
    clean_lib_killlevel,
    clean_mission_match,
    clean_nieshichen,
    clean_npc,
    clean_npc_death,
)


class StripPostShxtKillerCotTests(unittest.TestCase):
    def test_clean_nieshichen_is_idempotent(self) -> None:
        sample = (
            'Include("\\\\script\\\\event\\\\birthday_jieri\\\\200905\\\\class.lua");\n'
            'Include("\\\\script\\\\global\\\\pgaming\\\\configserver\\\\configall.lua")\n'
            'Include("\\\\script\\\\missions\\\\challengeoftime\\\\rank_perday.lua");\n'
            '--KILLER_MAXCOUNT\t\t= 8;\t--每天杀人上限8人\n'
            'function main()\n'
            '\tif NPCNhipThiTran ~= 1 then\n'
            '\t\treturn Talk(1, "", "closed")\n'
            '\tend\n'
            '\tif (tbBirthday0905:IsActDate() == 1) then\n'
            '\t\ttinsert(tbDialog, 12, ContentList[29]);\n'
            '\tend\n'
            'end\n'
            'function check()\n'
            '\tif (cnt >= SoLuongBossSatThuTrongNgay) then return 0 end\n'
            'end\n'
        )
        once = clean_nieshichen(sample)
        self.assertIn("KILLER_MAXCOUNT = 8", once)
        self.assertIn("cnt >= KILLER_MAXCOUNT", once)
        self.assertNotIn("SoLuongBossSatThuTrongNgay", once)
        self.assertNotIn("NPCNhipThiTran", once)
        self.assertEqual(clean_nieshichen(once), once)

    def test_clean_include_and_dragonboat_main(self) -> None:
        inc = (
            'IncludeLib("RELAYLADDER")\n'
            'Include("\\\\script\\\\missions\\\\boss\\\\bigboss.lua")\n'
            'TIME_SIGNUP\t\t\t\t= 10\n'
            'CHUANGGUAN30_MAP_ID = 957\n'
            'VARV_BATCH_MODEL = 32\n'
            'function kickout()\n'
            '\ttl_addPlayerExp(EXP)\n'
            'end\n'
        )
        once_inc = clean_include(inc)
        self.assertIn("TIME_SIGNUP\t\t\t\t= 5", once_inc)
        self.assertIn("AddOwnExp(EXP)", once_inc)
        self.assertEqual(clean_include(once_inc), once_inc)

        db = (
            'Include("\\\\script\\\\missions\\\\challengeoftime\\\\include.lua")\n'
            'Include("\\\\script\\\\global\\\\pgaming\\\\configserver\\\\configall.lua")\n'
            'if (GetTeamSize() < SoNguoiThapNhatThamGiaVuotAi) then return end\n'
            'SetTask(1550,SoLanVuotAiTrongNgay);\n'
        )
        once_db = clean_dragonboat_main(db)
        self.assertIn("COT_MIN_TEAM_SIZE = 4", once_db)
        self.assertIn("COT_DAILY_LIMIT = 2", once_db)
        self.assertNotIn("SoNguoiThapNhatThamGiaVuotAi", once_db)
        self.assertNotIn("SoLanVuotAiTrongNgay", once_db)
        self.assertEqual(clean_dragonboat_main(once_db), once_db)

    def test_bom_and_dead_batch_table(self) -> None:
        bom_inc = '\ufeffIncludeLib("RELAYLADDER")\nTIME_SIGNUP = 10\n'
        cleaned = clean_include(bom_inc)
        self.assertTrue(cleaned.startswith("-- [stripped post-SHXT] IncludeLib"))
        self.assertNotIn("\ufeff", cleaned)
        self.assertEqual(clean_include(cleaned), cleaned)

        npc_death = (
            'local tbAward_batch = \n'
            '{\n'
            '\t[15] = 2,\n'
            '\t[28] = 2,\n'
            '}\n\n'
            'function award_batch_extend(batch)\nend\n'
        )
        cleaned_nd = clean_npc_death(npc_death)
        self.assertNotIn("tbAward_batch", cleaned_nd)
        self.assertEqual(clean_npc_death(cleaned_nd), cleaned_nd)

    def test_other_cleaners_idempotent(self) -> None:
        for fn, text in (
            (clean_kill_level, 'IncludeLib("RELAYLADDER")\nLadder_NewLadder(10119, "a", 1, 1)\n'),
            (clean_lib_killlevel, 'Include("\\\\script\\\\task\\\\tollgate\\\\killer\\\\mibao_head.lua")\ntongaward_killer()\n'),
            (clean_mission_match, 'Include("\\\\script\\\\event\\\\storm\\\\function.lua")\nBigBoss:RemoveChuangGuanBonus()\n'),
            (clean_npc, 'Include("\\\\script\\\\activitysys\\\\config\\\\32\\\\talkdailytask.lua")\nfunction add_transfer_npc()\n\tx()\nend\n'),
            (clean_npc_death, 'IL("RELAYLADDER");\nPhanThuong_VuotAi()\n'),
        ):
            once = fn(text)
            self.assertEqual(fn(once), once)


if __name__ == "__main__":
    unittest.main()
