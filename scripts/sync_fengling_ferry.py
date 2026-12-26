#!/usr/bin/env python3
"""Đồng bộ file tọa độ quái Phong Lăng Độ và làm sạch script theo phạm vi SHXT (#551).

Cách dùng:
    python scripts/sync_fengling_ferry.py --check
    python scripts/sync_fengling_ferry.py --spawn-source "<đường dẫn 渡船刷怪点.txt>"

Chạy lại nhiều lần vẫn an toàn (idempotent).
"""

from __future__ import annotations

import argparse
from pathlib import Path
import re
import sys

BOM = b"\xef\xbb\xbf"
ROOT = Path(__file__).resolve().parents[1]

SPAWN_DST_REL = "server/settings/maps/中原北区/渡船/渡船刷怪点.txt"
MAPLIST_REL = "server/settings/MapList.ini"
SYSTIME_REL = "server/settings/systemtimetask.txt"

FLD_DIR_REL = "server/script/missions/fengling_ferry"
BOATMAN_DIR_REL = "server/script/中原北区/风陵渡/npc"

FORBIDDEN_TOKENS = (
    "pgaming",
    "jiefang_jieri",
    "activitysys",
    "change_destiny",
    "huoyuedu",
    "1692",
    "signet_head",
    "1094",
    "2745",
    "AddStatData",
    "tbLog",
    "check_new_shuizeitask",
    "PhongLangDo",
    "TAB_LBTT",
    "TAB_LBPLD",
    "PhanThuong_BossThuyTacPhongLangDo",
    "SoLuongRuongTrongNhanThuong",
    "use_suizeilingpai",
    "jf0904_",
    "awardtemplet",
)

CLEAN_BOSSDEATH = """Include("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_head.lua")

function OnDeath(nNpcIndex)
\tlocal str = "<color=red>Chúc mừng cao thủ <color=yellow>"..GetName().."<color> <color=red>đã nhận được phần thưởng khi tiêu diệt Thủy Tặc Đầu Lĩnh tại Phong Lăng Độ"
\tAddGlobalCountNews(str, 2)
\tMsg2SubWorld("Chúc mừng cao thủ <color=yellow>"..GetName().." <color=red>đã nhận được phần thưởng Tiêu diệt Thủy Tặc Đầu Lĩnh tại Phong Lăng Độ")
end
"""

CLEAN_SHUIZEIDEATH = """function OnDeath(nNpcIndex)
end
"""

CLEAN_FLD_DEATH = """Include("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_head.lua")

function OnDeath(Launcher)
\tMsg2Player("Bạn không may tử vong trong lúc đi thuyền.")
\tMsg2MSAll(MISSIONID, GetName().." không may tử vong trong lúc đi thuyền.")
\tlocal camp = GetCamp()
\tSetCurCamp(camp)
\tSetCreateTeam(1)
\tSetDeathScript("")

\tDelMSPlayer(MISSIONID, 0)	--强制该玩家离开Mission
\tSetLogoutRV(0)

\tlocal mapid = SubWorldIdx2ID(SubWorld)
\tif (mapid == 337) then
\t\tNewWorld(fld_landingpos(1))
\telseif (mapid == 338) then
\t\tNewWorld(fld_landingpos(2))
\telseif (mapid == 339) then
\t\tNewWorld(fld_landingpos(3))
\telse
\t\tprint("error:i don't know why")
\tend
end
"""

CLEAN_FLD_SMALLTIMER = """Include("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_head.lua")

function OnTimer()
\tt = GetMissionV(MS_TIMEACC_20SEC) + 1
\tSetMissionV(MS_TIMEACC_20SEC, t)
\tlocal npcindex
\tif (t == ENDSIGN_TIME) then		--报名时间结束，开船
\t\tRunMission(MISSIONID)
\t\tMsg2MSAll(MISSIONID, "Thuyền đi rồi! 30 phút sau sẽ đến bờ Bắc Phong Lăng Độ.")
\tend

\tif (mod(t, 3) == 0) then				--每分钟计数
\t\tSetMissionV(MS_TIMEACC_1MIN, GetMissionV(MS_TIMEACC_1MIN) + 1)
\tend

\tif (t < ENDSIGN_TIME and mod(t, 9) == 0) then
\t\tlocal bf_mint = 10 - GetMissionV(MS_TIMEACC_1MIN)
\t\tMsg2MSAll(MISSIONID, "Còn "..bf_mint.." phút nữa thuyền sẽ rời bến")
\tend

\tif (t >= ENDSIGN_TIME and mod(t, 15) == 0) then
\t\tlocal mint = 39 - GetMissionV(MS_TIMEACC_1MIN)
\t\tMsg2MSAll(MISSIONID, "Còn "..mint.." phút nữa thuyền sẽ đến bờ Bắc Phong Lăng Độ")
\tend

\tif (t == REPORT_TIME) then
\t\tlocal mint = 39 - GetMissionV(MS_TIMEACC_1MIN)
\t\tMsg2MSAll(MISSIONID, "Còn "..mint.." phút nữa thuyền sẽ đến bờ Bắc Phong Lăng Độ")
\tend

\tif (t == UPBOSS_TIME) then		-- 15分钟
\t\tposx, posy = fld_getadata(npcthiefpos)
\t\tnpcindex = AddNpc(725, 85, SubWorld, posx, posy, 1, "Thủy Tặc Đầu Lĩnh", 1)
\t\tSetNpcDeathScript(npcindex, "\\\\script\\\\missions\\\\fengling_ferry\\\\bossdeath.lua");
\t\tMsg2MSAll(MISSIONID, "<color=yellow>Thủy Tặc Đầu Lĩnh đã xuất hiện")
\tend

\tif (t == UPBOSS_TIME2) then		-- 20分钟
\t\tposx, posy = fld_getadata(npcthiefpos)
\t\tnpcindex = AddNpc(725, 85, SubWorld, posx, posy, 1, "Thủy Tặc Đầu Lĩnh", 1)
\t\tSetNpcDeathScript(npcindex, "\\\\script\\\\missions\\\\fengling_ferry\\\\bossdeath.lua");
\t\tMsg2MSAll(MISSIONID, "<color=yellow>Thủy Tặc Đầu Lĩnh đã xuất hiện")
\tend

\tif (t == UPBOSS_TIME3) then
\t\tposx, posy = fld_getadata(npcthiefpos)
\t\tnpcindex = AddNpc(725, 85, SubWorld, posx, posy, 1, "Thủy Tặc Đầu Lĩnh", 1)
\t\tSetNpcDeathScript(npcindex, "\\\\script\\\\missions\\\\fengling_ferry\\\\bossdeath.lua");
\t\tMsg2MSAll(MISSIONID, "<color=yellow>Thủy Tặc Đầu Lĩnh đã xuất hiện")
\tend
end
"""

CLEAN_FLDMAP_BOAT1 = """Include("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_head.lua");

function fenglingdu_main()
\torgworld = SubWorld
\tfor i = 1, getn( boatMAPS ) do
\t\tmapid = boatMAPS[ i ]

\t\tboatidx = SubWorldID2Idx(mapid)
\t\tif (boatidx < 0) then
\t\t\tprint("ERROR !!!BoatMap1 Is Not In This Server!", mapid);
\t\t\tSubWorld = orgworld;
\t\t\treturn
\t\tend
\t\tSubWorld = boatidx
\t\tCloseMission(MISSIONID);
\t\tOpenMission(MISSIONID)
\t\tSetMissionV(MS_STATE, 1)
\tend
\tSubWorld = orgworld
\tstr = "Cuộc đua thuyền ở Phong Lăng Độ chuẩn bị khai cuộc, hãy mau đến bờ phía Nam ở Phong Lăng Độ gặp Thuyền phu nộp Lệnh bài Phong Lăng Độ hoặc 200 quyển Mật đồ thần bí để tham gia lên thuyền!"
\tAddGlobalCountNews(str, 3)
end
"""

CLEAN_MISSION = """Include("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_head.lua")

function InitMission()
\tfor i = 1, 100 do
\t\tSetMissionV(i , 0);
\tend
\tworldid = SubWorldIdx2ID(SubWorld)
\tClearMapNpc(worldid)
\tClearMapTrap(worldid)
\tClearMapObj(worldid)
\tStartMissionTimer(MISSIONID, 29, FLD_TIMER_1)		--20秒计时
\tStartMissionTimer(MISSIONID, 28, FLD_TIMER_2)		--全场
end

function RunMission()
\tfor i = 1, 30 do
\t\tposx, posy = fld_getadata(npcthiefpos)
\t\tlocal npcindex = AddNpc(724, 95, SubWorld, posx, posy, 0, "Thủy Tặc");
\t\tSetNpcDeathScript(npcindex, "\\\\script\\\\missions\\\\fengling_ferry\\\\shuizeideath.lua");
\tend
\tidx = 0
\tfor i = 1, 100 do
\t\tidx, pidx = GetNextPlayer(MISSIONID, idx, 0);
\t\tif (pidx > 0) then
\t\t\tPlayerIndex = pidx;
\t\t\tSetFightState(1)
\t\t\tPutMessage("Thuyền đi rồi! 30 phút sau sẽ đến bờ Bắc Phong Lăng Độ.")
\t\tend
\t\tif (idx == 0) then
\t\t\tbreak
\t\tend
\tend
end

function EndMission()
\tStopMissionTimer(MISSIONID, 28)
\tStopMissionTimer(MISSIONID, 29)
\tLanding()
\tfor i = 1, 100 do
\t\tSetMissionV(i , 0);
\tend
end

function OnLeave(RoleIndex)
\toldPlayerIndex = PlayerIndex
\tPlayerIndex = RoleIndex
\tMsg2MSAll(MISSIONID, GetName().." không may tử vong trong lúc đi thuyền.")
\tSetCreateTeam(1)
\tForbidEnmity(0);
\tSetDeathScript("")
\tSetFightState(0)
\tForbidChangePK(0)
\tSetPKFlag(0)
\tPlayerIndex = oldPlayerIndex
end

function Landing()
\tMsg2MSAll(MISSIONID, "Đã đến bờ Bắc Phong Lăng Độ.")

\tlocal tbPlayer = {}
\tidx = 0
\tfor i = 1, 100 do
\t\tidx, pidx = GetNextPlayer(MISSIONID, idx, 0)
\t\tif (pidx > 0) then
\t\t\ttbPlayer[getn(tbPlayer) + 1] = pidx;
\t\tend
\t\tif (idx == 0) then
\t\t\tbreak
\t\tend
\tend

\tworldid = SubWorldIdx2ID(SubWorld)

\tfor i = 1, getn(tbPlayer) do
\t\tPlayerIndex = tbPlayer[i]
\t\tcamp = GetCamp()
\t\tSetCurCamp(camp)
\t\tSetCreateTeam(1)
\t\tSetDeathScript("")
\t\tForbidEnmity(0);

\t\tlocal mapid = SubWorldIdx2ID(SubWorld)
\t\tif (mapid == 337) then
\t\t\tSetLogoutRV(0)
\t\t\tNewWorld(fld_landingpos(1))
\t\t\tSetFightState(1)
\t\t\tDisabledUseTownP(1) -- 限制其进入风陵渡北岸使用回城符
\t\t\tSetRevPos(175, 1)	--设定死亡重生点为西山村
\t\telseif (mapid == 338) then
\t\t\tSetLogoutRV(0)
\t\t\tNewWorld(fld_landingpos(2))
\t\t\tSetFightState(1)
\t\t\tDisabledUseTownP(1) -- 限制其进入风陵渡北岸使用回城符
\t\t\tSetRevPos(175, 1)	--设定死亡重生点为西山村
\t\telseif (mapid == 339) then
\t\t\tSetLogoutRV(0)
\t\t\tNewWorld(fld_landingpos(3))
\t\t\tSetFightState(1)
\t\t\tDisabledUseTownP(1) -- 限制其进入风陵渡北岸使用回城符
\t\t\tSetRevPos(175, 1)	--设定死亡重生点为西山村
\t\telse
\t\t\tprint("error:i don't know why")
\t\tend
\tend

\tClearMapNpc(worldid)
\tClearMapTrap(worldid)
\tClearMapObj(worldid)
end
"""

CLEAN_SOUTH_BOATMAN_HEAD = """Include("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_head.lua");
Include("\\\\script\\\\lib\\\\common.lua");
local tbNpcname	= {"Thuyền phu Giáp", "Thuyền phu Ất", "Thuyền phu Bính"};

function south_boatman_main(BOATID)
\tlocal MapId = boatMAPS[ BOATID ]
\tif (MapId > 0) then
\t\tlocal idx = SubWorldID2Idx(MapId)
\t\tif (idx < 0) then
\t\t\tSay("Xin lỗi! Phía trước đang có nguy hiểm! Tạm thời chưa thể lên thuyền!.", 0)
\t\t\tprint("ERROR !!!BoatMap[%d] Must In Same Server!", MapId);
\t\t\treturn
\t\tend
\t\tlocal orgworld = SubWorld
\t\tSubWorld = idx

\t\tboatstate = GetMissionV(MS_STATE)
\t\tnowtime = GetMissionV(MS_TIMEACC_1MIN)

\t\tSubWorld = orgworld

\t\tlocal szNpcname = %tbNpcname[BOATID];
\t\tif (boatstate == 1) then
\t\t\tremaintime = 10 - nowtime
\t\t\tif (remaintime > 0) then
\t\t\t\ttbBoatmanDialog = {format("Lên thuyền/#fld_wanttakeboat(%d)", BOATID), "Lát nữa sẽ quay lại/fld_cancel"};
\t\t\t\tSay(format("%s: Lên thuyền thích thật đó! Còn %d phút là thuyền bắt đầu chạy rồi.", szNpcname, remaintime), getn(tbBoatmanDialog), unpack(tbBoatmanDialog));
\t\t\telse
\t\t\t\tSay(format("%s: Thật không may, thuyền đã xuất phát rồi, ngồi đợi chuyến sau vậy nhé.", szNpcname), 0)
\t\t\tend
\t\telse
\t\t\tSay(format("%s: Thời gian đợt thuyền này vẫn chưa đến, hãy đợi thêm tí nữa hoặc đi bến khác thử xem.", szNpcname), 0)
\t\tend
\t\tSubWorld = orgworld
\tend
end
"""

CLEAN_NORTH_BOATMAN_HEAD = """-- 风陵渡北岸船夫
Include("\\\\script\\\\lib\\\\common.lua");

local tbNorth_Boatman_Info =
{
\t[1] = {szNpcname = "Thuyền phu Giáp", tbMap = {336, 1165, 3043}},
\t[2] = {szNpcname = "Thuyền phu Ất", tbMap = {336, 1299, 2933}},
\t[3] = {szNpcname = "Thuyền phu Bính", tbMap = {336, 1555, 2829}},
};

function north_boatman_main(nId)
\tlocal szNpcname = %tbNorth_Boatman_Info[nId].szNpcname;
\ttbBoatmanDialog = {format("Được thôi! Đi nào!/#tosouth(%d)", nId), "Tạm thời chưa đi!/no"};
\tSay(format("%s: Ngươi muốn ngồi thuyền đến bờ nam Phong Lăng Độ? Đưa ta 200 lạng bạc là được.", szNpcname), getn(tbBoatmanDialog), unpack(tbBoatmanDialog));
end

function tosouth(nId)
\tlocal tbMap = %tbNorth_Boatman_Info[nId].tbMap;
\tlocal szNpcname = %tbNorth_Boatman_Info[nId].szNpcname;

\tif (GetCash() >= 200) then
\t\tNewWorld(unpack(tbMap));
\t\tPay(200);
\t\tDisabledUseTownP(0);
\telse
\t\tTalk(1, "", format("%s: Không có tiền sao ngồi thuyền được nhỉ?", szNpcname));
\tend
end

function no()
end
"""

CLEAN_FLD_HEAD = """--AddEventItem(489)风陵渡领牌
IncludeLib("FILESYS")
MISSIONID = 15			--未定
FRAME2TIME = 18;		--18帧游戏时间相当于1秒钟
boatMAPS = {337, 338, 339};		--南岸渡船地图依顺序为，337南岸上游、338中游、339下游
boatMAP_POS = {1646, 3233}
northMAP = 336
northMAP_POS = {{1158, 2964}, {1343, 2868}, {1482, 2796}}
TNPC_THIEF = {724, 725}
TNPC_THIEF_COUNT = 30
npcthiefpos = "\\\\settings\\\\maps\\\\中原北区\\\\渡船\\\\渡船刷怪点.txt"
FLD_TIMER_1 = 20 * FRAME2TIME	--每20秒公布一下战况
FLD_TIMER_2 = 39 * 60 * FRAME2TIME		--从报名到进入打宝地图39分钟
ENDSIGN_TIME = 10 * 60 * FRAME2TIME / FLD_TIMER_1		--报名时间结束
UPBOSS_TIME = 25 * 60 * FRAME2TIME / FLD_TIMER_1		--开打15分钟时产生第1个BOSS
UPBOSS_TIME2 = 30 * 60 * FRAME2TIME / FLD_TIMER_1		--开打20分钟时产生第2个BOSS
UPBOSS_TIME3 = 35 * 60 * FRAME2TIME / FLD_TIMER_1		--开打25分钟时产生第3个BOSS
REPORT_TIME = 38 * 60 * FRAME2TIME / FLD_TIMER_1

MS_STATE = 1
MS_TIMEACC_1MIN = 2
MS_TIMEACC_20SEC = 3

function fld_wanttakeboat(addr)
\tlocal MapId = boatMAPS[addr]
\tif (not MapId or MapId <= 0) then
\t\tprint("error:fenglingdu script wrong! mapid is nil!")
\t\treturn
\tend
\tlocal idx = SubWorldID2Idx(MapId)
\tif (idx < 0) then
\t\tSay("Xin lỗi! Phía trước đang có nguy hiểm! Tạm thời chưa thể lên thuyền!.", 0)
\t\treturn
\tend
\tif (fld_haveroom() == 1) then
\t\treturn
\tend
\tlocal sz_msg = "Muốn đón thuyền đến bờ Bắc Phong Lăng Độ phải có Phong Lăng Độ lệnh bài hoặc ngươi đưa ta <color=red>200<color> cuốn Mật đồ thần bí, ta sẽ cho ngươi lên thuyền!";
\tlocal str = {
\t\t"Ta có lệnh bài Phong Lăng Độ/use_lingpai",
\t\t"Ta đã thu thập đủ 200 cuốn Mật đồ thần bí/use_juanzhou",
\t\t"Để ta suy nghĩ lại!/fld_cancel",
\t};
\tSay(" "..sz_msg, getn(str), str);
end

function fld_TakeBoat(plindex)
\tlocal orgplayerindex = PlayerIndex
\tPlayerIndex = plindex

\tlocal boatmapid = boatMAPS[BOATID]
\tif (not boatmapid) then
\t\tPlayerIndex = orgplayerindex
\t\treturn 0
\tend

\tlocal oldsubworldindex = SubWorld
\tSubWorld = SubWorldID2Idx(boatmapid)
\tif (fld_haveroom() == 1) then
\t\tSubWorld = oldsubworldindex
\t\tPlayerIndex = orgplayerindex
\t\treturn 0
\tend
\tlocal t = 10 - GetMissionV(MS_TIMEACC_1MIN)
\tif (t <= 0) then
\t\tSubWorld = oldsubworldindex
\t\tPlayerIndex = orgplayerindex
\t\treturn 0
\tend
\tLeaveTeam()
\tif (BOATID ~= 1) then
\t\tForbidEnmity(1);
\tend
\tSetCurCamp(1);
\tSetFightState(0)
\tlocal posx, posy = fld_getadata(npcthiefpos)
\tposx = floor(posx / 32)
\tposy = floor(posy / 32)
\tAddMSPlayer(MISSIONID, 1)
\tNewWorld(boatmapid, posx, posy)
\tMsg2Player("còn "..t.." phút thuyền rời bến, đến bờ Bắc Phong Lăng Độ")
\tDisabledUseTownP(1)	--限制其在渡船内使用回城符
\tSetRevPos(175, 1)		--设置重生点在西山村
\tSetLogoutRV(1)
\tSetCreateTeam(0);
\tSetDeathScript("\\\\script\\\\missions\\\\fengling_ferry\\\\fld_death.lua")
\tSubWorld = oldsubworldindex
\tPlayerIndex = orgplayerindex
\treturn 1
end

function fld_haveroom()
\tif (GetMSPlayerCount(MISSIONID, 1) >= 100) then
\t\tSay("Ngươi đến trễ rồi! Thuyền đã đầy rồi, hãy chờ chuyến sau đi!", 0)
\t\treturn 1
\tend
\treturn 0
end

function GetTabFileHeight(mapfile)
\tif (TabFile_Load(mapfile, mapfile) == 0) then
\t\tprint("Load TabFileError!"..mapfile);
\t\treturn 0
\tend
\treturn TabFile_GetRowCount(mapfile)
end

function GetTabFileData(mapfile, row, col)
\tif (TabFile_Load(mapfile, mapfile) == 0) then
\t\tprint("Load TabFile Error!"..mapfile)
\t\treturn 0
\telse
\t\treturn tonumber(TabFile_GetCell(mapfile, row, col))
\tend
end

function fld_landingpos(posation)
\tif (posation <= 0 or posation > 3) then
\t\tprint("error: i still not know why!")
\t\treturn
\tend
\treturn northMAP, northMAP_POS[posation][1], northMAP_POS[posation][2]
end

function fld_getadata(file)
\tlocal totalcount = GetTabFileHeight(file) - 1;
\tlocal id = random(totalcount);
\tlocal x = GetTabFileData(file, id + 1, 1);
\tlocal y = GetTabFileData(file, id + 1, 2);
\treturn x, y
end

-- 神秘卷轴交付界面
function use_juanzhou()
\tGiveItemUI("Giao Mật đồ thần bí ", "Đặt 200 cuốn Mật đồ thần bí vào ô phía dưới, bạn phải chú ý, nếu Mật đồ thần bí trong ô ít hơn hoặc nhiều hơn 200 cuốn ta sẽ không nhận.", "exchange_juanzhou", "no");
end

-- 确定神秘卷轴数量函数
function exchange_juanzhou(ncount)
\tlocal scrollarray = {}
\tlocal scrollcount = 0
\tlocal scrollidx = {}
\tlocal y = 0
\tfor i = 1, ncount do
\t\tlocal nItemIdx = GetGiveItemUnit(i);
\t\tlocal itemgenre, detailtype, parttype = GetItemProp(nItemIdx)
\t\tif (itemgenre == 6 and detailtype == 1 and parttype == 196) then
\t\t\ty = y + 1
\t\t\tscrollidx[y] = nItemIdx;
\t\t\tscrollarray[i] = GetItemStackCount(nItemIdx)
\t\t\tscrollcount = scrollcount + scrollarray[i]
\t\tend
\tend
\tif (y ~= ncount) then
\t\tSay("Mật đồ thần bí hình như không đúng! Hãy kiểm tra lại xem.", 2, "à! Thì ra đặt nhầm để ta thử lại./use_juanzhou", "Để ta kiểm tra xem sao/no")
\t\treturn
\tend
\tif (scrollcount > 200) then
\t\tSay("Ta chỉ cần 200 cuốn Mật đồ thần bí, còn lại ngươi đem về đi!", 2, "à! Thì ra đặt nhầm để ta thử lại./use_juanzhou", "Để ta kiểm tra xem sao/no")
\t\treturn
\tend
\tif (scrollcount < 200) then
\t\tSay("Mật đồ thần bí chưa đủ! Hãy thử lại xem!", 2, "à! Thì ra đặt nhầm để ta thử lại./use_juanzhou", "Để ta kiểm tra xem sao/no")
\t\treturn
\tend
\tif (scrollcount == 200) then
\t\tif (fld_TakeBoat(PlayerIndex) ~= 1) then
\t\t\tSay("Thời gian không đợi ai cả! Thuyền đã đi rồi, lần sau ngươi hãy quay lại!", 0)
\t\t\treturn
\t\tend
\t\tfor i = 1, y do
\t\t\tRemoveItemByIndex(scrollidx[i])
\t\tend
\tend
end

-- 风陵渡令牌交付界面
function use_lingpai()
\tGiveItemUI("Giao diện giao phí Lệnh bài Phong Lăng Độ", "Dùng 1 cái Lệnh bài Phong Lăng Độ đặt vào ô trống phía dưới. Nếu ngươi lấy những thứ rác rưởi khác đặt vào, ta sẽ không thèm nhận", "exchange_lingpai_1", "no");
end

function exchange_lingpai_1(ncount)
\texchange_lingpai(ncount)
end

-- 确定
function exchange_lingpai(ncount)
\tif (ncount == 0) then
\t\tSay("Hừ! Không có lệnh bài mà muốn ngồi thuyền?", 0)
\t\treturn
\tend
\tif (ncount > 1) then
\t\tSay("Không phải ta bảo ngươi đừng đặt lung tung hay sao?", 0)
\t\treturn
\tend

\tlocal nItemIdx = GetGiveItemUnit(1);
\tlocal nStackCount = GetItemStackCount(nItemIdx);
\tif (nStackCount > 1) then
\t\tSay("Thuyền Phu Bờ Nam: Ta chỉ cần một cái Lệnh Bài, những thứ khác ta không cần", 0)
\t\treturn
\tend

\tlocal itemgenre, detailtype, particular = GetItemProp(nItemIdx);
\tif (itemgenre ~= 4 or detailtype ~= 489) then
\t\tSay("Thuyền Phu Bờ Nam: Ta chỉ cần một cái Lệnh Bài, những thứ khác ta không cần", 2, "à! Thì ra đặt nhầm để ta thử lại./use_lingpai", "Để ta kiểm tra xem sao/no")
\t\treturn
\tend

\tif (fld_TakeBoat(PlayerIndex) ~= 1) then
\t\tSay("Thời gian không đợi ai cả! Thuyền đã đi rồi, lần sau ngươi hãy quay lại!", 0)
\t\treturn
\tend

\tRemoveItemByIndex(nItemIdx);
end

function fld_cancel()
end

function no()
end
"""

CLEAN_FILES = {
    f"{FLD_DIR_REL}/bossdeath.lua": CLEAN_BOSSDEATH,
    f"{FLD_DIR_REL}/shuizeideath.lua": CLEAN_SHUIZEIDEATH,
    f"{FLD_DIR_REL}/fld_death.lua": CLEAN_FLD_DEATH,
    f"{FLD_DIR_REL}/fld_smalltimer.lua": CLEAN_FLD_SMALLTIMER,
    f"{FLD_DIR_REL}/fldmap_boat1.lua": CLEAN_FLDMAP_BOAT1,
    f"{FLD_DIR_REL}/mission.lua": CLEAN_MISSION,
    f"{FLD_DIR_REL}/fld_head.lua": CLEAN_FLD_HEAD,
    f"{BOATMAN_DIR_REL}/south_boatman_head.lua": CLEAN_SOUTH_BOATMAN_HEAD,
    f"{BOATMAN_DIR_REL}/north_boatman_head.lua": CLEAN_NORTH_BOATMAN_HEAD,
}


def encode_bom_crlf(text: str) -> bytes:
    return BOM + text.replace("\r\n", "\n").replace("\n", "\r\n").encode("utf-8")


def normalize_spawn_file(raw: bytes) -> bytes:
    text = raw.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").strip()
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines or lines[0].upper().replace(" ", "\t") != "XPOS\tYPOS":
        raise ValueError(f"Header tọa độ không hợp lệ: {lines[:1]}")
    out = ["XPOS\tYPOS"]
    for ln in lines[1:]:
        parts = ln.split()
        if len(parts) < 2 or not parts[0].isdigit() or not parts[1].isdigit():
            raise ValueError(f"Dòng tọa độ không hợp lệ: {ln!r}")
        out.append(f"{parts[0]}\t{parts[1]}")
    return BOM + ("\r\n".join(out) + "\r\n").encode("utf-8")


def strip_partner_off(raw: bytes) -> bytes:
    text = raw.decode("utf-8-sig")
    crlf = "\r\n" in text
    has_bom = raw.startswith(BOM)
    kept = []
    for line in text.replace("\r\n", "\n").split("\n"):
        if re.match(r"^(337|338|339)_NewWorldParam\s*=\s*PARTNER_OFF\s*$", line.strip(), re.I):
            continue
        kept.append(line)
    out = ("\r\n" if crlf else "\n").join(kept).encode("utf-8")
    return (BOM + out) if has_bom else out


def normalize_systemtimetask(raw: bytes) -> bytes:
    text = raw.decode("utf-8-sig")
    crlf = "\r\n" in text
    has_bom = raw.startswith(BOM)
    lines = text.replace("\r\n", "\n").split("\n")
    out = []
    for line in lines:
        if "fldmap_boat1.lua" in line.lower():
            parts = line.split("\t")
            if len(parts) >= 3 and parts[0].strip().isdigit() and parts[1].strip().isdigit():
                parts[1] = "0"
                line = "\t".join(parts)
        out.append(line)
    encoded = ("\r\n" if crlf else "\n").join(out).encode("utf-8")
    return (BOM + encoded) if has_bom else encoded


def scan_forbidden(data_root: Path) -> list[str]:
    hits = []
    targets = list((data_root / FLD_DIR_REL).glob("*.lua")) + [
        data_root / BOATMAN_DIR_REL / "south_boatman_head.lua",
        data_root / BOATMAN_DIR_REL / "north_boatman_head.lua",
    ]
    for p in sorted(targets):
        if not p.is_file():
            hits.append(f"MISSING: {p.relative_to(data_root).as_posix()}")
            continue
        txt = p.read_bytes().decode("utf-8-sig", errors="replace")
        for tok in FORBIDDEN_TOKENS:
            if tok.lower() in txt.lower():
                hits.append(f"{p.relative_to(data_root).as_posix()}: {tok}")
    return hits


def sync(data_root: Path, *, check_only: bool = False, spawn_source: Path | None = None) -> list[str]:
    changes: list[str] = []

    spawn_dst = data_root / SPAWN_DST_REL
    if spawn_source is not None:
        normalized = normalize_spawn_file(spawn_source.read_bytes())
        if not spawn_dst.is_file() or spawn_dst.read_bytes() != normalized:
            changes.append(SPAWN_DST_REL)
            if not check_only:
                spawn_dst.parent.mkdir(parents=True, exist_ok=True)
                spawn_dst.write_bytes(normalized)
    elif not spawn_dst.is_file():
        changes.append(f"MISSING:{SPAWN_DST_REL}")

    for rel, content in CLEAN_FILES.items():
        path = data_root / rel
        wanted = encode_bom_crlf(content)
        if not path.is_file() or path.read_bytes() != wanted:
            changes.append(rel)
            if not check_only:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(wanted)

    ml_path = data_root / MAPLIST_REL
    old_ml = ml_path.read_bytes()
    new_ml = strip_partner_off(old_ml)
    if new_ml != old_ml:
        changes.append(MAPLIST_REL)
        if not check_only:
            ml_path.write_bytes(new_ml)

    stt_path = data_root / SYSTIME_REL
    old_stt = stt_path.read_bytes()
    new_stt = normalize_systemtimetask(old_stt)
    if new_stt != old_stt:
        changes.append(SYSTIME_REL)
        if not check_only:
            stt_path.write_bytes(new_stt)

    return changes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, default=ROOT / "data")
    parser.add_argument("--spawn-source", type=Path, help="Đường dẫn file 渡船刷怪点.txt từ server dump")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        changes = sync(args.data_root, check_only=args.check, spawn_source=args.spawn_source)
    except (OSError, ValueError) as err:
        print(f"LỖI: {err}", file=sys.stderr)
        return 1
    forbidden = scan_forbidden(args.data_root)
    if args.check:
        if changes or forbidden:
            print(f"CHƯA SẠCH: thay đổi cần áp dụng={changes}, tham chiếu cấm={forbidden}")
            return 1
        print("OK: Phong Lăng Độ đã đủ tọa độ, sạch SHXT và chuẩn systemtimetask.txt")
        return 0
    print(f"Đã cập nhật {len(changes)} file: {changes}")
    if forbidden:
        print(f"CẢNH BÁO tham chiếu cấm còn lại: {forbidden}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
