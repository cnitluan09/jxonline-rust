//! End-to-end Lua VM tests for Killer boss quests (levels 20-90) and Sát thủ giản crafting.
use std::collections::HashMap;

use jx_data::DataRoot;

use crate::{
    item::ItemCatalog,
    lua_vm::{
        push_give_items, push_npc_info, run_script, run_script_multi, run_script_with_arg,
        LuaNpcInfo, NpcOp, ScriptPlayerView, ScriptTeamView,
    },
    player::{CharacterStats, PlayerTables},
};

const NIESHICHEN: &str = "script/task/tollgate/killer/nieshichen.lua";
const KILL_LEVEL: &str = "script/task/tollgate/killer/kill_level.lua";

fn make_player(tables: &PlayerTables, name: &str, level: i32) -> ScriptPlayerView {
    let mut stats = CharacterStats::new_wood(tables);
    stats.level = level;
    ScriptPlayerView {
        name: name.into(),
        team: ScriptTeamView::default(),
        world: 1,
        x: 0,
        y: 0,
        stats,
    }
}

fn task_val(p: &ScriptPlayerView, id: i32) -> i32 {
    p.stats.tasks.get(&id).copied().unwrap_or(0)
}

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn killer_quest_accept_and_complete_all_tiers_20_to_90() {
    let root = DataRoot::open("../../data/server").expect("cần data/server đã chuẩn bị");
    let tables = PlayerTables::load(&root);
    let worlds = HashMap::new();

    for (idx, tier) in (20..=90).step_by(10).enumerate() {
        let task_id = (idx * 20 + 1) as i32; // 1, 21, 41, ..., 141
        let series = (idx % 5) as i32;
        let mut p = make_player(&tables, "SatThu", tier);

        // Open main menu so `UWorld1082` and globals are initialized.
        run_script(&root, &tables, &worlds, NIESHICHEN, "main", &mut p).expect("main");
        // Choose level tier (checks level range and daily limit).
        let out_tier = run_script(
            &root,
            &tables,
            &worlds,
            NIESHICHEN,
            &format!("killer{tier}"),
            &mut p,
        )
        .expect("killer tier");
        assert!(out_tier.dialog.is_some(), "tier {tier} should list bosses");

        // Accept boss quest.
        run_script_with_arg(
            &root,
            &tables,
            &worlds,
            NIESHICHEN,
            "givetask",
            task_id as i64,
            &mut p,
        )
        .expect("givetask");
        assert_eq!(task_val(&p, 1082), task_id, "tier {tier} sets Task 1082");

        // Kill matching boss via kill_level.lua:OnDeath(npc_index).
        let npc_idx = 500 + idx as i32;
        let mut params = [0i32; 11];
        params[1] = task_id;
        let mut info = HashMap::new();
        info.insert(npc_idx, LuaNpcInfo { series, params });
        let _guard = push_npc_info(info);
        let out_kill = run_script_with_arg(
            &root,
            &tables,
            &worlds,
            KILL_LEVEL,
            "OnDeath",
            npc_idx as i64,
            &mut p,
        )
        .expect("OnDeath");

        assert_eq!(task_val(&p, 1082), 0, "tier {tier} clears Task 1082");
        assert_eq!(task_val(&p, 1217), 1, "tier {tier} increments Task 1217");
        assert_eq!(task_val(&p, 1193), 1, "tier {tier} increments daily count");
        assert!(
            out_kill
                .added_items
                .iter()
                .any(|it| it.genre == 6 && it.detail == 1 && it.particular == 399 && it.level == tier && it.series == series as u8),
            "tier {tier} must grant Sát thủ lệnh (6,1,399,{tier},{series},0), got {:?}",
            out_kill.added_items
        );
        assert!(
            out_kill.skill_states.iter().any(|&(sid, lv, frames)| sid == 541 && lv == 1 && frames == 54),
            "tier {tier} must apply AddSkillState(541, 1, 0, 54)"
        );
        let expected_drop = format!(r"\settings\droprate\boss\bosstask_lev{tier}.ini");
        assert!(
            out_kill
                .npc_ops
                .iter()
                .any(|op| matches!(op, NpcOp::DropRateItem { file, .. } if file == &expected_drop)),
            "tier {tier} must trigger droprate {expected_drop}, got {:?}",
            out_kill.npc_ops
        );
    }
}

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn killer_daily_limit_blocks_at_8_and_resets_next_day() {
    let root = DataRoot::open("../../data/server").expect("cần data/server đã chuẩn bị");
    let tables = PlayerTables::load(&root);
    let worlds = HashMap::new();
    let mut p = make_player(&tables, "DailyTest", 55);

    // First call sets today's date (1192) and count=0 (1193).
    run_script(&root, &tables, &worlds, NIESHICHEN, "main", &mut p).expect("main");
    let first = run_script(&root, &tables, &worlds, NIESHICHEN, "killer50", &mut p).expect("killer50");
    assert!(first.dialog.is_some());
    let today = task_val(&p, 1192);
    assert!(today > 0, "TSKID_KILLERDATE must be initialized");

    // Simulate reaching KILLER_MAXCOUNT (8) on today's date.
    p.stats.tasks.insert(1193, 8);
    run_script(&root, &tables, &worlds, NIESHICHEN, "main", &mut p).expect("main");
    let blocked = run_script(&root, &tables, &worlds, NIESHICHEN, "killer50", &mut p).expect("killer50 blocked");
    let msg = format!("{:?}", blocked.dialog);
    assert!(
        msg.contains("8") && msg.contains("ngày mai"),
        "expected daily limit message for 8, got {msg}"
    );

    // Move date to yesterday -> should reset count to 0 and allow accepting again.
    p.stats.tasks.insert(1192, today - 1);
    run_script(&root, &tables, &worlds, NIESHICHEN, "main", &mut p).expect("main");
    let reset = run_script(&root, &tables, &worlds, NIESHICHEN, "killer50", &mut p).expect("killer50 reset");
    assert_eq!(task_val(&p, 1192), today);
    assert_eq!(task_val(&p, 1193), 0);
    assert!(reset.dialog.is_some());
}

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn killer_party_completes_matching_members() {
    let root = DataRoot::open("../../data/server").expect("cần data/server đã chuẩn bị");
    let tables = PlayerTables::load(&root);
    let worlds = HashMap::new();

    let mut leader = make_player(&tables, "Leader", 60);
    leader.stats.tasks.insert(1082, 81);
    leader.team = ScriptTeamView {
        id: 1,
        is_leader: true,
        members: vec![10, 20],
    };

    let mut member = make_player(&tables, "Member", 62);
    member.stats.tasks.insert(1082, 81);
    member.team = ScriptTeamView {
        id: 1,
        is_leader: false,
        members: vec![10, 20],
    };

    let mut others = HashMap::new();
    others.insert(20, member);

    let mut params = [0i32; 11];
    params[1] = 81;
    let mut info = HashMap::new();
    info.insert(700, LuaNpcInfo { series: 3, params });
    let _guard = push_npc_info(info);

    let res = run_script_multi(
        &root,
        &tables,
        &worlds,
        KILL_LEVEL,
        "OnDeath",
        700,
        10,
        &mut leader,
        others,
    )
    .expect("party OnDeath");

    assert_eq!(task_val(&leader, 1082), 0);
    assert_eq!(task_val(&leader, 1193), 1);
    assert!(res.caller.added_items.iter().any(|it| it.particular == 399 && it.level == 60));

    let (mem_view, mem_out) = res.others.get(&20).expect("member outcome exists");
    assert_eq!(task_val(mem_view, 1082), 0);
    assert_eq!(task_val(mem_view, 1193), 1);
    assert!(
        mem_out
            .added_items
            .iter()
            .any(|it| it.genre == 6 && it.detail == 1 && it.particular == 399 && it.level == 60 && it.series == 3),
        "party member must receive Sát thủ lệnh (6,1,399,60,3,0)"
    );
}

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn killer_compose_five_tokens_into_one_scroll() {
    let root = DataRoot::open("../../data/server").expect("cần data/server đã chuẩn bị");
    let tables = PlayerTables::load(&root);
    let catalog = ItemCatalog::load(&root);
    let worlds = HashMap::new();

    let mut p = make_player(&tables, "Crafter", 90);
    let uids: Vec<u32> = (1..=5).collect();
    for &uid in &uids {
        let it = catalog
            .make_lua_item(6, 1, 399, 90, 2, uid) // 5 Thủy Sát thủ lệnh cấp 90
            .expect("Sát thủ lệnh exists in item catalog");
        p.stats.bag.push(it);
    }

    run_script(&root, &tables, &worlds, NIESHICHEN, "main", &mut p).expect("main");
    let _guard = push_give_items(uids);
    let out = run_script_with_arg(
        &root,
        &tables,
        &worlds,
        NIESHICHEN,
        "exchange_token",
        5,
        &mut p,
    )
    .expect("exchange_token");

    assert!(p.stats.bag.is_empty(), "all 5 tokens must be consumed");
    assert!(
        out.added_items
            .iter()
            .any(|it| it.genre == 6 && it.detail == 1 && it.particular == 400 && it.level == 90 && it.series == 2),
        "expected Sát thủ giản (6,1,400,90,2,0), got {:?}",
        out.added_items
    );
}

#[test]
fn set_get_npc_param_bounds_1_to_10_and_drop_rate_signature() {
    let dir = std::env::temp_dir().join(format!(
        "jx_npc_param_test_{}_{}",
        std::process::id(),
        std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .unwrap()
            .as_nanos()
    ));
    std::fs::create_dir_all(&dir).unwrap();
    std::fs::write(
        dir.join("npc_param.lua"),
        r#"
function main()
    SetNpcParam(42, 0, 999)
    SetNpcParam(42, 1, 101)
    SetNpcParam(42, 10, 202)
    SetNpcParam(42, 11, 303)
    SetTask(9100, GetNpcParam(42, 0))
    SetTask(9101, GetNpcParam(42, 1))
    SetTask(9110, GetNpcParam(42, 10))
    SetTask(9111, GetNpcParam(42, 11))
    ITEM_DropRateItem(42, 3, "\\settings\\droprate\\boss\\bosstask_lev20.ini", 1, 5, 2)
end
"#,
    )
    .unwrap();
    let root = DataRoot::open(&dir).expect("open temp DataRoot");
    let tables = PlayerTables::load(&root);
    let worlds = HashMap::new();
    let mut p = make_player(&tables, "ParamTester", 20);
    let _guard = push_npc_info(HashMap::new());
    let out = run_script(&root, &tables, &worlds, "npc_param.lua", "main", &mut p)
        .expect("run npc_param.lua");

    assert_eq!(task_val(&p, 9100), 0, "index 0 out of bounds (1..=10)");
    assert_eq!(task_val(&p, 9101), 101, "index 1 valid");
    assert_eq!(task_val(&p, 9110), 202, "index 10 valid");
    assert_eq!(task_val(&p, 9111), 0, "index 11 out of bounds (1..=10)");

    assert!(out.npc_ops.iter().any(|op| matches!(
        op,
        NpcOp::SetParam { npc_id: 42, idx: 1, val: 101 }
    )));
    assert!(out.npc_ops.iter().any(|op| matches!(
        op,
        NpcOp::SetParam { npc_id: 42, idx: 10, val: 202 }
    )));
    assert!(!out.npc_ops.iter().any(|op| matches!(
        op,
        NpcOp::SetParam { idx: 0 | 11, .. }
    )));
    assert!(out.npc_ops.iter().any(|op| matches!(
        op,
        NpcOp::DropRateItem {
            npc_index: 42,
            count: 3,
            file,
            ignore_lucky: true,
            level: 5,
            series: 2,
        } if file == r"\settings\droprate\boss\bosstask_lev20.ini"
    )));
    let _ = std::fs::remove_dir_all(&dir);
}
