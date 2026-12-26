//! Kiểm tra manifest dữ liệu Côn Lôn (#560): 18 map, vùng, NPC/obj, trap 2 chiều và giữ đóng 133/134.

use std::collections::HashMap;
use std::path::Path;

use jx_data::DataRoot;

use crate::quest_guide::parse_newworld_target;
use crate::region::load_map;
use crate::world::{load_worlds, WorldState};

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn kunlun_manifest_maps_producers_and_two_way_traps() {
    let root =
        DataRoot::open(Path::new(env!("CARGO_MANIFEST_DIR")).join("../../data/server")).unwrap();
    let manifest: serde_json::Value =
        serde_json::from_str(include_str!("../../../scripts/kunlun_data_manifest.json")).unwrap();
    let worlds = load_worlds(&root);

    for excluded in [133, 134] {
        assert!(
            !worlds.iter().any(|w| w.id == excluded),
            "map {excluded} (phòng đệ tử Côn Lôn) ngoài phạm vi, không được mở"
        );
    }

    let mut maps = HashMap::new();
    for (id, folder) in manifest["maps"].as_object().unwrap() {
        let id: i32 = id.parse().unwrap();
        let slots: Vec<_> = worlds.iter().filter(|w| w.id == id).collect();
        assert_eq!(slots.len(), 1, "WorldSet map {id} phải đăng ký đúng 1 lần");
        assert_eq!(slots[0].folder.replace('\\', "/"), folder.as_str().unwrap());
        assert!(
            matches!(slots[0].state, WorldState::Loaded { .. }),
            "map {id}: {:?}",
            slots[0].state
        );
        let map = load_map(&root, slots[0]).unwrap();
        assert!(!map.real_regions.is_empty(), "map {id}: thiếu vùng thực");
        maps.insert(id, map);
    }

    let mut targets = HashMap::new();
    for path in manifest["scripts"].as_array().unwrap() {
        let path = path.as_str().unwrap();
        assert!(root.exists(path), "thiếu {path}");
        if path.contains("/trap/") {
            let text = root.read_text(path).unwrap();
            if let Some(target) = parse_newworld_target(&text) {
                let vpath = format!("\\{}", path.replace('/', "\\"));
                targets.insert(jx_pak::file_name_to_id(&jx_data::encode_gbk(&vpath)), target);
            }
        }
    }

    for (a, b) in [
        (122, 125),
        (125, 126),
        (126, 127),
        (127, 128),
        (128, 129),
        (129, 130),
        (140, 141),
        (140, 145),
        (131, 132),
        (131, 135),
        (131, 136),
        (131, 137),
        (131, 138),
        (131, 139),
    ] {
        for (from, to) in [(a, b), (b, a)] {
            assert!(
                maps[&from].traps.values().any(|tid| targets.get(tid) == Some(&to)),
                "thiếu trap đặt trên map {from} tới {to}"
            );
        }
    }

    // Map 228 (Hậu sơn Côn Lôn): vào qua NPC ở 131, ra qua trap离开 -> 131.
    assert!(
        maps[&228].traps.values().any(|tid| targets.get(tid) == Some(&131)),
        "map 228 thiếu trap rời về 131"
    );
    for npc_script in [
        "script/西北北区/昆仑派/昆仑派/npc/路人_邵玉飞.lua",
        "script/西北北区/昆仑派/昆仑派/npc/路人_鱼素真.lua",
    ] {
        let text = root.read_text(npc_script).unwrap();
        assert!(text.contains("NewWorld(228"), "{npc_script} không gọi NewWorld(228)");
    }

    // Kiểm tra các producer NPC / obj nhiệm vụ Côn Lôn.
    for (id, suffix) in [
        (122, "路人_kll60_老者.lua"),
        (125, "战斗_kll60_中原山贼首领.lua"),
        (126, "战斗_kll60_西南山贼首领.lua"),
        (127, "战斗_kll60_江南山贼首领.lua"),
        (128, "战斗_kll60_西北山贼首领.lua"),
        (129, "战斗_kll60_山贼首领.lua"),
        (130, "捡拾_kll60_宝箱.lua"),
        (140, "战斗_kll10_动物.lua"),
        (141, "战斗_kll20_土匪.lua"),
        (145, "战斗_kll30_雪豹.lua"),
        (228, "战斗_邵玉飞.lua"),
        (228, "战斗_鱼素真.lua"),
    ] {
        let map = &maps[&id];
        let matches: Vec<_> = map
            .npcs
            .iter()
            .map(|n| (&n.script, n.x, n.y))
            .chain(map.objs.iter().map(|o| (&o.script, o.x, o.y)))
            .filter(|(s, _, _)| s.ends_with(suffix))
            .collect();
        assert!(!matches.is_empty(), "map {id} thiếu {suffix}");
        for (script, x, y) in matches {
            assert!(root.exists(script), "map {id}: thiếu script {script}");
            assert!(
                map.real_regions
                    .contains(&(x.div_euclid(512), y.div_euclid(1024))),
                "map {id}: {suffix} không nằm trong vùng đã nạp"
            );
        }
    }
}
