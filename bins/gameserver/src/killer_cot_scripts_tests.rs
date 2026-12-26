//! Verify SHXT-scoped killer & Challenge of Time Lua scripts have no post-SHXT hooks
//! and load cleanly on the repository Lua VM.
use std::collections::HashMap;

use jx_data::DataRoot;

use crate::{
    lua_vm::{run_script, ScriptPlayerView},
    player::{CharacterStats, PlayerTables},
};

const SHXT_SCRIPTS: &[&str] = &[
    "script/task/tollgate/killer/nieshichen.lua",
    "script/task/tollgate/killer/kill_level.lua",
    "script/task/tollgate/killer/lib_killlevel.lua",
    "script/missions/challengeoftime/include.lua",
    "script/missions/challengeoftime/mission_match.lua",
    "script/missions/challengeoftime/npc/dragonboat_main.lua",
    "script/missions/challengeoftime/npc.lua",
    "script/missions/challengeoftime/npc_death.lua",
    "script/missions/challengeoftime/timer_match.lua",
    "script/missions/challengeoftime/timer_board.lua",
    "script/missions/challengeoftime/timer_close.lua",
    "script/missions/challengeoftime/player_death.lua",
];

const FORBIDDEN_ACTIVE_PATTERNS: &[&str] = &[
    "pgaming",
    "phanthuonghoatdong",
    "birthday_jieri",
    "change_destiny",
    "G_ACTIVITY",
    "tbLog",
    "storm_addpoint",
    "storm_valid_game",
    "BigBoss:",
    "greatnight_huang_event",
    "Chuangguan_checkdoubleexp",
    "activitysys",
    "mibao_head",
    "shashou_mibao",
    "chuangguang30",
    "CHUANGGUAN30_",
    "rank_perday",
    "VARV_XIAONIESHICHEN_BATCH",
    "VARV_BATCH_MODEL",
    "SoLuongBossSatThuTrongNgay",
    "SoNguoiThapNhatThamGiaVuotAi",
    "SoLanVuotAiTrongNgay",
    "NPCNhipThiTran",
    "tbCOT_Party",
    "Ladder_NewLadder",
    "Ladder_GetLadderInfo",
];

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn shxt_killer_and_cot_scripts_have_no_post_shxt_hooks_and_compile() {
    let root = DataRoot::open("../../data/server").expect("cần data/server đã chuẩn bị");
    let tables = PlayerTables::load(&root);
    let loaded_worlds = HashMap::new();
    let mut player = ScriptPlayerView {
        name: "Test".into(),
        team: Default::default(),
        world: 1,
        x: 0,
        y: 0,
        stats: CharacterStats::new_wood(&tables),
    };

    for &script in SHXT_SCRIPTS {
        let text = root.read_text(script).unwrap_or_else(|e| panic!("read {script}: {e}"));
        for (line_no, line) in text.lines().enumerate() {
            let trimmed = line.trim_start();
            if trimmed.starts_with("--") {
                continue;
            }
            for pat in FORBIDDEN_ACTIVE_PATTERNS {
                assert!(
                    !line.contains(pat),
                    "{script}:{}: forbidden post-SHXT token `{pat}` in `{trimmed}`",
                    line_no + 1
                );
            }
        }
        run_script(
            &root,
            &tables,
            &loaded_worlds,
            script,
            "__syntax_check_noop__",
            &mut player,
        )
        .unwrap_or_else(|e| panic!("Lua VM failed to load {script}: {e}"));
    }

    assert_eq!(
        crate::lua_vm::cached_global_number(
            "script/task/tollgate/killer/nieshichen.lua",
            "KILLER_MAXCOUNT",
        ),
        Some(8.0),
        "KILLER_MAXCOUNT phải là 8 trong nieshichen.lua"
    );
    assert_eq!(
        crate::lua_vm::cached_global_number(
            "script/missions/challengeoftime/npc/dragonboat_main.lua",
            "COT_MIN_TEAM_SIZE",
        ),
        Some(4.0),
        "COT_MIN_TEAM_SIZE phải là 4 trong dragonboat_main.lua"
    );
    assert_eq!(
        crate::lua_vm::cached_global_number(
            "script/missions/challengeoftime/npc/dragonboat_main.lua",
            "COT_DAILY_LIMIT",
        ),
        Some(2.0),
        "COT_DAILY_LIMIT phải là 2 trong dragonboat_main.lua"
    );
    assert_eq!(
        crate::lua_vm::cached_global_number(
            "script/missions/challengeoftime/include.lua",
            "TIME_SIGNUP",
        ),
        Some(5.0),
        "TIME_SIGNUP phải là 5 trong include.lua"
    );
}
