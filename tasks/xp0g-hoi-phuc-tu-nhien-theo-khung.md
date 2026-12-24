---
status: open
type: task
priority: 2
parent: mxyx
deps: []
owner:
---

# [Chỉ số] Hồi phục tự nhiên và thể lực theo trạng thái

## Bối cảnh

`tick_update` và `tick_regen` trong `bins/gameserver/src/player.rs` cùng được gọi mỗi 10 frame ở `listen/mod.rs`. tick_update hồi stamina +1/+2 và ngồi hồi 0.3% HP/MP (min 1); tick_regen hồi thêm 1 HP/MP và bonus, chặn HP trong 54 frame sau chiến đấu. Các phần có thể cộng cùng một nhịp, cần đối chiếu với bản gốc trước khi giữ/bỏ.

Không trộn hồi tự nhiên với potion, lifereplenish_v từ skill (g1p9/PR #132) hoặc lịch aura (0fcr/PR #210).

## Việc cần làm

1. RE trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra: `KNpc::ProcessState` (0x0809f6f0), `DoSit` (0x08096cc0), `DoWalk` (0x08096f40), `DoRun` (0x08097060) và caller lịch world. ProcessState cần giải biên dịch; `re/dump/src/KNpc_combat.c` chỉ là đầu mối các trạng thái liên quan. Ghi `RE.md` chu kỳ/pha, công thức từng tài nguyên, trạng thái chết/đứng/đi/chạy/ngồi, chiến đấu và điều kiện thể lực.
2. Đối chiếu dữ liệu client và các thuộc tính hồi trên trang bị đang được EquipBonuses nạp; không gán lại biểu thức Lua trong Rust. Xác minh có/không khoản hồi nền 1, hiệu ứng ngồi, cách chia/làm tròn, mất thể lực khi chạy và hệ số trang bị theo trạng thái. Không suy từ comment cũ rằng mọi khoản đều chính xác.
3. Tách hoặc hợp nhất các hàm tick để mỗi khoản gốc chỉ áp dụng một lần ở đúng nhịp. Đồng bộ HP/MP/stamina, stat_dirty và giới hạn max; không hồi người chết hay làm hồi sinh qua cộng số. Phân biệt cờ fight_state với khoảng thời gian sau đòn đánh last_combat_tick: kiểm tra riêng từng điều kiện trong bản gốc, không coi chúng là một trạng thái. Nếu gốc không có chốt 54 frame, chỉ bỏ nó ở đường hồi tự nhiên đã xác minh.
4. Test clock khung điều khiển được trước/đúng/sau nhịp, tất cả trạng thái di chuyển, fight_state bật/tắt và last_combat_tick còn/hết hạn độc lập, tài nguyên thấp/đầy và bonus âm/0/dương theo gốc. Chạy đồng thời potion/skill replenishment để chứng minh không mất hoặc nhân đôi nguồn hồi. Không dùng sleep làm bằng chứng thời gian.

## Hoàn thành khi

- [ ] Có RE trực tiếp và `RE.md` về chu kỳ, công thức, trạng thái và combat gate.
- [ ] Test clock các trạng thái đứng/đi/chạy/ngồi/chết đạt, gồm thể lực và biên max.
- [ ] Test hai đường tick không cộng hồi nền trùng; potion/lifereplenish_v giữ phần hồi riêng.
- [ ] `cargo test -p gameserver` đạt; không tự đổi chu kỳ skill hoặc aura.

## Ngoài phạm vi

Giá trị hồi kỹ năng, potion, stacking độc, lịch aura và thiết kế hồi phục mới.
