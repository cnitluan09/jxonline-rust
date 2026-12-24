//! Kiểm tra dữ liệu map Thiếu Lâm; không thay đổi luật nhiệm vụ/core.
use jx_data::DataRoot;
use crate::region::load_map;
use crate::world::{load_worlds, WorldState};

#[test]
#[cfg_attr(no_server_data, ignore = "cần data/server")]
fn shaolin_manifest_maps_load_with_real_regions() {
    let root = DataRoot::open(std::path::Path::new(env!("CARGO_MANIFEST_DIR")).join("../../data/server"))
        .expect("data/server đã khai báo nhưng không mở được");
    let worlds = load_worlds(&root);
    for id in [2, 3, 4, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114] {
        let slots: Vec<_> = worlds.iter().filter(|w| w.id == id).collect();
        assert_eq!(slots.len(), 1, "map {id}: WorldSet phải có đúng một mục");
        assert!(matches!(slots[0].state, WorldState::Loaded { .. }), "map {id}: {:?}", slots[0].state);
        let map = load_map(&root, slots[0]).expect("map đã khai báo nhưng không nạp được");
        assert!(!map.real_regions.is_empty(), "map {id}: không có vùng thực");
        if id == 4 {
            assert!(map.npcs.iter().any(|npc| npc.script.contains("战斗_sll30_盗经人01")), "map 4: thiếu NPC trộm kinh");
        }
    }
}
