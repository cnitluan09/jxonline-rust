//! Unit tests for #368: mission `SubWorld`, 3-arg player ops, read-after-write,
//! `JoinMission`, `GetMSIdxGroup`, and `OnLeave` hook delivery.
use std::collections::HashMap;

use jx_data::DataRoot;

use crate::{
    lua_vm::{
        push_world_snapshot, run_script, LuaWorldSnapshot, MissionOp, ScriptPlayerView,
        ScriptTeamView,
    },
    player::{CharacterStats, PlayerTables},
};

fn run_inline(
    code: &str,
    world_id: i32,
    loaded_worlds: &HashMap<i32, (i32, i32)>,
    snap: LuaWorldSnapshot,
) -> (ScriptPlayerView, crate::lua_vm::ScriptOutcome) {
    let dir = std::env::temp_dir().join(format!(
        "jx_mission_lua_test_{}_{}",
        std::process::id(),
        std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .unwrap()
            .as_nanos()
    ));
    std::fs::create_dir_all(&dir).unwrap();
    let script_path = dir.join("test.lua");
    std::fs::write(&script_path, code).unwrap();

    let root = DataRoot::open(&dir).expect("open temp DataRoot");
    let tables = PlayerTables::load(&root);
    let mut player = ScriptPlayerView {
        name: "Caller".into(),
        team: ScriptTeamView::default(),
        world: world_id,
        x: 0,
        y: 0,
        stats: CharacterStats::new_wood(&tables),
    };
    let _guard = push_world_snapshot(snap);
    let out = run_script(&root, &tables, loaded_worlds, "test.lua", "main", &mut player)
        .expect("run inline mission lua");
    let _ = std::fs::remove_dir_all(&dir);
    (player, out)
}

#[test]
fn subworld_selects_mission_map_and_reads_back_written_values() {
    let mut loaded = HashMap::new();
    loaded.insert(1, (0, 0));
    loaded.insert(464, (0, 0));

    let code = r#"
function main()
    SubWorld = SubWorldID2Idx(464)
    OpenMission(22)
    SetMissionV(1, 77, 22)
    SetMissionS(1, "TeamAlpha", 22)
    SetTask(9001, GetMissionV(1, 22))
    SetTask(9002, (GetMissionS(1, 22) == "TeamAlpha") and 1 or 0)
end
"#;
    let (p, out) = run_inline(code, 1, &loaded, LuaWorldSnapshot::default());
    assert_eq!(p.stats.tasks.get(&9001).copied(), Some(77));
    assert_eq!(p.stats.tasks.get(&9002).copied(), Some(1));
    assert!(out
        .mission_ops
        .iter()
        .any(|op| matches!(op, MissionOp::Open { world_id: 464, mission_id: 22 })));
    assert!(out.mission_ops.iter().any(|op| matches!(
        op,
        MissionOp::SetV { world_id: 464, mission_id: 22, idx: 1, val: 77 }
    )));
    assert!(out.mission_ops.iter().any(|op| matches!(
        op,
        MissionOp::SetS { world_id: 464, mission_id: 22, idx: 1, val } if val == "TeamAlpha"
    )));
}

#[test]
fn three_arg_add_del_msg_and_get_ms_idx_group() {
    let mut loaded = HashMap::new();
    loaded.insert(464, (0, 0));

    let code = r#"
function main()
    SubWorld = 464
    OpenMission(22)
    AddMSPlayer(22, 42, 2)
    SetTask(9010, GetMSPlayerCount(22, 2))
    local idx = PIdx2MSDIdx(22, 42)
    SetTask(9011, idx)
    SetTask(9012, GetMSIdxGroup(22, idx))
    Msg2MSPlayer(22, "hello42", 42)
    DelMSPlayer(22, 42, 2)
    SetTask(9013, GetMSPlayerCount(22, 2))
    JoinMission(22, 1)
end
"#;
    let (p, out) = run_inline(code, 1, &loaded, LuaWorldSnapshot::default());
    assert_eq!(p.stats.tasks.get(&9010).copied(), Some(1), "count after AddMSPlayer");
    assert_eq!(p.stats.tasks.get(&9011).copied(), Some(1), "MSDIdx of player 42");
    assert_eq!(p.stats.tasks.get(&9012).copied(), Some(2), "group via GetMSIdxGroup");
    assert_eq!(p.stats.tasks.get(&9013).copied(), Some(0), "count after DelMSPlayer");

    assert!(out.mission_ops.iter().any(|op| matches!(
        op,
        MissionOp::AddPlayer { world_id: 464, mission_id: 22, player_id: 42, group: 2 }
    )));
    assert!(out.mission_ops.iter().any(|op| matches!(
        op,
        MissionOp::MsgPlayer { world_id: 464, mission_id: 22, player_id: 42, msg } if msg == "hello42"
    )));
    assert!(out.mission_ops.iter().any(|op| matches!(
        op,
        MissionOp::DelPlayer { world_id: 464, mission_id: 22, player_id: 42, group: 2 }
    )));
    assert!(out.mission_ops.iter().any(|op| matches!(
        op,
        MissionOp::Join { world_id: 464, mission_id: 22, player_id: _, group: 1 }
    )));
}
