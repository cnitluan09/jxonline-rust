#!/usr/bin/env python3
"""Idempotent cleanup script removing post-SHXT and PGaming hooks from killer & CoT Lua scripts.

Targets SHXT 2006 rules for issue #539 (epic #374):
- Killer daily limit: KILLER_MAXCOUNT = 8 (was PGaming 10)
- CoT min team size: COT_MIN_TEAM_SIZE = 4 (was PGaming 1)
- CoT daily limit: COT_DAILY_LIMIT = 2 (was PGaming 1)
- CoT signup duration: TIME_SIGNUP = 5 minutes (was 10)
- Strips post-SHXT includes/calls: pgaming, birthday_jieri/200905, change_destiny,
  jiefangri_award, G_ACTIVITY, tbLog, storm, BigBoss, greatnight_huang_event,
  doubleexp, activitysys, rank_perday, mibao, chuangguang30, VARV_XIAONIESHICHEN_BATCH,
  VARV_BATCH_MODEL, tongaward_*, and RELAYLADDER calls.

Note: out-of-scope files (`chuangguang30*.lua`, `rank_perday.lua`, `doubleexp.lua`,
`mibao_head.lua`, `shashou_mibao.lua`, `npc/transfer.lua`, `item/chuangguanbaoxiang.lua`)
are left unreferenced and are not included by any SHXT killer/CoT script.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

STRIP_TAG = "-- [stripped post-SHXT] "


def _comment_line(line: str) -> str:
    stripped = line.lstrip("\ufeff")
    if stripped.lstrip().startswith(STRIP_TAG):
        return stripped
    indent_len = len(stripped) - len(stripped.lstrip(" \t"))
    return f"{stripped[:indent_len]}{STRIP_TAG}{stripped[indent_len:]}"


def _comment_matching_lines(text: str, patterns: tuple[str, ...]) -> str:
    compiled = tuple(re.compile(p) for p in patterns)
    out: list[str] = []
    for line in text.split("\n"):
        bare = line.lstrip("\ufeff")
        if not bare.lstrip().startswith("--") and any(rx.search(bare) for rx in compiled):
            out.append(_comment_line(bare))
        else:
            out.append(bare)
    return "\n".join(out)


def _with_lf(text: str, fn) -> str:
    crlf = "\r\n" in text
    norm = text.replace("\r\n", "\n")
    res = fn(norm)
    return res.replace("\n", "\r\n") if crlf else res


def clean_nieshichen(text: str) -> str:
    def _apply(s: str) -> str:
        s = _comment_matching_lines(
            s,
            (
                r'Include\("\\\\script\\\\event\\\\birthday_jieri\\\\200905\\\\',
                r'Include\("\\\\script\\\\lib\\\\log\.lua"\)',
                r'Include\("\\\\script\\\\global\\\\pgaming\\\\configserver\\\\configall\.lua"\)',
                r'Include\("\\\\script\\\\missions\\\\challengeoftime\\\\rank_perday\.lua"\)',
                r'tbLog:PlayerActionLog\(',
            ),
        )
        if "KILLER_MAXCOUNT = 8" not in s:
            s = s.replace(
                "--KILLER_MAXCOUNT\t\t= 8;\t--每天杀人上限8人\n",
                "--KILLER_MAXCOUNT\t\t= 8;\t--每天杀人上限8人\nKILLER_MAXCOUNT = 8\n",
                1,
            )
        s = s.replace("SoLuongBossSatThuTrongNgay", "KILLER_MAXCOUNT")
        s = re.sub(
            r'\tif NPCNhipThiTran ~= 1 then\n\t\treturn Talk\([^\n]+\n\tend\n',
            '',
            s,
        )
        s = re.sub(
            r'\tif \(tbBirthday0905:IsActDate\(\) == 1\) then\n\t\ttinsert\(tbDialog, 12, ContentList\[29\]\);\n\tend\n',
            '',
            s,
        )
        s = s.replace(
            'Describe(DescLink_NieShiChen..ContentList[26], 4, ContentList[25], "<#> Kiểm tra điều kiện tổ đội/#tbCOT_Party:CheckCondition()",ContentList[27],ContentList[11]);',
            'Describe(DescLink_NieShiChen..ContentList[26], 3, ContentList[25],ContentList[27],ContentList[11]);',
        )
        return s

    return _with_lf(text, _apply)


def clean_kill_level(text: str) -> str:
    return _with_lf(
        text,
        lambda s: _comment_matching_lines(
            s,
            (
                r'IncludeLib\("RELAYLADDER"\)',
                r'Include\("\\\\script\\\\event\\\\change_destiny\\\\mission\.lua"\)',
                r'Include\(\s*"\\\\script\\\\tong\\\\contribution_entry\.lua"\s*\)',
                r'Ladder_NewLadder\(',
                r'tbChangeDestiny:completeMission_Killer\(',
                r'G_ACTIVITY:OnMessage\(',
            ),
        ),
    )


def clean_lib_killlevel(text: str) -> str:
    def _apply(s: str) -> str:
        s = _comment_matching_lines(
            s,
            (
                r'Include\("\\\\script\\\\tong\\\\tong_award_head\.lua"\)',
                r'Include\("\\\\script\\\\lib\\\\awardtemplet\.lua"\)',
                r'Include\("\\\\script\\\\task\\\\tollgate\\\\killer\\\\mibao_head\.lua"\)',
                r'Include\("\\\\script\\\\activitysys\\\\playerfunlib\.lua"\)',
                r'Include\("\\\\script\\\\global\\\\pgaming\\\\configserver\\\\phanthuonghoatdong\.lua"\)',
                r'tongaward_killer\(\)',
                r'bosssatthu[2-9]x\(\)',
            ),
        )
        # Neutralize jiefangri_award() (2011 event) cleanly without breaking callers.
        s = re.sub(
            r'function jiefangri_award\(\)\n(?:[^\n]*\n)*?end\s*\Z',
            'function jiefangri_award()\n\t-- [stripped post-SHXT] 2011 event removed\nend\n',
            s,
        )
        return s

    return _with_lf(text, _apply)


def clean_include(text: str) -> str:
    def _apply(s: str) -> str:
        s = re.sub(r'^TIME_SIGNUP\s*=\s*10\b', 'TIME_SIGNUP\t\t\t\t= 5', s, flags=re.MULTILINE)
        s = _comment_matching_lines(
            s,
            (
                r'IncludeLib\("RELAYLADDER"\)',
                r'Include\("\\\\script\\\\tong\\\\tong_award_head\.lua"\)',
                r'Include\("\\\\script\\\\missions\\\\boss\\\\bigboss\.lua"\)',
                r'Include\("\\\\script\\\\task\\\\task_addplayerexp\.lua"\)',
                r'^CHUANGGUAN30_',
                r'^PLAYER_MAP_TASK\b',
                r'^COUNT_LIMIT\b',
                r'^VARV_XIAONIESHICHEN_BATCH\b',
                r'^VARV_BATCH_MODEL\b',
            ),
        )
        s = s.replace("tl_addPlayerExp(EXP)", "AddOwnExp(EXP)")
        s = re.sub(
            r'\tlocal name, data = Ladder_GetLadderInfo\(map\[2\], random\(1, 10\)\);\n'
            r'\tif \(name ~= nil and name ~= ""\) then\n'
            r'\t\treturn name;\n'
            r'\tend\n',
            '\t-- [stripped post-SHXT] Ladder_GetLadderInfo removed\n',
            s,
        )
        return s

    return _with_lf(text, _apply)


def clean_mission_match(text: str) -> str:
    def _apply(s: str) -> str:
        s = _comment_matching_lines(
            s,
            (
                r'Include\("\\\\script\\\\event\\\\storm\\\\function\.lua"\)',
                r'BigBoss:RemoveChuangGuanBonus\(',
                r'SetTask\(STORM_TASKID_GAMEID_SS,',
            ),
        )
        s = re.sub(
            r'\tif storm_valid_game\(2\) then\n'
            r'\t\tstorm_add_pointex\(2, 40\)\n'
            r'\t\tstorm_end\(2\)\n'
            r'\tend\n',
            '\t-- [stripped post-SHXT] storm_valid_game(2) block removed\n',
            s,
        )
        return s

    return _with_lf(text, _apply)


def clean_dragonboat_main(text: str) -> str:
    def _apply(s: str) -> str:
        s = _comment_matching_lines(
            s,
            (
                r'Include\("\\\\script\\\\lib\\\\log\.lua"\)',
                r'Include\("\\\\script\\\\global\\\\pgaming\\\\configserver\\\\configall\.lua"\)',
                r'Include\("\\\\script\\\\activitysys\\\\g_activity\.lua"\)',
                r'Include\("\\\\script\\\\activitysys\\\\playerfunlib\.lua"\)',
                r'G_ACTIVITY:OnMessage\(',
                r'PlayerFunLib:AddTaskDaily\(',
                r'tbLog:PlayerActionLog\(',
            ),
        )
        if "COT_MIN_TEAM_SIZE = 4" not in s:
            header = (
                "COT_MIN_TEAM_SIZE = 4\n"
                "COT_DAILY_LIMIT = 2\n"
            )
            s = re.sub(
                r'(Include\("\\{1,2}script\\{1,2}missions\\{1,2}challengeoftime\\{1,2}include\.lua"\)[ \t]*\n)',
                lambda m: m.group(1) + header,
                s,
                count=1,
            )
        s = s.replace("SoNguoiThapNhatThamGiaVuotAi", "COT_MIN_TEAM_SIZE")
        s = s.replace("SoLanVuotAiTrongNgay", "COT_DAILY_LIMIT")
        s = re.sub(
            r'\t\t\t\t\tif PlayerFunLib:GetTaskDailyCount\(3079\) > 1 then\n'
            r'(?:[^\n]*\n){0,6}?\t\t\t\t\tend\n',
            '',
            s,
        )
        s = re.sub(
            r'\t\t\t\tlocal ndate = tonumber\(GetLocalDate\("%H"\)\)\n'
            r'\t\t\t\tif ndate <= 22 and ndate >= 10 and blevel == 1 then\n'
            r'\t\t\t\t\tSetMissionV\(VARV_BATCH_MODEL,1\)\n'
            r'\t\t\t\telse\n'
            r'\t\t\t\t\tSetMissionV\(VARV_BATCH_MODEL,0\)\n'
            r'\t\t\t\tend\n',
            '\t\t\t\t-- [stripped post-SHXT] VARV_BATCH_MODEL block removed\n',
            s,
        )
        return s

    return _with_lf(text, _apply)


def clean_npc(text: str) -> str:
    def _apply(s: str) -> str:
        s = _comment_matching_lines(
            s,
            (
                r'Include\("\\\\script\\\\missions\\\\basemission\\\\lib\.lua"\)',
                r'Include\("\\\\script\\\\activitysys\\\\config\\\\32\\\\talkdailytask\.lua"\)',
            ),
        )
        s = re.sub(
            r'\tif batch == GetMissionV\(VARV_XIAONIESHICHEN_BATCH\) and GetMissionV\(VARV_BATCH_MODEL\) == 1 then\n'
            r'(?:[^\n]*\n){0,6}?\tend\n',
            '\t-- [stripped post-SHXT] VARV_XIAONIESHICHEN_BATCH spawn removed\n',
            s,
        )
        s = re.sub(
            r'\tif \(batch == 11\) then\n\t\t%tbTalkDailyTask:AddTalkNpc\([^\n]+\n\telseif \(batch == 21\) then\n',
            '\tif (batch == 21) then\n',
            s,
        )
        s = re.sub(
            r'function add_transfer_npc\(\)\n(?:[^\n]*\n)*?end',
            'function add_transfer_npc()\n\t-- [stripped post-SHXT] chuangguang30 transfer NPC removed\nend',
            s,
        )
        return s

    return _with_lf(text, _apply)


def clean_npc_death(text: str) -> str:
    def _apply(s: str) -> str:
        s = _comment_matching_lines(
            s,
            (
                r'IL\("RELAYLADDER"\)',
                r'Include\("\\\\script\\\\event\\\\storm\\\\function\.lua"\)',
                r'Include\("\\\\script\\\\event\\\\great_night\\\\huangzhizhang\\\\event\.lua"\)',
                r'Include\("\\\\script\\\\activitysys\\\\',
                r'Include\("\\\\script\\\\event\\\\change_destiny\\\\mission\.lua"\)',
                r'Include\("\\\\script\\\\task\\\\task_award_extend\.lua"\)',
                r'Include\("\\\\script\\\\event\\\\birthday_jieri\\\\200905\\\\class\.lua"\)',
                r'Include\("\\\\script\\\\missions\\\\challengeoftime\\\\rank_perday\.lua"\)',
                r'Include\("\\\\script\\\\lib\\\\awardtemplet\.lua"\)',
                r'Include\("\\\\script\\\\missions\\\\challengeoftime\\\\doubleexp\.lua"\)',
                r'Include\("\\\\script\\\\global\\\\pgaming\\\\configserver\\\\phanthuonghoatdong\.lua"\)',
                r'AddExp_Skill_Extend\(',
                r'BigBoss:AddChuangGuanPoint\(',
                r'Chuangguan_checkdoubleexp\(',
                r'G_ACTIVITY:OnMessage\(',
                r'tbBirthday0905\.',
                r'tongaward_challengeoutoftime\(',
                r'PhanThuong_VuotAi\(\)',
                r'update_gbtask\(',
                r'Ladder_NewLadder\(',
                r'tbChangeDestiny:completeMission_NieShiChen\(',
            ),
        )
        s = re.sub(
            r'\tif\(GetMissionV\(VARV_MISSION_RESULT\) == 1\) then\n'
            r'\t\tstorm_addpoint\(2, LIMIT_FINISH - time\)\n'
            r'\tend\n',
            '\t-- [stripped post-SHXT] storm_addpoint removed\n',
            s,
        )
        s = re.sub(
            r'\t\tif\(greatnight_huang_event\(3\) == 1\) then\n'
            r'(?:[^\n]*\n){0,8}?\t\tend;\n',
            '\t\t-- [stripped post-SHXT] greatnight_huang_event removed\n',
            s,
        )
        s = re.sub(
            r'\t\t\tif %tbAward_batch\[batch\] and GetMissionV\(VARV_BATCH_MODEL\) == 1 then\n'
            r'(?:[^\n]*\n){0,12}?\t\t\tend\n',
            '\t\t\t-- [stripped post-SHXT] VARV_BATCH_MODEL / xiaonieshichen award removed\n',
            s,
        )
        s = re.sub(
            r'\t\t\tif GetMissionV\(VARV_BATCH_MODEL\) == 1 and batch == GetMissionV\(VARV_XIAONIESHICHEN_BATCH\) then\n'
            r'(?:[^\n]*\n){0,10}?\t\t\tend\n',
            '',
            s,
        )
        s = re.sub(
            r'\tfor i = 1, 10 do \n\t\tname , value = Ladder_GetLadderInfo\(LadderId, i\)\n(?:[^\n]*\n){0,8}?\tend\n',
            '\t-- [stripped post-SHXT] Ladder_GetLadderInfo ranking block removed\n',
            s,
        )
        s = re.sub(
            r'\t\t\t\tif \(GetTask\(tsk_rank_lastdate\) == ndate\) then\n(?:[^\n]*\n){0,12}?\t\t\t\tend\n',
            '\t\t\t\t-- [stripped post-SHXT] tsk_rank_* daily ranking removed\n',
            s,
        )
        s = re.sub(
            r'\t\tif GetMissionV\(VARV_BATCH_MODEL\) == 1 and GetMissionV\(VARV_BOARD_TIMER\) <= CHUANGGUAN30_TIME_LIMIT  then\n'
            r'\t\t\tadd_transfer_npc\(\)\n'
            r'\t\telse\n'
            r'\t\t\tkickout\(\);\n'
            r'\t\tend\n',
            '\t\tkickout();\n',
            s,
        )
        s = re.sub(
            r'\t\t\tif GetMissionV\(VARV_BATCH_MODEL\) == 1 then\n\t\t\tend\n',
            '',
            s,
        )
        # Drop dead post-SHXT batch award table left after removing VARV_BATCH_MODEL block.
        s = re.sub(
            r'local tbAward_batch\s*=\s*\n\{[^}]*\}\n+',
            '',
            s,
        )
        return s

    return _with_lf(text, _apply)


CLEANERS = {
    "script/task/tollgate/killer/nieshichen.lua": clean_nieshichen,
    "script/task/tollgate/killer/kill_level.lua": clean_kill_level,
    "script/task/tollgate/killer/lib_killlevel.lua": clean_lib_killlevel,
    "script/missions/challengeoftime/include.lua": clean_include,
    "script/missions/challengeoftime/mission_match.lua": clean_mission_match,
    "script/missions/challengeoftime/npc/dragonboat_main.lua": clean_dragonboat_main,
    "script/missions/challengeoftime/npc.lua": clean_npc,
    "script/missions/challengeoftime/npc_death.lua": clean_npc_death,
}


def run(repo_root: Path, check_only: bool = False) -> list[str]:
    changed: list[str] = []
    data_server = repo_root / "data/server"
    for rel, fn in CLEANERS.items():
        path = data_server / rel
        if not path.exists():
            raise FileNotFoundError(f"missing {path}")
        old = path.read_text(encoding="utf-8-sig")
        new = fn(old)
        if new != old:
            changed.append(rel)
            if not check_only:
                path.write_text(new, encoding="utf-8")
    return changed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Report files that would change without modifying them.",
    )
    args = parser.parse_args()
    changed = run(args.repo_root, check_only=args.check)
    if args.check:
        if changed:
            print("needs cleanup:")
            for rel in changed:
                print(f"  {rel}")
            return 1
        print(f"OK: {len(CLEANERS)} scripts already clean of post-SHXT hooks")
        return 0
    if changed:
        for rel in changed:
            print(f"cleaned data/server/{rel}")
    else:
        print(f"already clean ({len(CLEANERS)} scripts)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
