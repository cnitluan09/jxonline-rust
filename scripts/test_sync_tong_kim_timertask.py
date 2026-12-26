#!/usr/bin/env python3
"""Unit tests for scripts/sync_tong_kim_timertask.py (no data/ required)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sync_tong_kim_timertask import EXPECTED_TASKS, fix_timertask_text


class SyncTongKimTimertaskTests(unittest.TestCase):
    def test_fixes_broken_entries_and_is_idempotent(self) -> None:
        sample = (
            "TASK\tSCRIPT\n"
            "3\t\\script\\missions\\pktimer1.lua\n"
            "4\t\\script\\missions\\tongkimxua\\smalltimer.lua\n"
            "5\t\\script\\missions\\tongkimxua\\totaltimer.lua\n"
            "6\t\\script\\other.lua\n"
        )
        updated, changed = fix_timertask_text(sample)
        self.assertEqual(changed, [4, 5])
        self.assertIn(f"4\t{EXPECTED_TASKS[4]}\n", updated)
        self.assertIn(f"5\t{EXPECTED_TASKS[5]}\n", updated)
        self.assertNotIn("tongkimxua", updated)

        updated2, changed2 = fix_timertask_text(updated)
        self.assertEqual(changed2, [])
        self.assertEqual(updated2, updated)

    def test_appends_when_missing(self) -> None:
        sample = "TASK\tSCRIPT\n1\t\\script\\a.lua\n"
        updated, changed = fix_timertask_text(sample)
        self.assertEqual(changed, [4, 5])
        self.assertIn(f"4\t{EXPECTED_TASKS[4]}", updated)
        self.assertIn(f"5\t{EXPECTED_TASKS[5]}", updated)


if __name__ == "__main__":
    unittest.main()
