---
status: open
type: task
priority: 2
parent: 0fcr
deps: []
owner:
---

# [Kỹ năng] Ghi đè trạng thái và giữ cờ Lua

## Bối cảnh

`Player::apply_skill_state` trong `bins/gameserver/src/player.rs` làm mới thời gian khi nhận trạng thái cùng cấp lẫn cấp cao hơn. Mã giả lưu sẵn của `KNpc::SetStateSkillEffect` thể hiện các nhánh riêng cho cấp, nStateType và bForce; nhánh cấp cao hơn thông thường không thấy gán lại thời gian. Cần xác minh cấu trúc state/DWARF trước khi sửa, không coi bản tóm tắt RE cũ là đủ.

`cb_add_skill_state` trong `lua_vm/api/misc.rs` đang chỉ chuyển ID/cấp/thời gian qua outcome, bỏ nType và cờ giữ sau chết. Một số caller trong `listen/commands.rs` bỏ qua kết quả apply rồi vẫn ghi bonus aura; buff cấp thấp có thể thay bonus dù state bị từ chối.

## Việc cần làm

1. RE trực tiếp `KNpc::SetStateSkillEffect` (`0x080a11b0`) trong `re/dump/jx_linux_y`, kiểm tra offset bằng DWARF/cấu trúc KStateNode và Lua AddSkillState. Mã giả đầu mối: `re/dump/src/KNpc_combat.c`. Ghi bảng chuyển trạng thái theo cấp thấp/bằng/cao, nTime=0/âm/dương, nStateType, bForce và cờ giữ sau chết vào `RE.md`.
2. Kiểm chứng các nhánh trong mã giả: cùng cấp làm mới thời gian; thấp hơn không ghi đè; cao hơn thường thay thuộc tính/cấp nhưng giữ thời gian còn lại; force và nStateType có quy tắc riêng. Không áp dụng một công thức overwrite chung khi chưa xác minh từng nhánh.
3. Truyền các đối số Lua cần thiết qua outcome và nơi áp dụng, không viết cứng theo skill ID. Nếu cần thay schema lưu role, có mặc định tương thích dữ liệu cũ và kiểm tra round-trip; xác minh đơn vị thời gian thay vì đoán.
4. Cập nhật caller để bonus và state chỉ đổi đồng bộ khi việc áp dụng được chấp nhận. Phân biệt SkillStateEntry/buff với CombatStatus/curse đã có RE riêng; không thay poison/curses theo quy tắc suy diễn.
5. Điều chỉnh test `skill_states_follow_knpc_set_state_skill_effect_no_stacking_and_bonuses` theo chứng cứ gốc; thêm Lua VM integration cho nType/cờ sau chết và các trường hợp cấp/thời gian. Loại bỏ hook partner/phản xạ/miễn dịch đời sau nếu không thuộc SHXT.

## Hoàn thành khi

- [ ] RE trực tiếp xác nhận bảng chuyển trạng thái và offset state; cập nhật `RE.md`.
- [ ] Test thấp/bằng/cao cấp với thời gian còn lại khác thời gian mới đạt; không cộng dồn bonus.
- [ ] Test force/nStateType, thời gian 0/âm và cờ sau chết theo hành vi đã xác minh đạt.
- [ ] Buff bị từ chối không thay bonus; Lua outcome giữ đủ dữ liệu và role cũ vẫn đọc được nếu schema đổi.
- [ ] `cargo test -p gameserver` đạt, gồm hồi quy CombatStatus/poison hiện có.

## Ngoài phạm vi

Thêm skill, cân bằng giá trị buff, cơ chế hậu SHXT và thay thế toàn bộ hệ curse/poison.
