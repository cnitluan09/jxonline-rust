---
status: open
type: task
priority: 2
parent: mxyx
deps: []
owner:
---

# [Trang bị] Hao mòn theo bảng và xử lý độ bền 0

## Bối cảnh

`abrade_equipped` trong `bins/gameserver/src/player.rs` dùng hằng Attack vũ khí 1/256, Defend mũ/áo/đai/bao tay/giày 1/64, không có Move. `combat.rs` khi bị NPC đánh chỉ đánh dấu inventory mà chưa recalc bonus sau hao mòn. Cần rà cả attack NPC, PvP, di chuyển và Lua tác động độ bền.

Client có `data/client/settings/item/abraderate.ini`: Attack Weapon=256; Defend Head/Body/Belt/Cuff=320, Foot=0; Move Foot=2560, Horse=5120. Các số là đầu mối cho random range, chưa đủ xác nhận thời điểm gọi. Mã giả gốc có nhánh cấu hình giữ/chuyển đồ hỏng hoặc xóa; không được hiểu thành luôn xóa món đồ khi về 0.

## Việc cần làm

1. RE trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra: `KItem::Abrade` (0x08070380), `KItemList::Abrade` (0x0807d830), `KItemSet::GetAbradeRange` (0x08081de0), caller khi attack/defend/move và Lua AbradeEquipments. Đầu mối lưu sẵn: `re/dump/src/KItem.c`, `KItemList.c`; GetAbradeRange cần decompile. Ghi `RE.md` phạm vi RNG, loại -1/0, điều kiện bất hoại, thời điểm tính mòn và nhánh cấu hình.
2. Nạp Attack/Defend/Move từ abraderate.ini client, ánh xạ slot rõ ràng, 0 nghĩa không roll theo luồng đã RE. Xác minh thiếu section/key dùng default nào; không âm thầm quay về 1/64. Không đưa Mask/ô đời sau vào trang bị SHXT.
3. Truy dấu nItemAbradeType và m_bRemoveForItemAbradeToZero, nguồn/default và cách chuyển món hỏng khi túi/hand đầy, khóa/ràng buộc. Chỉ triển khai chính sách SHXT đã chứng minh; nếu client không đủ dữ liệu và phải dùng file server thì báo người dùng chính xác file/lý do trước khi đọc. Không tự chọn chế độ xóa chỉ từ tên epic cũ.
4. Nối các đường gọi và cập nhật bonus, max HP/MP/stamina, inventory/appearance/protocol ngay khi món đổi trạng thái hoặc rời slot; save/reload không tái xuất hiện món đã xóa, không mất đồ khi chuyển túi. Giữ repair/giá sửa hiện có trừ lỗi thuộc luồng này được chứng minh.
5. Test với RNG điều khiển được cho không mòn/mòn/về 0, tất cả slot liên quan và bất hoại; mô phỏng move/attack/defend để chứng minh không roll sai hoặc roll kép. Rà Lua SetCurDurability/AbradeEquipments có cần dùng chung cập nhật trạng thái theo gốc.

## Hoàn thành khi

- [ ] Có RE trực tiếp và `RE.md` về bảng tỉ lệ, lịch gọi và cấu hình xử lý đồ hỏng SHXT.
- [ ] Test dữ liệu Attack/Defend/Move, range 0, giày/ngựa và RNG tại biên đạt.
- [ ] Test 1 về 0, bất hoại, túi đầy/khóa/ràng buộc theo các nhánh được hỗ trợ đạt; không mất/nhân đôi đồ ngoài chính sách.
- [ ] Bonus và thông tin client/lưu role cập nhật đúng khi hỏng hoặc tháo/xóa, gồm bị NPC đánh và PvP.
- [ ] `cargo test -p gameserver` đạt; không khẳng định chế độ xóa mặc định khi chưa có chứng cứ.

## Ngoài phạm vi

Thiết kế lại cửa hàng sửa đồ, phần thưởng vật phẩm, ô trang bị hậu SHXT và thay RNG toàn server.
