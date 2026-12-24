---
status: open
type: task
priority: 2
parent: hrw7
deps: [mv2x]
owner:
---

# [Thiếu Lâm] Ký danh và byte 2 task 38

## Bối cảnh

Nguồn: `script/中原北区/少林派/少林派/npc/路人_知客僧.lua`, producer của item 219 trong manifest nền. Ký danh cấp>=10 khi chưa ở shaolin, byte 2 task 38 đi 0→10→20→127. Tri Khách Tăng chỉ trả khi byte=20 và có item 219; nhánh 10→20 và chứng thư phải được truy, không bỏ qua bằng fixture.

GetSex trong nhánh thoại mặc định không đủ chứng minh là điều kiện nhận/trả ký danh. Không tự thêm chốt giới tính vào nhiệm vụ từ lời thoại.

Thuộc epic `hrw7`. Giữ logic nhiệm vụ trong Lua VM, không chuyển thành nhánh Rust theo tên NPC. Core cần sửa phải xác minh trực tiếp `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước, ghi hàm/địa chỉ và kết luận vào RE.md. Ưu tiên nguồn client SHXT 2006; nếu dùng file server vì client thiếu, báo người dùng chính xác file/lý do trước khi đọc. Không commit runtime data; dùng công cụ đồng bộ chạy lại được, giữ phái khác. Thiếu nguồn hoặc gốc gây kẹt phải ghi rõ; hỏi trước khi đổi luật gốc.

## Việc cần làm

1. Truy đầy đủ các NPC/obj/callback chứng minh bốn phẩm chất và producer item 219, xác minh điều kiện chuyển byte10→20. Dùng GetByte/SetByte(GetTask(38),2,...) đúng gốc và giữ các byte khác, test sentinel cho chúng.
2. Đồng bộ/việt hóa nhánh ký danh; trả đúng ReturnRepute/AddRepute từ Lua, xóa219 rồi byte127. Không tự đặt lượng danh vọng trong Rust. Nếu script gốc gây kẹt hoặc thiếu nguồn, ghi rõ và hỏi trước khi đổi luật/tạo stub.
3. F12 hiện khi faction rỗng/khác và khi xuất sư, không chỉ khi shaolin. Hướng tới NPC/item/bước còn thiếu, kiểm tra giới tính theo nhánh thực thi thay vì theo text.
4. Test biên cấp/faction, các byte trạng thái và bảo toàn byte khác, có/thiếu/mất chứng thư, nộp lặp không thưởng thêm. Không tự sửa task 7/faction để né điều kiện gốc.

## Hoàn thành khi

- [ ] Ký danh đi từ byte0 qua10/20 tới127 bằng callback gốc, đúng item 219/danh vọng, không thay byte khác.
- [ ] Test chốt nhận/trả, item mất/lấy lại và nộp lặp đạt; không suy thêm điều kiện giới tính.
- [ ] F12 đúng khi ngoài phái; test Lua/byte/guide và `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Xuất sư/trở về, thưởng kỹ năng90, ký danh phái khác và thiết kế danh vọng mới.
