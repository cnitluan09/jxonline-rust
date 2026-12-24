---
status: open
type: task
priority: 2
parent: 09wz
deps: [ny3z]
owner:
---

# [Cái Bang] Ký danh đệ tử và byte task dùng chung

## Bối cảnh

Xa Tam Trượng xử lý ký danh cho người chưa ở Cái Bang, cấp >=10; byte 2 của task 30 đi từ 0 qua 10 đến 127 và có thưởng danh vọng. Task 30 là giá trị ghép byte, không được ghi đè cả số làm hỏng phần của nhiệm vụ khác.

Nguồn: `script/中原南区/丐帮/丐帮/npc/路人_佘三丈.lua`, các script cấp vật phẩm 72/73/74/75 trong manifest nền và helper GetByte/SetByte/GetTask/SetTask đang có ở Lua VM.

Tham chiếu epic `09wz`. Chạy Lua gốc qua VM; không viết logic nhiệm vụ trong Rust. Core nào cần sửa phải được xác minh trực tiếp từ `re/dump/jx_linux_y` bằng REA/Ghidra 12.2 trước và ghi `RE.md`. Ưu tiên client SHXT 2006; nếu phải đọc/dùng script server thì báo người dùng chính xác file và lý do client thiếu. Không commit data runtime; mọi chỉnh sửa dữ liệu phải có script đồng bộ chạy lại được và kiểm tra không làm hỏng phái khác.

## Việc cần làm

1. Truy bốn vật phẩm 72..75 tới NPC/obj/callback gốc; xác minh điều kiện nhận/trả và thưởng danh vọng trong Lua, không dùng danh sách này để tự thiết kế nhiệm vụ. Giữ các byte khác của task 30 khi SetByte(GetTask(30),2,...), test sentinel cho chúng.
2. Đồng bộ/việt hóa nhánh ký danh bằng công cụ chung; không sửa nhánh xuất sư cùng file mà chưa phối hợp task tốt nghiệp. Không ép người đang ở Cái Bang nhận ký danh trái điều kiện gốc; kiểm tra thời điểm phù hợp trên hành trình nhân vật xuất sư rồi ký danh.
3. Thêm F12 cho người chưa có faction gaibang nhưng đang làm ký danh, cả lúc chưa ở phái hoặc đã xuất sư. Hướng đúng item/NPC còn thiếu, không chỉ hiển thị khi faction==gaibang.
4. Test nhận ở biên cấp/faction, đủ/thiếu/mất item, hoàn tất về byte 127, danh vọng và nộp lại không thưởng thêm. Nếu cần sửa GetByte/SetByte core, RE trực tiếp từ re/dump/jx_linux_y trước và cập nhật RE.md.

## Hoàn thành khi

- [ ] Ký danh chạy bằng Lua từ nhận đến byte 2=127 và đúng danh vọng, không đổi byte khác/task 8 trái gốc.
- [ ] F12 vẫn hiện đúng khi nhân vật không ở Cái Bang; đủ/thiếu item và nộp lặp được kiểm tra.
- [ ] Test GetByte/SetByte, Lua/guide và `cargo test -p gameserver` đạt.

## Ngoài phạm vi

Xuất sư/trở về, thưởng kỹ năng 90 và nhiệm vụ ký danh phái khác.
