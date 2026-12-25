use super::*;

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn scenario_pvp_pk_modes_500() {
    let Some(mut sc) = ScenarioWorld::from_server_data(53) else {
        return;
    };
    let mut report = ScenarioReport::new("PvP / PK hai người chơi (#500)");

    let _p1_hash = sc.spawn_player(PlayerCfg {
        faction: "天忍教",
        series: 3,
        camp: 1,
        pk_mode: 0, // Practice
        pk_value: 0,
        fight_state: 0, // Safe zone first
        x: 1000,
        y: 1000,
        life: 5_000,
        mana: 5_000,
        weapon_particular: Some(3),
        skills: vec![(361, 20)],
        ..PlayerCfg::new("p1", "Attacker")
    });
    let p2_hash = sc.spawn_player(PlayerCfg {
        faction: "少林派",
        series: 0,
        camp: 1, // Start same camp to verify same-color block in Slaughter mode too
        pk_mode: 0,
        pk_value: 0,
        fight_state: 0,
        x: 1040,
        y: 1000,
        life: 1_500,
        mana: 1_000,
        ..PlayerCfg::new("p2", "Defender")
    });

    // 1. Safe zone blocks PvP attack.
    let out_safe = sc.exec("p1", &format!("attack {p2_hash} 361"));
    let (p2_hp, ..) = sc.role_snapshot("p2");
    report.record(
        "PvP ở khu an toàn (fight_state=0)",
        "fail safe_zone, HP không đổi",
        format!("{}, p2_hp={p2_hp}", out_safe.trim()),
        out_safe.contains("fail safe_zone") && p2_hp == 1_500,
        out_safe,
    );

    // 2. Fight zone, both in Practice mode (pk_mode=0) -> blocked.
    sc.with_role_mut("p1", |r| {
        r.stats.fight_state = 1;
        r.last_attack_at = None;
    });
    sc.with_role_mut("p2", |r| {
        r.stats.fight_state = 1;
        r.stats.apply_skill_state(150, 1, 1800);
    });
    let out_practice = sc.exec("p1", &format!("attack {p2_hash} 361"));
    let (p2_hp, ..) = sc.role_snapshot("p2");
    report.record(
        "PvP Luyện công (pk_mode=0)",
        "fail pk_blocked, HP không đổi",
        format!("{}, p2_hp={p2_hp}", out_practice.trim()),
        out_practice.contains("fail pk_blocked") && p2_hp == 1_500,
        out_practice,
    );

    // 3. Switch p1 to Slaughter mode (pk 2) via real protocol command.
    let out_pk = sc.exec("p1", "pk 2");
    let (_, _, p1_pk_mode, ..) = sc.role_snapshot("p1");
    report.record(
        "Chuyển trạng thái Đồ sát (pk 2)",
        "pk_mode=2",
        format!("pk_mode={p1_pk_mode}"),
        p1_pk_mode == 2,
        out_pk,
    );

    // 4. Same camp (camp=1 vs camp=1) is still blocked even in Slaughter mode.
    sc.with_role_mut("p1", |r| {
        r.last_attack_at = None;
    });
    let out_same_camp = sc.exec("p1", &format!("attack {p2_hash} 361"));
    let (p2_hp, ..) = sc.role_snapshot("p2");
    report.record(
        "PvP cùng màu (camp=1 vs camp=1) ở Đồ sát",
        "fail pk_blocked, HP không đổi",
        format!("{}, p2_hp={p2_hp}", out_same_camp.trim()),
        out_same_camp.contains("fail pk_blocked") && p2_hp == 1_500,
        out_same_camp,
    );

    // 5. Switch p2 to opposing camp (camp=2) -> attack succeeds and deals PvP damage.
    sc.with_role_mut("p2", |r| {
        r.stats.camp = 2;
        r.stats.cur_camp = 2;
    });
    sc.with_role_mut("p1", |r| {
        r.last_attack_at = None;
    });
    let hp_before = sc.role_snapshot("p2").0;
    let out_hit = sc.exec("p1", &format!("attack {p2_hash} 361"));
    sc.tick(20);
    let hp_after = sc.role_snapshot("p2").0;
    let hit_ok = !out_hit.contains("fail ") && hp_after < hp_before;
    report.record(
        "Đánh PvP khác phe ở chế độ Đồ sát",
        "gây sát thương, p2 mất HP",
        format!("hp {hp_before}->{hp_after}"),
        hit_ok,
        out_hit,
    );

    // 6. Lethal blow kills defender, clears active skill_states, and increments killer PKValue.
    let pk_before = sc.role_snapshot("p1").3;
    sc.with_role_mut("p1", |r| {
        r.last_attack_at = None;
    });
    sc.with_role_mut("p2", |r| {
        r.stats.life = 1;
    });
    let out_kill = sc.exec("p1", &format!("attack {p2_hash} 361"));
    sc.tick(20);
    let (p2_dead_hp, _, _, _, p2_states) = sc.role_snapshot("p2");
    let pk_after = sc.role_snapshot("p1").3;
    let kill_ok = p2_dead_hp == 0 && p2_states == 0 && pk_after > pk_before;
    report.record(
        "Hạ gục người chơi (PK)",
        "p2 HP=0, skill_states=0, PKValue tăng",
        format!("p2_hp={p2_dead_hp}, states={p2_states}, pk_value {pk_before}->{pk_after}"),
        kill_ok,
        out_kill,
    );

    report.assert_all_passed();
}

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn scenario_set_punish_and_forbid_pk_525() {
    let Some(mut sc) = ScenarioWorld::from_server_data(53) else {
        return;
    };
    let mut report = ScenarioReport::new("SetPunish và ForbidChangePK trong chiến trường (#525)");

    let _p1_hash = sc.spawn_player(PlayerCfg {
        faction: "天忍教",
        series: 3,
        camp: 1,
        pk_mode: 2,
        pk_value: 0,
        fight_state: 1,
        x: 1000,
        y: 1000,
        life: 5_000,
        mana: 5_000,
        weapon_particular: Some(3),
        skills: vec![(361, 20)],
        ..PlayerCfg::new("p1", "Attacker")
    });
    let p2_hash = sc.spawn_player(PlayerCfg {
        faction: "少林派",
        series: 0,
        camp: 2,
        pk_mode: 1,
        pk_value: 0,
        fight_state: 1,
        x: 1040,
        y: 1000,
        life: 1,
        mana: 1_000,
        ..PlayerCfg::new("p2", "Defender")
    });

    // 1. ForbidChangePK blocks client PK mode switch.
    sc.with_role_mut("p2", |r| {
        r.stats.forbid_change_pk = true;
        r.stats.death_punish = false;
        r.stats.exp = 10_000;
        r.stats.next_exp = 100_000;
        r.stats.cash = 50_000;
    });
    let out_forbid = sc.exec("p2", "pk 0");
    let mode_after_forbid = sc.role_snapshot("p2").2;
    report.record(
        "ForbidChangePK(1) chặn đổi PK",
        "fail pk_forbidden, pk_mode giữ nguyên 1",
        format!("{}, pk_mode={mode_after_forbid}", out_forbid.trim()),
        out_forbid.contains("fail pk_forbidden") && mode_after_forbid == 1,
        out_forbid,
    );

    // 2. SetPunish(0): PvP death loses 0 EXP, 0 cash, 0 ground drops.
    let out_kill_np = sc.exec("p1", &format!("attack {p2_hash} 361"));
    sc.tick(20);
    let (hp_np, exp_np, cash_np) = {
        let accounts = sc.world.accounts.lock().unwrap();
        let r = accounts.get("p2").unwrap().role.as_ref().unwrap();
        (r.stats.life, r.stats.exp, r.stats.cash)
    };
    let ground_np = sc.world.ground_items.lock().unwrap().len();
    report.record(
        "Chết PvP khi SetPunish(0)",
        "HP=0, EXP=10000, cash=50000, ground=0",
        format!("HP={hp_np}, EXP={exp_np}, cash={cash_np}, ground={ground_np}"),
        hp_np == 0 && exp_np == 10_000 && cash_np == 50_000 && ground_np == 0,
        out_kill_np,
    );

    // 3. Clear ForbidChangePK and re-enable SetPunish(1).
    sc.with_role_mut("p1", |r| {
        r.last_attack_at = None;
    });
    sc.with_role_mut("p2", |r| {
        r.stats.forbid_change_pk = false;
        r.stats.death_punish = true;
        r.stats.life = 1;
        r.stats.exp = 10_000;
        r.stats.next_exp = 100_000;
        r.stats.cash = 50_000;
    });
    let out_allow = sc.exec("p2", "pk 2");
    let mode_after_allow = sc.role_snapshot("p2").2;
    report.record(
        "ForbidChangePK(0) cho phép đổi PK",
        "pk_mode=2",
        format!("pk_mode={mode_after_allow}"),
        mode_after_allow == 2,
        out_allow,
    );

    // 4. SetPunish(1): PvP death applies normal penalty (cash or EXP reduced).
    let out_kill_p = sc.exec("p1", &format!("attack {p2_hash} 361"));
    sc.tick(20);
    let (hp_p, exp_p, cash_p) = {
        let accounts = sc.world.accounts.lock().unwrap();
        let r = accounts.get("p2").unwrap().role.as_ref().unwrap();
        (r.stats.life, r.stats.exp, r.stats.cash)
    };
    let penalized = hp_p == 0 && (exp_p < 10_000 || cash_p < 50_000);
    report.record(
        "Chết PvP khi SetPunish(1)",
        "HP=0 và bị phạt EXP/tiền",
        format!("HP={hp_p}, EXP={exp_p}, cash={cash_p}"),
        penalized,
        out_kill_p,
    );

    report.assert_all_passed();
}

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn scenario_tong_kim_classic_map44_528() {
    let Some(mut sc) = ScenarioWorld::from_server_data(44) else {
        return;
    };
    let mut report = ScenarioReport::new("Tống Kim cổ điển trọn vòng trên map 44 (#528)");

    // 1. Verify mission table strips inline "--" comment on Mission 1.
    let m1_script = {
        let mut root = sc.world.root.lock().unwrap();
        let mgr = crate::mission::MissionManager::load(&mut root);
        mgr.mission_scripts.get(&1).cloned()
    };
    let m1_expected = r"\script\missions\宋金战场pk战\宋金战场pk大战.lua";
    report.record(
        "Mission 1 trỏ đúng script Tống Kim cổ điển",
        m1_expected,
        format!("{m1_script:?}"),
        m1_script.as_deref() == Some(m1_expected),
        m1_script.clone().unwrap_or_default(),
    );

    // 2. Spawn Song player (lv 50, cash 5000) and Jin attacker.
    let song_hash = sc.spawn_player(PlayerCfg {
        faction: "少林派",
        series: 0,
        camp: 1,
        pk_mode: 1,
        pk_value: 0,
        fight_state: 0,
        x: 886 * 32,
        y: 4499 * 32,
        life: 1,
        mana: 1_000,
        ..PlayerCfg::new("song1", "SongHero")
    });
    let _jin_hash = sc.spawn_player(PlayerCfg {
        faction: "天忍教",
        series: 3,
        camp: 2,
        pk_mode: 2,
        pk_value: 0,
        fight_state: 1,
        x: 886 * 32 + 40,
        y: 4499 * 32,
        life: 5_000,
        mana: 5_000,
        weapon_particular: Some(3),
        skills: vec![(361, 20)],
        ..PlayerCfg::new("jin1", "JinAttacker")
    });
    sc.with_role_mut("song1", |r| {
        r.stats.level = 50;
        r.stats.cash = 5_000;
        r.stats.exp = 10_000;
        r.stats.next_exp = 100_000;
    });

    // Helper to execute a named Lua function from a real Tống Kim script file.
    let exec_tk = |sc: &mut ScenarioWorld, acct: &str, script: &str, func: &str| {
        let now = sc.world.frames.load(Ordering::Relaxed);
        let outcome = {
            let (mut pv, snap) = {
                let accounts = sc.world.accounts.lock().unwrap();
                let role = accounts.get(acct).unwrap().role.as_ref().unwrap();
                let pv = crate::lua_vm::ScriptPlayerView {
                    name: role.name.clone(),
                    team: Default::default(),
                    world: role.world,
                    x: role.x,
                    y: role.y,
                    stats: role.stats.clone(),
                };
                let snap = crate::listen::commands::build_lua_world_snapshot(&sc.world, acct);
                (pv, snap)
            };
            let out = {
                let _g = crate::lua_vm::push_world_snapshot(snap);
                let root = sc.world.root.lock().unwrap();
                crate::lua_vm::run_script_with_arg(
                    &root,
                    &sc.world.player_tables,
                    &sc.world.loaded_worlds,
                    script,
                    func,
                    0,
                    &mut pv,
                )
            }
            .unwrap_or_else(|e| panic!("Lua error in {script}::{func}: {e}"));
            let mut accounts = sc.world.accounts.lock().unwrap();
            let role = accounts.get_mut(acct).unwrap().role.as_mut().unwrap();
            role.stats = pv.stats;
            role.world = pv.world;
            role.x = pv.x;
            role.y = pv.y;
            out
        };
        crate::listen::commands::apply_mission_and_npc_ops_depth(&sc.world, acct, &outcome, now, 0);
        outcome
    };

    // 3. InitMission(): opens state=1, starts timer 4, hides both generals.
    {
        sc.world.missions.lock().unwrap().open(44, 1);
    }
    let init_out = exec_tk(&mut sc, "song1", m1_expected, "InitMission");
    let (ms_state_init, has_t4, hide_cnt) = {
        let mgr = sc.world.missions.lock().unwrap();
        let m = mgr.get(44, 1).unwrap();
        let hides = init_out
            .npc_ops
            .iter()
            .filter(|op| matches!(op, crate::lua_vm::NpcOp::Hide { .. }))
            .count();
        (m.get_value(1), m.rest_time(4) > 0, hides)
    };
    report.record(
        "InitMission() mở báo danh và ẩn tướng",
        "MS_STATE=1, timer4>0, hide_ops=2",
        format!("MS_STATE={ms_state_init}, timer4={has_t4}, hide_ops={hide_cnt}"),
        ms_state_init == 1 && has_t4 && hide_cnt == 2,
        format!("{:?}", init_out.npc_ops),
    );

    // 4. Sign up via real 宋金战场宋方主管npc.lua -> Yes().
    let song_npc = r"\script\missions\宋金战场pk战\宋金战场宋方主管npc.lua";
    let _yes_out = exec_tk(&mut sc, "song1", song_npc, "Yes");
    let (cash_after, punish_flag, forbid_pk, allow_team, m_count, death_script) = {
        let accounts = sc.world.accounts.lock().unwrap();
        let r = accounts.get("song1").unwrap().role.as_ref().unwrap();
        let mgr = sc.world.missions.lock().unwrap();
        let cnt = mgr.get(44, 1).map(|m| m.count_members(1)).unwrap_or(0);
        (
            r.stats.cash,
            r.stats.death_punish,
            r.stats.forbid_change_pk,
            r.stats.allow_create_team,
            cnt,
            r.stats.death_script.clone(),
        )
    };
    let join_ok = cash_after == 2_000
        && !punish_flag
        && forbid_pk
        && !allow_team
        && m_count == 1
        && !death_script.is_empty();
    report.record(
        "Báo danh phe Tống (Yes)",
        "cash=2000, punish=false, forbid_pk=true, team=false, count=1",
        format!(
            "cash={cash_after}, punish={punish_flag}, forbid_pk={forbid_pk}, team={allow_team}, count={m_count}, ds={death_script}"
        ),
        join_ok,
        death_script,
    );

    // 5. RunMission(): MS_STATE=2, starts timer 5, puts song1 into fight_state=1.
    let _run_out = exec_tk(&mut sc, "song1", m1_expected, "RunMission");
    let (ms_state_run, has_t5, fs_run) = {
        let mgr = sc.world.missions.lock().unwrap();
        let m = mgr.get(44, 1).unwrap();
        let accounts = sc.world.accounts.lock().unwrap();
        let fs = accounts.get("song1").unwrap().role.as_ref().unwrap().stats.fight_state;
        (m.get_value(1), m.rest_time(5) > 0, fs)
    };
    report.record(
        "RunMission() bắt đầu giao chiến",
        "MS_STATE=2, timer5>0, fight_state=1",
        format!("MS_STATE={ms_state_run}, timer5={has_t5}, fight_state={fs_run}"),
        ms_state_run == 2 && has_t5 && fs_run == 1,
        String::new(),
    );

    // 6. Verify SJ_JoinS() moved song1 to Song camp (31168, 133472), then test PvP death with SetPunish(0).
    let (sw, sx, sy) = {
        let accounts = sc.world.accounts.lock().unwrap();
        let r = accounts.get("song1").unwrap().role.as_ref().unwrap();
        (r.world, r.x, r.y)
    };
    assert_eq!((sw, sx, sy), (44, 31168, 133472));
    sc.with_role_mut("song1", |r| {
        r.x = 1000;
        r.y = 1000;
        r.stats.life = 1;
        r.stats.fight_state = 1;
    });
    sc.with_role_mut("jin1", |r| {
        r.world = sw;
        r.x = 1040;
        r.y = 1000;
    });
    let out_kill = sc.exec("jin1", &format!("attack {song_hash} 361"));
    sc.tick(20);
    let (hp_d, exp_d, cash_d) = {
        let accounts = sc.world.accounts.lock().unwrap();
        let r = accounts.get("song1").unwrap().role.as_ref().unwrap();
        (r.stats.life, r.stats.exp, r.stats.cash)
    };
    let ground_d = sc.world.ground_items.lock().unwrap().len();
    report.record(
        "Chết trong trận Tống Kim không bị phạt",
        "HP=0, EXP=10000, cash=2000, ground=0",
        format!("HP={hp_d}, EXP={exp_d}, cash={cash_d}, ground={ground_d}"),
        hp_d == 0 && exp_d == 10_000 && cash_d == 2_000 && ground_d == 0,
        out_kill,
    );

    // 7. EndMission() / GameOver(): resets MS_STATE=0, restores SetPunish(1), SetCreateTeam(1), fight_state=0, death_script="".
    let _end_out = exec_tk(&mut sc, "song1", m1_expected, "EndMission");
    let (ms_state_end, punish_end, team_end, fs_end, ds_end) = {
        let mgr = sc.world.missions.lock().unwrap();
        let st = mgr.get(44, 1).map(|m| m.get_value(1)).unwrap_or(-1);
        let accounts = sc.world.accounts.lock().unwrap();
        let r = accounts.get("song1").unwrap().role.as_ref().unwrap();
        (
            st,
            r.stats.death_punish,
            r.stats.allow_create_team,
            r.stats.fight_state,
            r.stats.death_script.clone(),
        )
    };
    report.record(
        "EndMission() / GameOver() dọn trạng thái",
        "MS_STATE=0, punish=true, team=true, fight_state=0, ds=''",
        format!(
            "MS_STATE={ms_state_end}, punish={punish_end}, team={team_end}, fight_state={fs_end}, ds='{ds_end}'"
        ),
        ms_state_end == 0 && punish_end && team_end && fs_end == 0 && ds_end.is_empty(),
        String::new(),
    );

    report.assert_all_passed();
}

